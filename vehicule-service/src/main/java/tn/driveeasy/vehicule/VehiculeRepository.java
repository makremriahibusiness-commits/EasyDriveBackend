package tn.driveeasy.vehicule;
import java.math.BigDecimal;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicLong;
import org.springframework.stereotype.Repository;
@Repository
public class VehiculeRepository {
  private final Map<Long,Vehicule> data=new ConcurrentHashMap<>(); private final AtomicLong ids=new AtomicLong();
  public VehiculeRepository(){ save(new Vehicule(null,"TN-2456-A","Peugeot","208",2023,"Bleu","ESSENCE","MANUELLE",5,18200,new BigDecimal("145.00"),"DISPONIBLE","https://images.unsplash.com/photo-1552519507-da3b142c6e3d?auto=format&fit=crop&w=1000&q=85")); save(new Vehicule(null,"TN-8312-B","Toyota","Corolla",2024,"Gris","HYBRIDE","AUTOMATIQUE",5,9600,new BigDecimal("210.00"),"DISPONIBLE","https://images.unsplash.com/photo-1621007947382-bb3c3994e3fb?auto=format&fit=crop&w=1000&q=85")); save(new Vehicule(null,"TN-6081-C","Volkswagen","T-Roc",2022,"Noir","DIESEL","AUTOMATIQUE",5,26400,new BigDecimal("235.00"),"DISPONIBLE","https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?auto=format&fit=crop&w=1000&q=85")); save(new Vehicule(null,"TN-5090-D","Renault","Clio",2021,"Blanc","ESSENCE","MANUELLE",5,41200,new BigDecimal("125.00"),"MAINTENANCE","https://images.unsplash.com/photo-1549317661-bd32c8ce0db2?auto=format&fit=crop&w=1000&q=85")); }
  public List<Vehicule> all(){return data.values().stream().sorted(Comparator.comparing(Vehicule::id)).toList();}
  public Optional<Vehicule> find(Long id){return Optional.ofNullable(data.get(id));}
  public synchronized Vehicule save(Vehicule v){if(v.id()==null)v=new Vehicule(ids.incrementAndGet(),v.immatriculation(),v.marque(),v.modele(),v.annee(),v.couleur(),v.carburant(),v.boite(),v.nbPlaces(),v.kilometrage(),v.prixJournalier(),v.statut()==null?"DISPONIBLE":v.statut(),v.imageUrl());data.put(v.id(),v);return v;}
  public void delete(Long id){data.remove(id);}
}
