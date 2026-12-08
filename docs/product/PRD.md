# PRD-001 • Automarket (draft v0.1)

**Purpose:** Demonstrate a governed revenue engine for mid-market B2B SaaS: discover demand signals, update account segments, personalize nurture, and optimize campaigns using observed performance.

**Buyer:** Marketing operations director; secondary users: growth engineer, demand generation manager, compliance reviewer. The operator needs prioritized actions, trustworthy evidence, a clear distinction between advice and execution, and an audit trail.

## Synthetic enterprise
SentinelGrid Security is a fictional cybersecurity SaaS company ($12M ARR, $35K ACV, illustrative $100K/month budget). Begin with 30 fictitious accounts, 1 funding signal type and 3 channels. Expand to 2,000 accounts only when needed for benchmarks. Seed the generator; preserve hidden causal labels separate from agent inputs; simulate conversion lag, noise, missingness and channel saturation. All records use reserved example domains.

## MVP scope
- A: funding/hiring/news evidence -> entity resolution -> ICP score -> approval -> synthetic or authorized HubSpot test-tenant write-back.
- B: pricing/web engagement -> buying-stage classification -> RAG-grounded nurture draft -> consent and brand checks -> sandbox delivery.
- C: search/social/email metrics -> constrained budget recommendation and underperforming creative pause proposal -> approval -> simulator execution -> observation and rollback.
- Operator surface: prioritized insights, account/campaign lists, workflow traces, approvals, evaluation results, integrations, audit timeline.
- Engineering control plane: separate local developer application, not part of customer UI.

## Not MVP
Production ads spend, mass sending, production CRM access, enterprise SSO, distributed queues, extra agent frameworks, unverified attribution claims, and unsupported autonomous changes.

## Success
See acceptance gates. Compare rule baseline, single LLM and governed workflow on identical held-out scenarios. Report precision/recall, completion, invalid actions, duplicates, cost and latency. Simulator outcomes are not real revenue lift.

## User journeys
1. Operator replays signal, opens account evidence, sees score and policy status, approves/rejects test write.
2. Operator replays engagement, reviews grounded draft, verifies consent, previews sandbox output.
3. Operator inspects deteriorating campaign, sees sample size/attribution caveats, reviews proposed budget/creative action, evaluates simulated feedback.
4. Reviewer opens a run, inspects input/output, model/prompt versions, decisions, evaluator scores, evidence and execution outcome.

## Approval status
Draft authored for review. Owner must approve scope and design before M1.
