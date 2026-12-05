---
id: dependencies
scope: Single source of truth for dependency figures — free tiers, expiries, fallbacks
status: proven
---

# Dependencies

## Scope

This table is the **single source of truth** for dependency figures: free-tier allowances, announced expiries, and evaluation deadlines. Other documents state the qualitative rule and point here; they MUST NOT restate the numbers, so a figure can never drift between copies. Figures that parameterize a single rule — the token lifetimes of P6 in [05](05-platform-access-and-credentials.md), the cache values in [scripts/gradle-dual-cache.md](../scripts/gradle-dual-cache.md) — stay with that rule and are not collected here. All figures are as of 2026-12-05 and are orders of magnitude for planning; the provider's official source is authoritative for current values (see [D4.5](02-workflow-spec.md#d4-quota-discipline)).

| Capability | Current provider | Free tier | Policy risk | Expiry / evaluation date | Fallback candidates | Status |
|---|---|---|---|---|---|---|
| Cloud device testing | Firebase Test Lab | 5 physical-device and 10 virtual-device runs per day | Quotas and service lifetime set by the provider | Service shuts down 2027-09-30; replacement evaluation due before mid-2027 | Candidates recorded on the pending-test list (Workflow Spec, Appendix A) | In use |
| Training and stress compute | Kaggle | 30 GPU-hours and 20 TPU-hours per week | Weekly quotas and billing rules set by the provider (failed sessions bill in full, see [L2](06-field-lessons.md#l2-failed-session-billing)) | — | Google Colab (fallback below) | In use |
| Training compute (fallback) | Google Colab | Free tier available | Free-tier policy may change without notice | — | Kaggle (primary) | Standby |
| Overflow compute | Modal | USD 30 of free credit per month | Credit program may change; spend is approval-gated | Monthly reset | — | Standby |
| Code hosting and CI | GitHub | 2,000 CI minutes per month | Free-tier minutes set by the provider | — | Build Machine retains full runs (see D13.3) | In use |
| AI subscription seats (Manager, Executor) | Google AI Pro / Antigravity | Included with the subscription | Plan terms and quota policy may change | Subscription term | Metered seats for the same model families (see [07](07-dual-track-workflow.md)) | In use |
| Metered model seats | Haoyong API (hhyapi.cc) | None (per-token billing) | Pricing and availability set by the provider | — | Any OpenAI-compatible or Anthropic-native relay; seats are pluggable (see [07](07-dual-track-workflow.md)) | In use, closed by default |
| Network egress | URNetwork | 30 GiB of traffic per day | Free-tier allowance set by the provider | Daily reset | — | In use |
| Notification | Push service (see the Access Inventory, [P1](05-platform-access-and-credentials.md#p1-access-inventory)) | 300 messages per day | Free-tier allowance set by the provider | Daily reset | — | In use |
| Deployment | EdgeOne Pages | Free tier, sufficient for small projects | Free-tier limits set by the provider | — | Evaluate a paid tier only after limits are exceeded | In use |
| Build hosting | InstaBox (free-tier cloud development machine) | One free-tier instance | Free-tier terms set by the provider; the machine sleeps when idle | — | A self-owned idle machine | In use |
| Video rendering hosting | Altare (free-tier sandbox server) | ≈1 vCPU / 4 GB RAM class, 20 GB disk | Free-tier terms set by the provider | — | Video jobs queue on the Build Machine | In use (on demand) |
| 3D rendering hosting | Nodaroo (free-tier container) | 2 vCPU / 6 GB RAM, 50 GB disk | Free-tier terms set by the provider | — | Rendering jobs queue on the Editing Node | In use (on demand) |

## Cross-References

- [01 · Team Architecture](01-team-architecture.md) — the Collaborator table (A5) states functions and exhaustion actions; figures live here.
- [02 · Development Workflow Spec](02-workflow-spec.md) — D12 (device testing) and D13 (CI split) point here for their figures.
