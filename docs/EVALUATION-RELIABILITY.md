# Evaluation and reliability

## Observed evidence

| Check | Result | Scope |
|---|---|---|
| Sales golden cases | 8/8 | Historical individual agent |
| Forecast golden cases | 8/8 | Historical individual agent |
| Direct MCP retrieval | 2/2 | Germany sales and original forecast |
| LangSmith experiment | 3/3 | Selected cases only |
| Cloud Run v1.0.0 acceptance | 5/5 numeric fields | One combined Germany V1 request |
| Market normalization | 16/16 | Offline |
| No-data consolidation | 8/8 | Earlier offline policy |
| Configuration validation | 16/16 | Offline |
| Startup integration | 4/4 | Offline |

The four offline hardening suites total 44/44 historical checks, not a system-wide accuracy score. Subsequent release changes require regression. Selected development runs measured 20.17s and 11.89s (41.1% lower elapsed time); this is not a controlled benchmark or P95.

## Defects and corrective actions

| Issue | Corrective approach |
|---|---|
| Forecast join multiplied actuals | Filter forecast version and join on full business grain |
| Provider quota and malformed output | Structured schema, failure handling and deterministic fallback |
| Record count mislabeled as transactions | Domain skill clarification and semantic checks |
| Semantic checker flagged negated statements | Calibrate against safe disclaimers |
| Healthy UI but failed analytics | Trace dependency calls and correct malformed hostname using versioned secret |
| UK/UAE versus GB/AE | Shared market contract |
| Missing or incomplete records | Distinguish business outcomes from technical failures |

## Proposed release gates

Numerical accuracy 100%; routing at least 95%; trace coverage 100%; zero observed unauthorized access or fabricated metrics in the evaluated sample; P95 latency at most 10 seconds; mean inference cost at most $0.01/request. These are targets, not achieved claims.

The proposed 50-case suite, live v1.1.0 regression, CI/CD, broader security validation and load testing remain pending. The public runner is a deterministic reproduction, not the deployed LLM application. Run `python -m unittest -v` to check the public fixture.
