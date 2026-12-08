# SYS-001 • Architecture (proposed)

Start simple: Python, LangGraph (verify dependency/API before use), typed contracts, SQLite local persistence, FastAPI when a product API is needed, server-rendered or lightweight frontend. Consider PostgreSQL, background workers, pgvector and Next.js only after a demonstrated need. No need for CrewAI plus LangGraph in the MVP.

```mermaid
flowchart TD
  E[Event replay or adapter] --> N[Validate and deduplicate]
  N --> R[Grounded interpretation]
  R --> D[Deterministic decision]
  D --> P{Policy and evaluation}
  P -->|Safe proposal| H[Human approval]
  P -->|Reject| X[Audit and stop]
  H -->|Approve| A[Allowlisted adapter]
  H -->|Reject| X
  A --> O[Receipt and observation]
  O --> N
```

## Contracts
Event: event_id, type, timestamp, account_id, source, mode, evidence_refs, payload.
Decision: decision_id, run_id, policy_version, proposed_action, reason_summary, evidence_refs, confidence, expected_effect, risk_class.
Approval: action_hash, decision_id, approved_by, approved_at, expiry, decision.
Execution: idempotency_key, provider, mode, status, external_id, receipt, error.
Trace: run_id, event_id, node, input_ref, output_ref, model, prompt_version, latency_ms, tokens, status.
Never store hidden reasoning; store concise evidence-linked decision rationale.

## First vertical slice
Replay one funding event → account lookup → evidence extraction → score calculation → policy → approval → adapter → audit. First prove with deterministic stub and then substitute real LLM and authorized HubSpot test tenant. Use state checkpointing, bounded retry, idempotent execution and replay protection. Durable state includes approvals; revalidate action digest and expiry immediately before execution.

## RAG
Curated fictional brand/product documents with stable IDs and versioned claims; simple retrieval first. No unsupported claims; quote/extract only allowed sources. Record retrieval evidence. Treat external page text as hostile.

## Integration plan
| System | MVP mode | Next milestone |
|---|---|---|
| HubSpot | Authorized test tenant, real API behind adapter; simulated fallback | M2 contract and permissions probe |
| Salesforce | Adapter interface + synthetic fixture | M5 optional verified dev org |
| 6sense | Synthetic intent adapter, explicitly labeled | M5 access-dependent |
| GA4 | Synthetic event replay; optional test property | M3 |
| Search/social/email | Synthetic ad metrics, sandbox email adapter | M3/M4 |
| Clay/Zapier/Make | Webhook contract, no claim of connection | Optional after M4 |

Verify official API docs, scopes, rate limits and tenant access during integration spike. Secrets are environment variables; no secret logging. No production contacts.

## Threat model
Prompt injection, entity mismatch, unwanted writes, stale approvals, replay/duplicates, budget runaway, consent violation, secret exposure. Mitigate with strict schemas, allowlists, evidence checks, authorization outside model, action digest binding, budget limits, idempotency, audit and fail-closed policies. Live access remains disabled until verified.

## ADR-001
Proposed: monorepo with separate local engineering studio; JSON state plus versioned docs. Rationale: low overhead, transparent and portable between coding agents. Revisit if complexity demands a service.
