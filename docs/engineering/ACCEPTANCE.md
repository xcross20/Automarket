# Acceptance gates (proposed)

Each gate requires review evidence and explicit owner approval, recorded in engineering/state.json. No automatic self-approval. Targets are aspirational until measured.

| Gate | Required evidence |
|---|---|
| M0 Discovery | PRD, traceability, design prototype, architecture, roadmap, owner decision |
| M1 Feasibility | Reproducible synthetic event; structured model result; CRM test-tenant feasibility and scope documented; threat model |
| M2 Walking skeleton | One repeatable signal-to-CRM workflow, safe fallback, checkpoint and audit; tests for failed approval, retry and duplicate write |
| M3 Nurture | Event to grounded draft, consent failure blocks, test delivery receipt, trace and stage eval |
| M4 Optimization | Three channels, minimum sample, budget invariance, creative pause policy, feedback and rollback simulation |
| M5 Reliability | Held-out scenarios, baselines, latency and cost, security/contract tests, failure recovery |
| M6 Release | Clean setup on fresh machine, reproducible demo, portfolio screenshots, verified vs simulated claims, owner signoff |

## Evaluation targets
Structured output validity >=99%; synthetic signal extraction F1 >=90%; CRM matching precision >=98%; completion >=95%; zero unauthorized actions, duplicate writes, budget violations or unsupported approved claims in test set; 100% external writes audited. Report sample counts, dataset version, failures, uncertainty, latency and cost. No fabricated benchmarks.

## Test plan
Unit: scoring, schemas, budget, consent, grounded claims.
Contract: adapter receipts, errors, rate limits, auth scope.
Integration: fixture vs test provider and persistence.
E2E: all three workflows, approval/rejection and recovery.
Adversarial: hostile source, spoofed IDs, stale approvals, replay, PII and secrets.
Baseline: rules, single LLM and governed workflow on identical seeded holdout. Separate simulator truth from model-visible inputs.
