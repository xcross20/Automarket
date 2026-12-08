# Design target • Automarket (draft)

Reference: owner-supplied HubSpot Marketing Studio screenshot (kept out of public repository). Borrow useful interaction concepts, not branding, exact layout or assets: actionable prioritized insights, adjacent activity, contextual assistance, compact campaign management.

## Original direction
A warm off-white canvas, ink-navy navigation, teal accents, editorial serif headings, restrained borders, clear spacing. Original Automarket identity. The product opens on an operator workspace with actionable insights ranked by urgency, a campaign inventory, evidence drawer, and explicit mode badge. Contextual assistant should suggest inspection actions and explain decisions rather than act as a generic chatbot.

## Screen contracts
| Screen | Core purpose | Required actions |
|---|---|---|
| Workspace | Prioritize marketing decisions | filter insights, inspect evidence, navigate campaign list |
| Accounts | Dynamic ICP | inspect evidence, history, score and segment |
| Campaigns | Performance | filter channel/status; inspect metrics, proposals |
| Nurture | Behavioral journeys | review grounded drafts and consent |
| Workflows | Agent execution | inspect node inputs/outputs, status and errors |
| Approvals | Governance | inspect exact action; approve/reject with reason |
| Evaluations | Quality | show measured results, dataset version, failures |
| Integrations | Connectivity | distinguish fixture, test, connected, unavailable |

## Acceptance
Responsive at 360px and desktop; keyboard-accessible controls; labeled synthetic metrics; pending and blocked states visually distinct; no claim of action without receipt. No copying exact proprietary UI. Compare screenshots against the approved original prototype after implementation.

The interactive prototype in `prototypes/product.html` is a visual hypothesis, not working agent functionality. Review and approve before locking design target. Product prototype and Engineering Studio are separate applications conceptually; the initial server hosts both routes for convenience.
