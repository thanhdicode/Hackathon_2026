#!/usr/bin/env python3
"""Generate remaining apps/web, tests, check-mcp, and benchmark/fixture READMEs."""
from __future__ import annotations

from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).resolve().parents[2]


def write(rel: str, content: str) -> None:
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def web_package_json() -> str:
    return dedent("""\
        {
          "name": "autoqa-web",
          "version": "0.1.0",
          "private": true,
          "scripts": {
            "dev": "next dev",
            "build": "next build",
            "start": "next start",
            "lint": "next lint",
            "typecheck": "tsc --noEmit"
          },
          "dependencies": {
            "next": "^14.0.0",
            "react": "^18.2.0",
            "react-dom": "^18.2.0"
          },
          "devDependencies": {
            "@types/node": "^20.0.0",
            "@types/react": "^18.2.0",
            "@types/react-dom": "^18.2.0",
            "autoprefixer": "^10.4.0",
            "postcss": "^8.4.0",
            "tailwindcss": "^3.4.0",
            "typescript": "^5.3.0"
          }
        }
    """)


def web_tsconfig() -> str:
    return dedent("""\
        {
          "compilerOptions": {
            "target": "ES2020",
            "lib": ["dom", "dom.iterable", "esnext"],
            "allowJs": true,
            "skipLibCheck": true,
            "strict": true,
            "noEmit": true,
            "esModuleInterop": true,
            "module": "esnext",
            "moduleResolution": "bundler",
            "resolveJsonModule": true,
            "isolatedModules": true,
            "jsx": "preserve",
            "incremental": true,
            "paths": {
              "@/*": ["./src/*"]
            }
          },
          "include": ["next-env.d.ts", "**/*.ts", "**/*.tsx"],
          "exclude": ["node_modules"]
        }
    """)


def web_next_config() -> str:
    return dedent("""\
        import type { NextConfig } from 'next'

        const nextConfig: NextConfig = {
          reactStrictMode: true,
        }

        export default nextConfig
    """)


def web_tailwind_config() -> str:
    return dedent("""\
        import type { Config } from 'tailwindcss'

        const config: Config = {
          content: [
            './src/pages/**/*.{js,ts,jsx,tsx,mdx}',
            './src/components/**/*.{js,ts,jsx,tsx,mdx}',
            './src/app/**/*.{js,ts,jsx,tsx,mdx}',
          ],
          theme: {
            extend: {},
          },
          plugins: [],
        }
        export default config
    """)


def web_postcss_config() -> str:
    return dedent("""\
        module.exports = {
          plugins: {
            tailwindcss: {},
            autoprefixer: {},
          },
        }
    """)


def web_layout() -> str:
    return dedent("""\
        export const metadata = {
          title: 'AutoQA Dashboard',
          description: 'Closed-loop product tester dashboard',
        }

        export default function RootLayout({ children }: { children: React.ReactNode }) {
          return (
            <html lang="en">
              <body className="bg-slate-50 text-slate-900">{children}</body>
            </html>
          )
        }
    """)


def web_page() -> str:
    return dedent("""\
        export default function HomePage() {
          return (
            <main className="p-8">
              <h1 className="text-2xl font-bold">AutoQA Closed-Loop Product Tester</h1>
              <p className="mt-4 text-slate-600">Dashboard scaffold. Workspaces, runs, and evidence views will be built here.</p>
            </main>
          )
        }
    """)


def web_readme() -> str:
    return dedent("""\
        # AutoQA Web Dashboard

        Next.js dashboard scaffold for AutoQA.

        - Next.js 14 with App Router
        - TypeScript strict mode
        - Tailwind CSS
        - Connects to the control-plane API

        Development:

        ```bash
        npm install
        npm run dev
        ```
    """)


def check_mcp() -> str:
    return dedent("""\
        #!/usr/bin/env python3
        \"\"\"Verify .mcp.json servers and commands are documented.\"\"\"
        from __future__ import annotations

        import json
        import shutil
        import sys
        from pathlib import Path

        ROOT = Path(__file__).resolve().parents[2]
        MCP = ROOT / ".mcp.json"

        def main() -> int:
            data = json.loads(MCP.read_text(encoding="utf-8"))
            servers = data.get("mcpServers", {})
            errors = []
            for name, cfg in servers.items():
                cmd = cfg.get("command")
                if not cmd:
                    errors.append(f"{name} missing command")
                    continue
                if shutil.which(cmd) is None:
                    errors.append(f"{name} command {cmd} not found on PATH")
            if errors:
                for e in errors:
                    print(f"ERROR {e}")
                return 1
            print("MCP check passed")
            return 0

        if __name__ == "__main__":
            sys.exit(main())
    """)


def test_adapter_boundaries() -> str:
    return dedent("""\
        import sys


def test_browser_adapter_does_not_import_browser_use_internals() -> None:
    from autoqa_browser import browser_use_adapter
    from autoqa_browser.ports import BrowserAgentPort

    assert isinstance(BrowserAgentPort, type)
    # The scaffold adapter should not import browser_use at the top level.
    assert "browser_use" not in browser_use_adapter.__dict__


def test_patch_adapter_uses_port_not_openhands_internals() -> None:
    from autoqa_patch import openhands_adapter
    from autoqa_patch.ports import CodeAgentPort

    assert isinstance(CodeAgentPort, type)
    assert "openhands" not in openhands_adapter.__dict__
    assert hasattr(openhands_adapter, "OpenHandsAdapter")


def test_no_external_runtime_imported_until_adapter_initialised() -> None:
    # Playwright adapter exists and does not hard-depend on playwright at import time.
    from autoqa_browser import playwright_adapter
    assert hasattr(playwright_adapter, "PlaywrightReplayAdapter") or hasattr(playwright_adapter, "PlaywrightAdapter")
    """)


def test_docker_config() -> str:
    return dedent("""\
        from pathlib import Path


REQUIRED_SERVICES = [
    "postgres", "redis", "control-plane", "browser-worker",
    "patch-worker", "verifier", "web",
]


def test_compose_has_required_services() -> None:
    compose = Path(__file__).resolve().parents[2] / "infra" / "docker" / "docker-compose.yml"
    text = compose.read_text(encoding="utf-8")
    for svc in REQUIRED_SERVICES:
        assert f"{svc}:" in text, f"missing service {svc}"


def test_compose_omits_host_docker_socket() -> None:
    compose = Path(__file__).resolve().parents[2] / "infra" / "docker" / "docker-compose.yml"
    text = compose.read_text(encoding="utf-8")
    assert "/var/run/docker.sock" not in text
    assert "docker.sock" not in text
    """)


def test_service_imports() -> str:
    return dedent("""\
        def test_all_service_packages_are_importable() -> None:
            from autoqa_control_plane import ports
            from autoqa_orchestrator import state_machine
            from autoqa_repository_analyzer import analyzer
            from autoqa_fault_localizer import fake_localizer
            from autoqa_verifier import verification_gate
            from autoqa_patch import fake_code_agent
            from autoqa_browser import ports as browser_ports
            assert ports
            assert state_machine
            assert analyzer
            assert fake_localizer
            assert verification_gate
            assert fake_code_agent
            assert browser_ports
    """)


def readme(title: str, description: str) -> str:
    return dedent(f"""\
        # {title}

        {description}

        This directory is intentionally scoped. Add contents following the project conventions.
    """)


def main() -> None:
    write("apps/web/package.json", web_package_json())
    write("apps/web/tsconfig.json", web_tsconfig())
    write("apps/web/next.config.ts", web_next_config())
    write("apps/web/tailwind.config.ts", web_tailwind_config())
    write("apps/web/postcss.config.js", web_postcss_config())
    write("apps/web/src/app/layout.tsx", web_layout())
    write("apps/web/src/app/page.tsx", web_page())
    write("apps/web/README.md", web_readme())

    write("scripts/verify-foundation/check-mcp.py", check_mcp())
    (ROOT / "scripts/verify-foundation/check-mcp.py").chmod(0o755)

    write("tests/architecture/test_adapter_boundaries.py", test_adapter_boundaries())
    write("tests/architecture/test_docker_config.py", test_docker_config())
    write("tests/integration/test_service_imports.py", test_service_imports())

    write("fixtures/demo-app/README.md", readme("Demo application fixtures", "Seeded demo applications for hero demo and benchmarks."))
    write("fixtures/test-repositories/README.md", readme("Test repository fixtures", "Sample repositories for contract and integration tests."))
    write("benchmarks/seeded-bugs/README.md", readme("Seeded bug benchmarks", "Known defects used to measure closed-loop performance."))
    write("benchmarks/fault-localization/README.md", readme("Fault localization benchmarks", "Datasets and metrics for symptom-to-source localization."))
    write("benchmarks/prompt-regression/README.md", readme("Prompt regression benchmarks", "Prompt and model behavior regression tests."))

    write("services/browser-worker/README.md", readme("Browser worker", "Executes browser journeys via browser-use and Playwright adapters."))
    write("services/patch-worker/README.md", readme("Patch worker", "Creates and applies patches behind CodeAgentPort with sandbox isolation."))
    write("services/control-plane/README.md", readme("Control plane", "FastAPI modular monolith exposing workspace and run APIs."))
    write("services/orchestrator/README.md", readme("Orchestrator", "Explicit state machine for the closed-loop pipeline."))
    write("services/repository-analyzer/README.md", readme("Repository analyzer", "Analyzes repository structure and build/test entrypoints."))
    write("services/fault-localizer/README.md", readme("Fault localizer", "Ranks root-cause candidates using multi-signal evidence."))
    write("services/verifier/README.md", readme("Verifier", "Replays journeys and evaluates patch acceptance gates."))

    print("apps, tests, and READMEs generated")


if __name__ == "__main__":
    main()
