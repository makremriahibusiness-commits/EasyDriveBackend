# 1. How the backend pieces connect

## The short version

An HTTP client such as Postman sends requests to the API Gateway on port 8080. The Gateway uses Eureka to find the service that owns each request. The Config Server provides shared service settings. Zipkin receives trace data when Docker is running.

```mermaid
flowchart LR
  Client[Postman or HTTP client] -->|/api/...| Gateway[API Gateway<br/>8080]
  Gateway -->|/api/vehicules| Vehicles[Vehicle service<br/>8081]
  Gateway -->|/api/clients| Clients[Client service<br/>8082]
  Gateway -->|/api/locations| Rentals[Rental service<br/>8083]
  Rentals -->|eligibility, loyalty| Clients
  Rentals -->|price, vehicle status| Vehicles
  Gateway -. service lookup .-> Eureka[Eureka registry<br/>8761]
  Vehicles -. service lookup .-> Eureka
  Clients -. service lookup .-> Eureka
  Rentals -. service lookup .-> Eureka
  Vehicles -. config .-> Config[Config Server<br/>8888]
  Clients -. config .-> Config
  Rentals -. config .-> Config
  Gateway -. config .-> Config
  Gateway -. trace .-> Zipkin[Zipkin<br/>9411]
  Vehicles -. trace .-> Zipkin
  Clients -. trace .-> Zipkin
  Rentals -. trace .-> Zipkin
```

## What “microservice” means here

The backend is split into small Java applications. Each program has its own responsibility and port. The vehicle service owns vehicle data; the rental service owns reservations. They exchange HTTP requests when one service needs information from another.

The assignment requires data to live in memory. The services start with a few example vehicles and clients, and new data disappears when its Java service stops.

## Port list

| Address | Service | Purpose |
|---|---|---|
| `localhost:8080` | API Gateway | One entry point for API clients |
| `localhost:8081` | Vehicle service | Vehicle catalogue and status |
| `localhost:8082` | Client service | Client records and eligibility |
| `localhost:8083` | Rental service | Price quote and rental lifecycle |
| `localhost:8761` | Eureka | Service directory |
| `localhost:8888` | Config Server | Shared settings for services |
| `localhost:9411` | Zipkin | Request traces; runs in Docker |

## Example: creating a reservation

1. An API client sends `POST /api/locations/simulation` through the Gateway to preview a price.
2. The rental service asks the client service whether the customer is eligible and asks the vehicle service for the daily price.
3. The API client sends `POST /api/locations` to create a reservation.
4. The rental service repeats the important checks, prevents overlapping bookings for that vehicle, calculates the price, and saves the reservation in memory.
5. A departure request changes the rental status to `EN_COURS` and asks the vehicle service to set the vehicle to `LOUE`.
6. A return request restores `DISPONIBLE` and calculates a late fee if needed.

The calls between services use names such as `http://client-service/...`. Eureka resolves those names to a running address. The Gateway uses `lb://vehicule-service` for the same kind of lookup.

## Why the Gateway matters

An API client only needs one address: `localhost:8080`. The Gateway routes paths such as `/api/clients` to the correct service. Clients do not need to know which Java application owns each feature.
