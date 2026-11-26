# DriveEasy Backend: start here

This folder explains the Java backend in plain English. Open these Markdown files in VS Code and read them in number order. No VS Code extension is required.

## What the backend does

DriveEasy contains six Spring Boot applications. The API Gateway receives HTTP requests and forwards them to vehicle, client, and rental services. Eureka helps services find one another, and the Config Server supplies shared settings. Postman or another HTTP client can call the API.

The project was built from the assignment brief. Its business records are stored in memory, so new data disappears when the relevant Java service stops.

## What you need

- Java 21 or newer; this project compiles for Java 21.
- Maven 3.9 or newer.
- Docker Desktop only if you want optional Zipkin traces.
- VS Code is optional. Any editor can open the files.

## Open the project in VS Code

1. Start VS Code and choose **File → Open Folder**.
2. Open `C:\Users\riahi\Desktop\Projetweb`.
3. Open `explaining/00-start-here.md` in the Explorer.
4. To run a saved task, press **Ctrl+Shift+P**, type **Tasks: Run Task**, and choose a task starting with `DriveEasy:`.

The VS Code tasks set `JAVA_HOME` to the JDK path used on this computer. If your JDK is installed somewhere else, change the path in `.vscode/tasks.json`. In a PowerShell terminal, set it for that terminal before starting Java:

```powershell
$env:JAVA_HOME = 'C:\Program Files\Java\jdk-25.0.5'
```

## Start the backend

Each Java application needs its own terminal. Run these VS Code tasks in order:

1. `DriveEasy: Run Eureka`
2. `DriveEasy: Run Config Server`
3. `DriveEasy: Run Vehicle Service`
4. `DriveEasy: Run Client Service`
5. `DriveEasy: Run Rental Service`
6. `DriveEasy: Run API Gateway`

Use the `DriveEasy: Start Zipkin` task only if Docker Desktop's engine is ready and you want trace viewing. Zipkin is optional; the backend APIs do not require it. Eureka is at `http://localhost:8761`, the Gateway is at `http://localhost:8080`, and Zipkin is at `http://localhost:9411` when running.

To stop a Java service, select its terminal and press **Ctrl+C**. To stop Zipkin, run `docker compose down` from the project folder.

## Quick checks

- `DriveEasy: Test backend` runs the Java tests.
- `DriveEasy: Build backend` builds the Java modules.
- The committed backend tests check missing rental fields, a loyalty discount, and duplicate overlapping reservations.
- Use Postman or another HTTP client to send requests to `http://localhost:8080/api`.

Continue with [the architecture guide](01-architecture.md), then [the backend code tour](02-backend-code-tour.md) and [run/debug notes](04-run-debug-and-known-gaps.md).
