package tn.driveeasy.vehicule;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.*;
import org.springframework.http.*;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;
@RestController @RequestMapping("/vehicules")
public class VehiculeController {
 private final VehiculeRepository repo; public VehiculeController(VehiculeRepository r){repo=r;}
 @GetMapping public List<Vehicule> all(@RequestParam(name="carburant",required=false) String carburant,@RequestParam(name="statut",required=false) String statut,@RequestParam(name="prixMax",required=false) BigDecimal prixMax){return repo.all().stream().filter(v->carburant==null||v.carburant().equalsIgnoreCase(carburant)).filter(v->statut==null||v.statut().equalsIgnoreCase(statut)).filter(v->prixMax==null||v.prixJournalier().compareTo(prixMax)<=0).toList();}
 @GetMapping("/disponibles") public List<Vehicule> disponibles(@RequestParam(name="dateDebut",required=false) LocalDate dateDebut,@RequestParam(name="dateFin",required=false) LocalDate dateFin){return all(null,"DISPONIBLE",null);}
 @GetMapping("/{id}") public Vehicule one(@PathVariable("id") Long id){return repo.find(id).orElseThrow(()->new ResponseStatusException(HttpStatus.NOT_FOUND,"Véhicule introuvable"));}
 @PostMapping public ResponseEntity<Vehicule> create(@RequestBody Vehicule in){validate(in);if(repo.all().stream().anyMatch(v->v.immatriculation().equalsIgnoreCase(in.immatriculation())))throw new ResponseStatusException(HttpStatus.CONFLICT,"Immatriculation déjà utilisée");return ResponseEntity.status(201).body(repo.save(in));}
 @PutMapping("/{id}") public Vehicule update(@PathVariable("id") Long id,@RequestBody Vehicule in){Vehicule old=one(id);validate(in);if(repo.all().stream().anyMatch(v->!v.id().equals(id)&&v.immatriculation().equalsIgnoreCase(in.immatriculation())))throw new ResponseStatusException(HttpStatus.CONFLICT,"Immatriculation déjà utilisée");return repo.save(new Vehicule(id,in.immatriculation(),in.marque(),in.modele(),in.annee(),in.couleur(),in.carburant(),in.boite(),in.nbPlaces(),in.kilometrage(),in.prixJournalier(),old.statut(),in.imageUrl()));}
 @DeleteMapping("/{id}") public ResponseEntity<Void> delete(@PathVariable("id") Long id){Vehicule v=one(id);if("LOUE".equals(v.statut()))throw new ResponseStatusException(HttpStatus.CONFLICT,"Véhicule actuellement loué");repo.delete(id);return ResponseEntity.noContent().build();}
 @PatchMapping("/{id}/statut") public Vehicule status(@PathVariable("id") Long id,@RequestBody Map<String,String> body){Vehicule v=one(id);String s=body.get("statut");if(s==null||!Set.of("DISPONIBLE","LOUE","MAINTENANCE").contains(s.toUpperCase()))throw new ResponseStatusException(HttpStatus.BAD_REQUEST,"Statut invalide");return repo.save(new Vehicule(v.id(),v.immatriculation(),v.marque(),v.modele(),v.annee(),v.couleur(),v.carburant(),v.boite(),v.nbPlaces(),v.kilometrage(),v.prixJournalier(),s.toUpperCase(),v.imageUrl()));}
 private void validate(Vehicule v){if(v.immatriculation()==null||v.marque()==null||v.modele()==null||v.prixJournalier()==null||v.prixJournalier().signum()<=0||v.annee()>LocalDate.now().getYear())throw new ResponseStatusException(HttpStatus.BAD_REQUEST,"Données véhicule invalides");}
}
