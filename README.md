# SalesIQ | Governed multi-agent analytics

 SalesIQ answers a common business question: *How did sales in a market perform against the original forecast?* It uses synthetic consumer-electronics data. It is not an employer system and does not serve real customers.


## Portfolio deep dives

| Document | Focus |
|---|---|
| [AI TPM case study](docs/AI-TPM-CASE-STUDY.md) | Delivery phases, risks, incident response and lessons |
| [Architecture and decision records](docs/ARCHITECTURE-DECISIONS.md) | System design and engineering trade-offs |
| [Evaluation and reliability](docs/EVALUATION-RELIABILITY.md) | Observed results, defects and proposed release gates |

## Try a sample

> Give me Germany’s sales summary and a separate assessment against its original forecast.

| Market | Forecast version | Actual | Forecast | Variance | Attainment |
| --- | --- | ---: | ---: | ---: | ---: |
| Germany (DE) | V1 (original) | 7,800 units | 9,000 units | −1,200 units | 86.67% |

This result was checked in the authenticated Cloud Run v1.0.0 demo. The public runner is a **standalone, deterministic reproduction** of the example and selected data-quality rules, not the deployed multi-agent application. It requires Python 3.9+, no external packages, accounts, or API keys.

```sh
python demo.py --market DE --version V1
python demo.py --market UK --version V1
python -m unittest -v
```

## How the deployed prototype works

```mermaid
flowchart LR
    UI[Streamlit UI] --> API[FastAPI]
    API --> S[LangGraph supervisor]
    S --> A[Sales agent]
    S --> F[Forecast agent]
    A --> T[Governed tools via MCP]
    F --> T
    T --> D[(Supabase Postgres)]
    A --> R[Combined response]
    F --> R
    S -. routing and specialist interpretation .-> G[Gemini]
    API -. traces .-> L[LangSmith]
```

The supervisor routes sales, forecast, or combined questions. Gemini handles intent and interpretation; governed, read-only tools retrieve the data and calculate the numbers. Supabase row-level security provides a separate database access control. The Dockerized prototype runs on Cloud Run with authenticated access and secrets managed separately from the container image.

## What this shows about AI delivery

- **Ship in stages.** Validate the database and the sales tool first, add a forecast specialist next, and only then introduce supervisory routing and cloud deployment. A multi-agent design helps when the work is separable, but adds calls, latency, and more failure modes.
- **Use deterministic controls for business numbers.** Separate original forecast from later versions and distinguish missing data from zero sales. The hardening work also distinguishes incomplete comparisons from dependency failures. A polished answer is not a passing result if the underlying numbers cannot be verified.
- **Validate the whole customer path.** During deployment, the dashboard loaded while analytics failed. Tracing isolated a malformed database hostname. Updating the secret reference restored the combined Germany query without rebuilding the image. An HTTP success code alone would not have caught the failure.
- **Keep the release gate separate from the demo.** The authenticated v1.0.0 acceptance example is evidence for one observed scenario, not a system-wide accuracy or latency claim. The v1.1.0 live regression, the proposed 50-case evaluation suite, and deployment CI/CD are not being claimed as complete.

## Scope of this repository

This showcase contains a sanitized architecture and delivery case study, synthetic fixtures, and a reproducible example. It intentionally omits private development history, deployment access, credentials, and cloud configuration. The prototype’s release and the examples in this repository are separate.
