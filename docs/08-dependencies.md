---
id: dependencies
scope: Single source of truth for dependency figures — free tiers, expiries, fallbacks
status: proven
---

# Dependencies

## Scope

This table is the **single source of truth** for dependency figures: free-tier allowances, announced expiries, and evaluation deadlines. Other documents state the qualitative rule and point here; they MUST NOT restate the numbers, so a figure can never drift between copies. Figures that parameterize a single rule — the token lifetimes of P6 in [05](05-platform-access-and-credentials.md), the cache values in [scripts/gradle-dual-cache.md](../scripts/gradle-dual-cache.md) — stay with that rule and are not collected here. All figures are as of 2026-12-05 and are orders of magnitude for planning; the provider's official source is authoritative for current values (see [D4.5](02-workflow-spec.md#d4-quota-discipline)). Partial recheck 2026-12-24: the cloud-device-testing daily physical-device allowance was confirmed in practice (exhaustion observed on a heavy release day, with virtual-device fallback); all other figures retain their 2026-12-05 date until individually re-verified.

| Capability | Reference provider | Free tier | Policy risk | Expiry / evaluation date | Fallback candidates |
|---|---|---|---|---|---|
| Cloud device testing | Firebase Test Lab | 5 physical-device and 10 virtual-device runs per day | Quotas and service lifetime set by the provider | Service shuts down 2027-09-30; replacement evaluation due before mid-2027 | Candidates recorded on the pending-test list (Workflow Spec, Appendix A) |
| Training and stress compute | Kaggle | 30 GPU-hours and 20 TPU-hours per week | Weekly quotas and billing rules set by the provider (failed sessions bill in full, see [L2](06-field-lessons.md#l2-failed-session-billing)) | — | Google Colab (fallback below) |
| Training compute (fallback) | Google Colab | Free tier available | Free-tier policy may change without notice | — | Kaggle (primary) |
| Overflow compute | Modal | USD 30 of free credit per month | Credit program may change; spend is approval-gated | Monthly reset | — |
| Code hosting and CI | GitHub | 2,000 CI minutes per month | Free-tier minutes set by the provider | — | Build Machine retains full runs |
| AI subscription seats (Manager, Executor) | Google AI Pro / Antigravity | Included with the subscription | Plan terms and quota policy may change | Subscription term | Metered seats for the same model families (see [07](07-dual-track-workflow.md)) |
| Metered model seats | Pluggable metered API (OpenAI-compatible / Anthropic-native) | None (per-token billing) | Pricing and availability set by the provider; seats are closed by default | — | Any OpenAI-compatible or Anthropic-native API provider; when metered seats are unavailable, fall back to the subscription Routine Track (see [07](07-dual-track-workflow.md)) |
| Network egress | URNetwork | 30 GiB of traffic per day | Free-tier allowance set by the provider | Daily reset | — |
| Notification | Push service (see the Access Inventory, [P1](05-platform-access-and-credentials.md#p1-access-inventory)) | 300 messages per day | Free-tier allowance set by the provider | Daily reset | — |
| Deployment | EdgeOne Pages | Free tier, sufficient for small projects | Free-tier limits set by the provider | — | Evaluate a paid tier only after limits are exceeded |
| Build hosting | Free-tier cloud development machine (reference class) | One free-tier instance with a persistent home directory and the full toolchain | Free-tier terms set by the provider; the machine may sleep when idle | — | A self-owned idle machine |
| Video rendering hosting | Free-tier sandbox server (reference class) | ≈1 vCPU / 4 GB RAM class, 20 GB disk | Free-tier terms set by the provider | — | Jobs queue at the Manager Environment until a Worker Node with the `video-render` capability is available (star topology, [A9.7](01-team-architecture.md#a9-environment-topology)) |
| 3D rendering hosting | Free-tier container (reference class) | 2 vCPU / 6 GB RAM class, 50 GB disk | Free-tier terms set by the provider | — | Jobs queue at the Manager Environment until a Worker Node with the `3d-render` capability is available (star topology, [A9.7](01-team-architecture.md#a9-environment-topology)) |
| Platform services API | Cloudflare | Account-included API access (docs retrieval and platform resource management) | Free-tier API limits set by the provider | — | Official web docs / console |
| Web retrieval | Parallel (hosted MCP) | Anonymous free tier (web search, page fetch, typed decisions, image search; deep research excluded) | Anonymous tier terms and rate limits set by the provider | — | Standard web search / fetch tools |
| Cloud storage backup | Google Drive | Account free storage quota | Free-tier storage policy set by the provider; prefer the host platform's official built-in connector to avoid self-hosted OAuth Testing-status 7-day refresh-token expiry ([P6.2](05-platform-access-and-credentials.md#p6-maintenance-notes)); fall back to self-hosted OAuth only when no built-in connector is available | — | Local encrypted archive ([P3.5](05-platform-access-and-credentials.md#p3-storage-domains)) |
| Content production | NotebookLM (Gemini Notebook API) | Free for personal accounts during public preview (create/list notebooks and add web/text sources; Q&A and generation remain web-only) | Public preview API may change or graduate to paid terms | Preview period | Web interface |

## Current Product Mapping — Executor Model Tiers

This section records the **current** product mapping for the abstract Model Tiers of [D1](02-workflow-spec.md#d1-model-tiering). It is a current mapping, not normative text: product names and effort levels change, and if a product is renamed or withdrawn, the abstract Tier names govern and this table is simply updated.

| Abstract tier | Current capability-tier mapping |
|---|---|
| Tier-Low (sub-agent exploration; deletion-class / mechanical pending-test items) | Fast / lightweight model tier, Low reasoning effort |
| Tier-Mid (the default; routine work runs here) | Balanced / standard model tier, Medium reasoning effort |
| Tier-High (complex batches; self-escalation under D1) | Balanced / standard model tier, High reasoning effort (or fast/high-effort fallback for heavy rework and high-effort sub-agents) |
| Tier-XHigh (the tier above Tier-High; named use only) | Max-reasoning tier, Extra-High effort |
| Not for routine use | Reserved / non-routine model family (explicitly designated use only) |

**Excluded under [D1.5](02-workflow-spec.md#d1-model-tiering):** the Claude model family bundled inside the Executor tool (Antigravity); its bundled quota is not used for production work. The exclusion is scoped to that bundled pool only — the same model family MAY be called through metered seats (see Metered model seats above) or through standalone products, where the quota logic differs.

## Cross-References

- [01 · Team Architecture](01-team-architecture.md) — the Collaborator rules (A6) point here: this document is the single registry for functions, providers, limits, and exhaustion actions.
- [02 · Development Workflow Spec](02-workflow-spec.md) — D12 (device testing) points here for its figures; the CI-split field test is recorded in its Appendix A.
