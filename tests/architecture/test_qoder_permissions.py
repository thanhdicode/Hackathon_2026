from pathlib import Path


def _agent_tools(name: str) -> list[str]:
    text = (Path(__file__).resolve().parents[2] / ".qoder" / "agents" / f"{name}.md").read_text(encoding="utf-8")
    in_fm = False
    tools_value = ""
    for line in text.splitlines():
        if line.strip() == "---":
            in_fm = not in_fm
            continue
        if in_fm and line.startswith("tools:"):
            tools_value = line.split(":", 1)[1].strip()
            break
    return [t.strip() for t in tools_value.split(",") if t.strip()]


def test_repository_analyst_is_read_only() -> None:
    tools = _agent_tools("repository-analyst")
    assert not any(t in tools for t in ("Bash", "Edit", "Write"))

def test_fault_localizer_is_read_only() -> None:
    tools = _agent_tools("fault-localizer")
    assert not any(t in tools for t in ("Bash", "Edit", "Write"))

def test_patch_agent_has_mutation_tools() -> None:
    tools = _agent_tools("patch-agent")
    assert {"Bash", "Edit", "Write"} <= set(tools)

def test_verification_agent_no_edit_write() -> None:
    tools = _agent_tools("verification-agent")
    assert "Edit" not in tools
    assert "Write" not in tools
