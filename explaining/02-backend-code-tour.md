# 2. Backend code tour

Start with one service and follow one request from its controller to its data store.

## Java service startup files

Each service has a small `*Application.java` file. For example, [VehiculeApplication.java](../vehicule-service/src/main/java/tn/driveeasy/vehicule/VehiculeApplication.java) contains `main`. Java starts there. `SpringApplication.run(...)` asks Spring Boot to create the application, read its settings, and start its web server.

`@SpringBootApplication` tells Spring to look for controllers and other managed classes in that package and its subpackages. The Eureka server adds `@EnableEurekaServer`; the Config Server adds `@EnableConfigServer`.

## Vehicle example: request → controller → repository

- [VehiculeController.java](../vehicule-service/src/main/java/tn/driveeasy/vehicule/VehiculeController.java) defines the HTTP API. `@RestController` means its methods answer web requests. `@RequestMapping("/vehicules")` gives the controller a shared URL prefix.
- `@GetMapping` handles a GET request. `@PostMapping` handles a POST. `@PutMapping` edits. `@DeleteMapping` removes. `@PatchMapping` changes a smaller part, such as status.
- `@RequestParam(name="carburant")` reads a query value such as `?carburant=ESSENCE`. `@PathVariable("id")` reads an ID from a path such as `/vehicules/2`. The explicit names are important: Java does not always preserve variable names in the compiled program.
- [VehiculeRepository.java](../vehicule-service/src/main/java/tn/driveeasy/vehicule/VehiculeRepository.java) stores vehicles in a `ConcurrentHashMap`. `AtomicLong` creates new IDs safely when requests arrive close together.
- [Vehicule.java](../vehicule-service/src/main/java/tn/driveeasy/vehicule/Vehicule.java) is a Java `record`. A record is a short way to define an object whose fields are values such as ID, model, and price.

The client service has the same general shape: [ClientController.java](../client-service/src/main/java/tn/driveeasy/client/ClientController.java), [ClientRepository.java](../client-service/src/main/java/tn/driveeasy/client/ClientRepository.java), and [Client.java](../client-service/src/main/java/tn/driveeasy/client/Client.java). The eligibility route calculates age and checks that the licence expiry date has not passed.

## Rental service: the business rules

[LocationController.java](../location-service/src/main/java/tn/driveeasy/location/LocationController.java) has the longer workflow:

- `simulation()` returns an estimate and does not save a rental.
- `create()` checks the client and vehicle with HTTP calls, rejects overlapping bookings, then saves a `RESERVEE` rental.
- `depart()` changes the rental to `EN_COURS` and asks the vehicle service to set the vehicle to `LOUE`.
- `retour()` validates the odometer, adds a late penalty if the return is late, restores the vehicle status, and counts completed rentals toward the loyalty category.
- `cancel()` only cancels a reservation that has not started.
- `stats()` totals completed rental value and counts rentals.

The rental service uses a `RestTemplate` marked `@LoadBalanced`. That marker lets it call another service by its Eureka name. It uses Apache HttpComponents so its PATCH requests can actually be sent; Java’s default `HttpURLConnection` does not support PATCH.

## Error codes you may see

| Status | Meaning in this app |
|---:|---|
| 200 | Request succeeded |
| 201 | New vehicle, client, or rental created |
| 204 | Delete succeeded with no response body |
| 400 | The request is missing required fields or has invalid dates/data |
| 404 | The requested ID does not exist |
| 409 | A duplicate ID value, invalid state change, or overlapping reservation |
| 500 | Unexpected server problem; read the service terminal log |

## Configuration files

- `service-registry/src/main/resources/application.yml` sets Eureka’s port and turns off Eureka’s own registration.
- `config-server/src/main/resources/application.yml` starts the config service.
- `config-server/config-repo/*.yml` contains settings for the Gateway and each business service.
- The business services import settings with `spring.config.import` in their local `application.yml`.
- `api-gateway/src/main/resources/application.yml` contains the three URL routes and tracing settings.

The repository uses YAML. Indentation shows which settings belong under `spring`, `eureka`, or another group.
