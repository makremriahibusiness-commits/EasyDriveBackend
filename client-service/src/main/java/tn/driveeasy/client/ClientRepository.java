package tn.driveeasy.client;
import java.time.LocalDate; import java.util.*; import java.util.concurrent.*; import java.util.concurrent.atomic.AtomicLong;
import org.springframework.stereotype.Repository;
@Repository public class ClientRepository {
 private final Map<Long,Client> data=new ConcurrentHashMap<>(); private final AtomicLong ids=new AtomicLong();
 public ClientRepository(){save(new Client(null,"09876543","Ben Salah","Amira",LocalDate.of(1995,4,12),"amira@example.com","20123456","Tunis","P-2020-114",LocalDate.of(2028,5,31),"VIP",LocalDate.now().minusYears(4)));save(new Client(null,"12345678","Trabelsi","Youssef",LocalDate.of(1990,9,3),"youssef@example.com","22112233","Ariana","P-2019-087",LocalDate.of(2027,3,1),"FIDELE",LocalDate.now().minusYears(2)));save(new Client(null,"11223344","Mansour","Lina",LocalDate.of(2001,1,19),"lina@example.com","55101010","La Marsa","P-2022-203",LocalDate.of(2029,8,14),"STANDARD",LocalDate.now().minusMonths(9)));}
 public List<Client> all(){return data.values().stream().sorted(Comparator.comparing(Client::id)).toList();} public Optional<Client> find(Long id){return Optional.ofNullable(data.get(id));}
 public Client save(Client c){if(c.id()==null)c=new Client(ids.incrementAndGet(),c.cin(),c.nom(),c.prenom(),c.dateNaissance(),c.email(),c.telephone(),c.adresse(),c.numeroPermis(),c.dateExpirationPermis(),c.categorieClient()==null?"STANDARD":c.categorieClient(),c.dateInscription()==null?LocalDate.now():c.dateInscription());data.put(c.id(),c);return c;} public void delete(Long id){data.remove(id);}
}
