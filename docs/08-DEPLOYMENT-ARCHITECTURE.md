# Deployment Architecture

## Local development

- Docker Compose for control plane, metadata database, artifact emulator, and queue.
- Disposable worker containers for browser, patch/build, and verifier.
- Local Playwright browsers installed inside worker image, not host.

## Cloud target

- Cloud Run service: dashboard API/control plane.
- Cloud Run services or Jobs: browser and verifier workers depending latency needs.
- Isolated patch/build job with restricted service account and egress.
- Managed PostgreSQL for metadata.
- Cloud Storage for encrypted artifacts.
- Task queue for bounded asynchronous work.
- Secret Manager for provider and test credentials.
- Firebase Authentication or equivalent for workspace login.
- Artifact Registry for pinned worker images.

## Scaling and limits

- One run owns bounded worker concurrency.
- Per-step timeout and total-run budget are mandatory.
- Workers are idempotent against task IDs.
- Stale sessions and sandboxes are reaped automatically.
- Browser and patch workloads use separate service accounts.

## Egress

Control plane can reach approved model APIs and storage. Browser worker can reach only authorized target domains and required identity providers. Patch worker reaches pinned package registries and approved repository hosts. Metadata endpoints and arbitrary internet are denied.

## Rollback

Deploy immutable revisions, retain prior control-plane revision, version contracts, and cancel queued work incompatible with a rollback. Patches never mutate the source repository directly; they remain branch/diff artifacts until human approval.
