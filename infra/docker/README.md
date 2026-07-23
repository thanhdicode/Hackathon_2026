# Docker development environment

This directory contains Dockerfiles and a Docker Compose file for local development.

- No host Docker socket is mounted into untrusted containers.
- The patch worker runs in an isolated sandbox with no new privileges.
- Browser worker network is controlled through the control-plane service.
- Writable mounts are used only for `/tmp` and workspace volumes where necessary.
- Resource limits are documented inline.
- Health checks are configured for PostgreSQL and Redis.
- `.env.example` contains placeholder values only; secrets are not committed.

Usage:

```bash
docker compose -f infra/docker/docker-compose.yml up --build
```

Deployment to Cloud Run is documented in `docs/08-DEPLOYMENT-ARCHITECTURE.md`.
