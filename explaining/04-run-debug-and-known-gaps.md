# 4. Run, debug, and current gaps

## Run tasks from VS Code

Open the project folder, then press **Ctrl+Shift+P → Tasks: Run Task**. The tasks in `.vscode/tasks.json` build or test the backend, run each Java service, and optionally start Zipkin.

Each Java service runs in its own terminal. Watch the terminal for lines like `Started ...` and `Tomcat started on port ...`. Keep those terminals open while sending API requests. If a service stops, its terminal shows the reason.

## Test commands

From a PowerShell terminal at the project root:

```powershell
$env:JAVA_HOME = 'C:\Program Files\Java\jdk-25.0.5'
mvn test
```

The committed backend suite contains three rental-service unit tests. They check missing reservation fields, a FIDELE 5% discount, and duplicate overlapping reservations. Use Postman or another HTTP client to exercise the routes through `http://localhost:8080/api`.

## If something goes wrong

- **Gateway says 503 or 500:** make sure Eureka, Config Server, and all three business services are running. Wait several seconds for Eureka to refresh, then retry. In Eureka at `http://localhost:8761`, check that `VEHICULE-SERVICE`, `CLIENT-SERVICE`, and `LOCATION-SERVICE` are UP.
- **Docker Desktop says Virtual Machine Platform is not enabled:** Zipkin needs Docker's Linux engine. Enable the Windows Virtual Machine Platform optional feature with an administrator account, then restart Windows. Zipkin is optional; the Java backend APIs do not require it.
- **Zipkin warns that spans were dropped:** start Docker and the `DriveEasy: Start Zipkin` task after the Linux engine is ready. Requests made before Zipkin is ready are not saved as traces.
- **The port is already in use:** another program or an old copy of the service is using it. Stop that program or close its terminal before retrying.
- **Maven says `JAVA_HOME` is wrong:** set `JAVA_HOME` in that terminal to your installed JDK folder. The VS Code Java tasks use the local JDK 25 path in `.vscode/tasks.json`.
- **Data disappeared:** that is expected. Vehicle, client, and rental data are stored only in memory and reset when their service restarts.

## Known limits

- All records are in memory and disappear when a service restarts. This is required by the assignment.
- The backend has no user interface; send requests with Postman or another HTTP client.
- `GET /vehicules/disponibles` currently filters the present status; rental creation itself checks date overlaps and returns 409 when a vehicle is already booked for those dates.
- Zipkin is optional for running the APIs; Docker is needed only to collect traces.
- The supplied public GitHub repository was empty when checked. The backend source remains in this local project folder.
