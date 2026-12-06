# AI TPM case study: SalesIQ

## Executive summary
SalesIQ is an independent, hands-on prototype using synthetic consumer-electronics sales data. The objective was to deliver trustworthy market-level sales and forecast insights through natural-language queries while controlling access, inference cost and operational risk. It is not an employer system or a customer-serving production service.

## Delivery strategy
| Phase | Deliverable | Exit evidence |
|---|---|---|
| Data foundation | PostgreSQL dimensions, facts, validation and read-only access | Germany 7,800 units; US 13,000 units |
| Single agent | Governed sales retrieval and interpretation | Historical 8/8 sales golden cases |
| Multi-agent | Forecast specialist, version-aware joins and supervisor | Historical 8/8 forecast cases; full initial combined suite deferred |
| Integration | MCP tools and domain skills | Two direct MCP retrieval checks passed |
| Reliability | LangSmith traces, evaluations, fallback and parallel specialists | Three selected native evaluation cases passed |
| Deployment | FastAPI, Streamlit, Docker, authenticated Cloud Run | Combined Germany V1 scenario verified |
| Hardening | Market aliases, missing data, configuration validation | 44/44 historical offline checks across four suites; release integration pending |

## Program decisions and risks
- Sequence deterministic data contracts before LLM integration; avoid using generated text as the source of numerical truth.
- Use a supervisor and two specialists because the sales and forecast responsibilities are separable. Parallelize independent work while retaining per-specialist outcomes.
- Keep a single container for the prototype to minimize operational overhead; split services only when scaling or isolation requirements justify it.
- Use authenticated access, read-only database permissions, row-level security and separately managed secrets. These controls are not a comprehensive security certification.
- Treat model quota, malformed output, missing records and dependency failures as distinct risks. Preserve verified metrics through deterministic fallback when interpretation fails.

## Critical incident: healthy dashboard, failed analytics
**Situation:** The cloud UI loaded and backend readiness was green, but the combined analytics request failed.
**Task:** Restore the end-to-end customer path without exposing credentials or unnecessarily rebuilding the image.
**Action:** Inspect specialist traces in LangSmith, isolate the malformed duplicated database hostname, update the Secret Manager version and Cloud Run secret reference, and repeat the authenticated query. Add fail-fast configuration checks and regression cases during subsequent hardening.
**Result:** The Germany V1 query returned 7,800 actual units, 9,000 forecast units, −1,200 variance and 86.67% attainment. Five expected numeric fields across the two specialists were verified. The fix did not require an image rebuild.
**Learning:** Infrastructure readiness and HTTP success do not establish business correctness. Release gates must cover the complete request path.

## Outcome and next gate
The v1.0.0 prototype was deployed and demonstrated. The public runner is a separate deterministic reproduction. v1.1.0 hardening, full 50-case evaluation, CI/CD, load testing and broader security validation remain future release work. No customer adoption or business ROI is claimed.
