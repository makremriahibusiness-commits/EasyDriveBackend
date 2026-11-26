# DriveEasy Backend

Backend Spring Cloud pour la gestion d'une agence de location de véhicules. Le projet contient six applications Java : découverte des services, configuration centralisée, services véhicules/clients/locations et API Gateway. Les appels API peuvent être envoyés avec Postman ou un autre client HTTP.

## Architecture et ports

| Composant | Port | Rôle |
|---|---:|---|
| Eureka Service Registry | 8761 | Découverte des services |
| Config Server | 8888 | Configuration native lue dans `config-server/config-repo` |
| Vehicle Service | 8081 | Catalogue et statut des véhicules |
| Client Service | 8082 | Clients et éligibilité |
| Rental Service | 8083 | Réservations, départ, retour, prix et statistiques |
| API Gateway | 8080 | Entrée REST unique et routage `lb://` |
| Zipkin (optionnel) | 9411 | Consultation des traces distribuées |

Les données métier sont conservées en mémoire et les exemples sont recréés au redémarrage. Aucune base de données n'est utilisée.

## Prérequis

- JDK 21 ou plus récent (le code cible Java 21)
- Maven 3.9 ou plus récent
- Docker Desktop uniquement pour démarrer Zipkin

## Démarrage

Pour le guide détaillé et les explications du code, ouvrez [`explaining/00-start-here.md`](explaining/00-start-here.md). Les tâches VS Code du backend se trouvent dans `.vscode/tasks.json`.

Dans un terminal PowerShell à la racine, définissez Java pour la session puis démarrez les services dans cet ordre. Gardez un terminal ouvert par service :

```powershell
$env:JAVA_HOME = 'C:\Program Files\Java\jdk-25.0.5'
mvn -pl service-registry spring-boot:run
```

Dans des terminaux distincts, démarrez ensuite :

```powershell
mvn -pl config-server spring-boot:run
mvn -pl vehicule-service spring-boot:run
mvn -pl client-service spring-boot:run
mvn -pl location-service spring-boot:run
mvn -pl api-gateway spring-boot:run
```

Zipkin est facultatif :

```powershell
docker compose up -d zipkin
```

Eureka est disponible à `http://localhost:8761`, Zipkin à `http://localhost:9411`, et l'API Gateway à `http://localhost:8080`.

## API

- `/api/vehicules` : recherche, création, modification, suppression, disponibilité et statut.
- `/api/clients` : recherche, création, modification, suppression, éligibilité et catégorie.
- `/api/locations` : réservation, simulation, départ, retour, annulation et statistiques.

Exemple de réservation :

```http
POST http://localhost:8080/api/locations
Content-Type: application/json
```

```json
{"clientId":1,"vehiculeId":1,"dateDebut":"2026-12-01","dateFin":"2026-12-04"}
```

## Configuration et observabilité

Le Config Server utilise le profil natif et lit les fichiers YAML dans `config-server/config-repo`. Les services métier et la Gateway importent leur configuration depuis `http://localhost:8888`. Eureka fournit la découverte des services. Les endpoints Actuator `health` et `info` sont exposés pour le suivi local. Zipkin est optionnel et nécessite Docker.
