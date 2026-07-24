"""Write an autoqa.pth file so workspace packages are importable outside pytest."""

import site
import sys
import tomllib
from pathlib import Path


def main() -> None:
    repo = Path(__file__).resolve().parents[2]
    pyproject = tomllib.loads((repo / "pyproject.toml").read_text(encoding="utf-8"))
    paths = pyproject["tool"]["pytest"]["ini_options"]["pythonpath"]

    site_dirs = site.getsitepackages()
    if not site_dirs:
        print("No site-packages directory found", file=sys.stderr)
        sys.exit(1)

    # Prefer the explicit Lib/site-packages entry if present.
    site_dir = next((p for p in site_dirs if str(p).endswith("Lib\\site-packages")), site_dirs[-1])
    pth = Path(site_dir) / "autoqa.pth"

    lines = [str((repo / p).resolve()) for p in paths if p not in (".", "scripts")]
    pth.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {pth} with {len(lines)} entries")


if __name__ == "__main__":
    main()
