# Load Balancer Simulation

## Demo

![Dashboard State](demo1.png)
![Telemetry Logs](demo2.png)

This project is an interactive simulation of an **Adaptive and Health-Aware Load Balancer** built with Python and Streamlit. It demonstrates core Distributed Systems concepts such as Fault Tolerance, Feedback Loops, and Dynamic Routing, while strictly adhering to Service-Oriented Architecture (SOA) and Clean Architecture principles.

## Core Features

- **Telemetry & Health Monitoring:** Acts as a background task that continuously monitors server CPU load. If a server's simulated load exceeds 90%, it is dynamically marked as "Dead" to prevent request routing failures.
- **Adaptive Feedback Loop:** The system learns from server performance in real-time. Servers with high error rates (> 5 consecutive errors) are heavily penalized by reducing their routing weight to avoid hotspots. Successfully recovering servers are rewarded with increased weight.
- **Two-Phase Dynamic Routing:** 
  - **Phase 1 (Filter):** Strictly excludes all "Dead" servers from the routing pool.
  - **Phase 2 (Adaptive Route):** Uses proportional random selection based on the server's current weight to distribute traffic fairly among healthy servers.
- **Circuit Breaker & Fault Tolerance:** If all backend servers fail simultaneously, the system prevents a total crash. A Circuit Breaker triggers, placing incoming requests into a Queue and returning a "FALLBACK" status to ensure high availability.

## Architecture & Directory Structure

The codebase is highly decoupled to separate concerns effectively:

```text
project/
├── core/
│   └── state.py                # Domain Layer: Manages the central data dictionaries (servers, logs, queue state).
├── services/
│   ├── telemetry_service.py    # SOA Layer: Service responsible for health checks and weight penalties/rewards.
│   └── routing_service.py      # SOA Layer: Implements the Two-Phase adaptive routing logic.
├── infrastructure/
│   └── circuit_breaker.py      # Infrastructure Layer: Intercepts requests, orchestrates services, and manages fallbacks.
├── app.py                      # Presentation Layer: The Streamlit UI entry point (Contains ZERO business logic).
└── README.md                   # Documentation.
```

## How to Run Locally

1. **Install Dependencies:**
   Ensure you have Python installed, then install `streamlit` and `pandas` using pip:
   ```bash
   pip install streamlit pandas
   ```

2. **Launch the Simulation:**
   Navigate to the project root directory in your terminal and run:
   ```bash
   streamlit run app.py
   ```

3. **Interact with the Sandbox UI:**
   - Monitor the live **State Dictionary** variables for each server (Weight, Errors, CPU Load).
   - Click **"Inject 100 Requests"** to simulate traffic bursts and watch how the routing adapts dynamically.
   - Manually **Recover** dead servers to simulate an admin bringing a machine back online.
   - Observe the **Circuit Breaker** trigger an alert when all servers are offline.
