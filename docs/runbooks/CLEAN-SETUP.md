# Clean Setup Runbook

1. Clone the repository and enter its root.
2. Copy `.env.example` to `.env` and fill only required local secrets.
3. Run `scripts/bootstrap/check-prerequisites.sh`.
4. Install missing tools explicitly with `scripts/bootstrap/install-tools.sh --all`.
5. Authenticate Qoder with `qodercli`, then `/login`, or set `QODER_PERSONAL_ACCESS_TOKEN` outside Git.
6. Run `scripts/bootstrap/setup-qoder.sh`.
7. Run `scripts/bootstrap/setup-graphify.sh`.
8. Run `make validate-foundation`.
9. Do not start feature implementation until strict validation exits zero.
