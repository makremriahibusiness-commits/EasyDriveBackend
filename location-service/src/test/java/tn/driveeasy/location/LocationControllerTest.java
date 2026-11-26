package tn.driveeasy.location;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.Map;
import org.junit.jupiter.api.Test;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.client.RestTemplate;
import org.springframework.web.server.ResponseStatusException;

class LocationControllerTest {
  private final RestTemplate http = mock(RestTemplate.class);
  private final LocationController controller = new LocationController(http);

  @Test
  void rejectsMissingReservationFieldsAsBadRequest() {
    ResponseStatusException error = assertThrows(ResponseStatusException.class,
        () -> controller.simulation(new LocationController.Reservation()));
    assertEquals(HttpStatus.BAD_REQUEST, error.getStatusCode());
    verifyNoInteractions(http);
  }

  @Test
  void appliesFivePercentLoyaltyDiscountToThreeDays() {
    when(http.getForObject("http://client-service/clients/{id}/eligibilite", Map.class, 1L))
        .thenReturn(Map.of("categorieClient", "FIDELE", "eligible", true));
    when(http.getForObject("http://vehicule-service/vehicules/{id}", Map.class, 2L))
        .thenReturn(Map.of("prixJournalier", "100.00", "statut", "DISPONIBLE"));

    LocationController.Reservation request = reservation();
    Map<String, Object> quote = controller.simulation(request);

    assertEquals(3L, quote.get("jours"));
    assertEquals(new BigDecimal("285.00"), quote.get("montantTotal"));
  }

  @Test
  void rejectsTwoReservationsForTheSameVehicleAndPeriod() {
    when(http.getForObject("http://client-service/clients/{id}/eligibilite", Map.class, 1L))
        .thenReturn(Map.of("categorieClient", "STANDARD", "eligible", true));
    when(http.getForObject("http://vehicule-service/vehicules/{id}", Map.class, 2L))
        .thenReturn(Map.of("prixJournalier", "100.00", "statut", "DISPONIBLE"));

    ResponseEntity<Location> first = controller.create(reservation());
    assertEquals(HttpStatus.CREATED, first.getStatusCode());

    ResponseStatusException error = assertThrows(ResponseStatusException.class,
        () -> controller.create(reservation()));
    assertEquals(HttpStatus.CONFLICT, error.getStatusCode());
  }

  private LocationController.Reservation reservation() {
    LocationController.Reservation request = new LocationController.Reservation();
    request.clientId = 1L;
    request.vehiculeId = 2L;
    request.dateDebut = LocalDate.of(2026, 12, 1);
    request.dateFin = LocalDate.of(2026, 12, 4);
    return request;
  }
}
