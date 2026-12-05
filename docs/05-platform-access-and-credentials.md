---
id: platform-access-and-credentials
scope: How each platform capability is accessed, where each credential is stored, and the separation rules
status: proven
---

# Platform Access and Credentials

## Scope

This document defines, for every platform capability in the pipeline: the credential type, the acquisition procedure, the storage domain, and the free-tier properties. It contains procedures and public product facts only. Credential values, account names, project identifiers, and machine paths MUST NOT appear in this document or in any document that cites it. Terms follow the [Glossary](00-glossary.md).

## P1 Access Inventory

Acquisition paths are console or settings-page procedures, stated as of writing; consult the official console if a path has moved. The Official Documentation column gives the provider's official documentation entry for each capability.

| Capability | Credential Type | Acquisition | Storage Domain | Free-Tier Notes | Official Documentation |
|---|---|---|---|---|---|
| AI subscription tools (Manager, Executor) | Subscription account, OAuth sign-in | Sign in inside the tool with the subscription account (e.g., a Google account for Antigravity); no API key is issued | OAuth token cache at the point of use; the storage domain is assigned by the host machine (see P3.4) | Governed by the subscription plan; quota read via the tool's usage command (see [D4](02-workflow-spec.md#d4-quota-discipline)) | [Google Antigravity Documentation](https://antigravity.google/docs/features) |
| Build Machine access (e.g., InstaBox) | SSH key pair | Key pair generated on the connecting machine; the public key is registered in the provider account or the instance configuration | Private key held at the point of use only | Free-tier cloud development machine; long-term online, sleeps when idle; builds, signing, and long jobs execute on this machine | [InstaBox](https://instabox.sh/) |
| Editing Node access | SSH key pair | Key pair generated on the connecting machine; the public key is registered in the instance configuration | Private key held by the Manager at the point of use only | Free-tier sandbox server; video rendering only; no credentials are stored on the node | N/A |
| Rendering Node access | Platform-issued access credential | Issued by the platform; shown in the instance panel | Held by the Manager at the point of use only; never written to any node | Free-tier container; 3D rendering only; no credentials are stored on the node | N/A |
| Code hosting (e.g., GitHub) | OAuth authorization, or personal access token | OAuth flow in the connector setup; or GitHub Settings → Developer settings → Personal access tokens → Generate new token | Credential Vault | Free private repositories and a monthly CI allowance (figures: see [08 Dependencies](08-dependencies.md)) | [GitHub Docs: Managing your personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) |
| Remote compute (e.g., Kaggle) | API token file | Account page → Settings → API → Create New Token; the platform downloads a credentials file (kaggle.json) containing the username and key | Credential Vault | Weekly GPU and TPU allowances, resetting on a weekly cycle (figures: see [08 Dependencies](08-dependencies.md)) | [Kaggle API Documentation](https://www.kaggle.com/docs/api) |
| Remote compute, fallback (e.g., Google Colab) | OAuth authorization | Sign in to the notebook environment with a Google account; authorization is completed in the browser | Build-Machine-Only (OAuth token cache) | Free tier available; available on demand, currently idle | [Google Colab](https://colab.research.google.com/) |
| Cloud Device Testing (e.g., Firebase Test Lab) | Service account key (JSON file) | Google Cloud Console → IAM & Admin → Service Accounts → Create service account → Keys → Add Key → Create new key → JSON | Build-Machine-Only | Spark (free) plan with a daily device-run allowance (figures: see [08 Dependencies](08-dependencies.md)); billing MUST NOT be linked (see P6.3) | [Firebase Test Lab Documentation](https://firebase.google.com/docs/test-lab) |
| Edge hosting (e.g., EdgeOne Pages) | Console API token | Console → API token management → Create token | Credential Vault | Free tier sufficient for small projects | [EdgeOne Pages Documentation](https://edgeone.ai/document/160427672961769472) |
| Platform services API (e.g., Cloudflare) | API token | Dashboard → My Profile → API Tokens → Create Token | Credential Vault | API access included with the account; used for official documentation retrieval and for managing platform resources through the API | [Cloudflare Developer Docs](https://developers.cloudflare.com/) |
| Web retrieval (e.g., Parallel) | None (anonymous tier) | Connect directly to the provider's official hosted MCP endpoint; no registration is performed; the client runs on the Build Machine and relays calls from the Manager Environment | N/A (no credential exists) | Anonymous tier covers web search, page fetch, typed decisions, and image search; deep research requires sign-in and is not onboarded | [Parallel Documentation](https://docs.parallel.ai/) |
| Network egress (e.g., URNetwork) | Long authorization code; short-lived API keys minted on demand | The authorization code is issued under the account; a fresh API key is minted from the code for each period of use; a long-stored API key is not the working path | Credential Vault (the authorization code) | Free tier with a daily traffic allowance (figures: see [08 Dependencies](08-dependencies.md)) | [URnetwork API Reference](https://ur.io/docs/api) |
| Cloud storage backup (e.g., Google Drive) | OAuth authorization | OAuth client created in Google Cloud Console → APIs & Services → Credentials; authorization completed once in the browser | OAuth token cache at the point of use; the storage domain is assigned by the host machine (see P3.4) | Free storage quota of the account | [Google Drive API Documentation](https://developers.google.com/workspace/drive/api/guides/about-sdk) |
| Notification channel | Provider console token | Provider console → token page → issue token | Credential Vault | Free tier with a daily message allowance (figures: see [08 Dependencies](08-dependencies.md)) | N/A (no provider is named for this capability) |
| Content production (e.g., NotebookLM) | OAuth client credentials and user token, personal account | Google Cloud Console → APIs & Services → Credentials → Create OAuth client (Desktop app); enable the Gemini Notebook API; authorization is completed once in the browser | Build-Machine-Only (client secret file and token cache) | API in public preview, free for personal accounts during the preview; the API creates and lists notebooks and adds web or text sources; question answering and generated outputs are not exposed by the API and remain web-interface functions | [Gemini Notebook API Documentation](https://developers.google.com/notebook/docs) |
| Metered compute (e.g., Modal) | Workspace API token | Workspace Settings → API Tokens → Create token; written into the tool's local configuration file on the Build Machine | Build-Machine-Only | A monthly free credit, resetting monthly, no carry-over (figures: see [08 Dependencies](08-dependencies.md)) | [Modal Docs: Getting started with Modal](https://modal.com/docs/guide/getting-started) |
| Metered model seats (e.g., Haoyong API) | API key | Provider console → API token page → create key; keys are grouped per seat (coding, review, consultation) and referenced from the client configuration by file, never written into it | Build-Machine-Only | None (pay-per-use, per-token billing); seats are closed by default and opened only under the dual-track rules (see [07](07-dual-track-workflow.md)) | [Haoyong API](https://hhyapi.cc) |

## P2 Acquisition Rules

- P2.1 Credentials are acquired only through the platform's official console, settings page, or OAuth flow. Third-party token generators are prohibited.
- P2.2 The acquisition procedure for each capability is recorded in P1 at onboarding time, so that re-acquisition after expiry or revocation requires no new research.
- P2.3 Where a platform offers both OAuth authorization and a static token, OAuth SHOULD be preferred for interactive use; a static token is acceptable for unattended automation.

## P3 Storage Domains

Exactly two storage domains exist. Every credential is assigned to exactly one domain at acquisition time. The Editing Node and the Rendering Node are zero-credential spokes: no credential of either domain is stored on them (see [A9.7](01-team-architecture.md#a9-environment-topology)).

- P3.1 **Credential Vault** (Manager-side secure store). Contents: coordination-class credentials only — code hosting tokens, notification tokens, edge hosting tokens, and the API tokens of compute platforms that the Manager calls directly for orchestration and quota reads.
- P3.2 **Build-Machine-Only**. Contents: signing keys and release keystores; runtime tokens consumed by tools executing on the Build Machine (e.g., metered compute tokens); OAuth token caches of tools running on the Build Machine; service account key files used by test tooling on the Build Machine.
- P3.3 A Build-Machine-Only credential MUST NOT be copied to the Credential Vault, to the Manager Environment, or to any repository, and MUST NOT be included in any routine backup (such as a scheduled mirror sync) in plaintext. A Credential Vault credential MUST NOT be written into a repository or a routine backup. The sole exception to this clause is the encrypted disaster-recovery archive of P3.5.
- P3.4 Runtime OAuth token caches are assigned by the machine that hosts the tool. A cache on the Build Machine is a Build-Machine-Only credential (see P3.2). A cache in the Manager Environment belongs to the Credential Vault domain. A cache MUST NOT be copied between machines.
- P3.5 **Encrypted disaster-recovery backup.** For disaster recovery only, credential material — including signing material — MAY be archived in an AES-256 encrypted backup. The encryption passphrase is held exclusively by the Boss; neither the Manager nor the Executor holds it. Whenever a credential is added, rotated, or revoked, the archive MUST be regenerated so that stale copies do not drift. This playbook states the encryption and custody principle only: file inventories, copy counts, archive filenames, and storage locations are operational secrets and MUST NOT be documented in this repository.

## P4 Storage Rationale

Rationale, stated as rules of placement:

- P4.1 Credentials are stored at the point of use. Builds, signing, and long-running jobs execute on the Build Machine; their credentials reside there and nowhere else.
- P4.2 The Manager Environment is a temporary sandbox with constrained storage and compute. It holds no build capability; therefore it holds no build credentials.
- P4.3 A signing key that leaves the Build Machine in plaintext enlarges the leak surface with no operational benefit. Plaintext export is prohibited regardless of destination (see [D16.2](02-workflow-spec.md#d16-no-go-list)); the sole exception is the encrypted disaster-recovery archive of P3.5.
- P4.4 Separation limits blast radius: compromise of the coordination domain exposes no signing material; compromise of the Build Machine exposes no coordination tokens beyond the tools running there.

## P5 Handling Prohibitions

- P5.1 Credential values MUST NOT be transmitted through chat or message channels.
- P5.2 Credential values MUST NOT appear in documents, commit history, logs, or reports. Reports state that a credential exists and where it is stored, never its value.
- P5.3 Long random strings (authorization codes, signed URLs) MUST be transferred through file or byte channels, not manual transcription (see [L6](06-field-lessons.md#l6-long-random-string-transcription)).
- P5.4 A credential required by a form is entered through the platform's secure capture page, not through chat.

## P6 Maintenance Notes

- P6.1 OAuth access tokens are short-lived (approximately 1 hour for Google OAuth). An expired access token is refreshed by a real API call through the tool; a failed refresh indicates the refresh token, not the access token, is the problem.
- P6.2 OAuth applications in Testing publishing status (Google) issue refresh tokens that expire 7 days after issuance, regardless of activity. On expiry, the remedy is a full re-run of the authorization flow; no server-side recovery exists.
- P6.3 A cloud project used for free-tier services MUST NOT be linked to a billing account. Linking billing changes the plan (e.g., Firebase Spark to Blaze) and can activate trial credit the operator intends to avoid. Console upgrade prompts for such projects MUST NOT be confirmed.
- P6.4 On suspected compromise: revoke at the issuing console first, then re-acquire per P1, then update the storage domain. Rotation order matters: revocation before re-acquisition prevents two live credentials.
- P6.5 For the network egress capability (see P1), a stored API key that returns HTTP 401 MUST be treated as expired. The remedy is to mint a fresh key from the authorization code held in the Credential Vault; the stale key MUST NOT be retried repeatedly.

## Cross-References

- [01 · Team Architecture, A5 Collaborators](01-team-architecture.md#a5-collaborators)
- [06 · Field Lessons](06-field-lessons.md)
