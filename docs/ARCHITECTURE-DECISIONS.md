# Architecture and decision records

## Request flow
```mermaid
flowchart TD
 U[Streamlit] --> API[FastAPI]
 API --> S[LangGraph supervisor]
 S --> A[Sales specialist]
 S --> F[Forecast specialist]
 A --> M[MCP client and server]
 F --> M
 M --> DB[(Supabase PostgreSQL)]
 A --> C[Response consolidation]
 F --> C
 C --> API
 S -. structured routing .-> G[Gemini]
 A -. skill-guided interpretation .-> G
 F -. skill-guided interpretation .-> G
 S -. traces .-> L[LangSmith]
 A -. traces .-> L
 F -. traces .-> L
```
The deployed prototype runs in a Docker container on authenticated Cloud Run. Skills supply domain instructions; MCP exposes governed tools, not agent-to-agent messaging.

| Decision | Rationale | Trade-off / revisit trigger |
|---|---|---|
| LangGraph supervisor | Explicit routing, state and specialist coordination | More orchestration complexity than a single agent; simplify if workloads converge |
| MCP tool boundary | Standardized tool interface and separation of data access from reasoning | Extra process and integration overhead; direct calls may suffice for a small monolith |
| PostgreSQL rather than RAG | Structured numeric questions require exact joins and aggregations | Add retrieval only for unstructured documents or policy questions |
| Gemini structured routing | Map natural language into constrained market, route and forecast version | Model errors and quotas require validation and fallback |
| Agent Skills | Reusable domain rules and terminology | Instructions are not authorization; enforce security in tools and database |
| Parallel specialists | Independent sales and forecast work can overlap | Shared quotas, contention and tail latency need measurement |
| Deterministic fallback | Preserve verified metrics when interpretation fails | Less flexible narrative; never fabricate data |
| LangSmith | Inspect traces, latency, token usage and evaluation outcomes | Additional dependency and telemetry governance |
| Single Cloud Run container | Low-cost prototype with UI, API and MCP subprocess | Shared scaling and failure domain; separate services for independent scaling |
| Secret Manager and authenticated ingress | Keep credentials outside image and restrict access | Requires IAM and secret-version management |

## Data contract
Canonical market codes: US, DE, GB, IN, JP, AE. UK and UAE are aliases. The observed sales fixture has records for DE and US only. Forecast versions V1/V2/V3 represent original/revised/latest in the private prototype. Join actuals and forecasts on market, SKU, channel and period, filtering forecast version before aggregation. Variance = actual − forecast; attainment = actual / forecast × 100, undefined for zero forecast. Missing records are not zero.

## Scope
This describes the private prototype and hardening design, not the implementation of the public deterministic runner. Full v1.1.0 live validation remains pending.
