package tn.driveeasy.location;
import java.math.BigDecimal; import java.time.*;
public record Location(Long id,Long clientId,Long vehiculeId,LocalDate dateDebut,LocalDate dateFinPrevue,LocalDate dateRetourEffectif,Integer kmDepart,Integer kmRetour,BigDecimal prixJournalierApplique,BigDecimal montantTotal,BigDecimal penalite,String statut,LocalDateTime dateCreation) { }
