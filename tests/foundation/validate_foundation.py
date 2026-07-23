#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ERRORS: list[str] = []
WARNINGS: list[str] = []
BLOCKERS: list[str] = []

REQUIRED_DOCS = [
    'README.md','AGENTS.md','CLAUDE.md','QODER.md','CONTRIBUTING.md','SECURITY.md','LICENSE',
    'docs/00-PROJECT-BRIEF.md','docs/01-PRODUCT-REQUIREMENTS.md','docs/02-SYSTEM-ARCHITECTURE.md',
    'docs/03-AGENTIC-ARCHITECTURE.md','docs/04-DATA-AND-EVIDENCE-MODEL.md',
    'docs/05-SECURITY-THREAT-MODEL.md','docs/06-TESTING-AND-EVALUATION-STRATEGY.md',
    'docs/07-OBSERVABILITY.md','docs/08-DEPLOYMENT-ARCHITECTURE.md','docs/09-ROADMAP-14-30-90.md',
    'docs/10-REPO-COMPOSITION-PLAN.md','docs/11-RISK-REGISTER.md','docs/12-HERO-DEMO-SPEC.md',
    'docs/architecture/ADAPTIVE-COGNITIVE-RUNTIME.md','docs/context/SOURCE-OF-TRUTH.md',
    'docs/context/GLOSSARY.md','docs/context/ASSUMPTIONS.md','docs/context/OPEN-QUESTIONS.md',
    'docs/context/DECISION-LOG.md','docs/context/PROJECT-MEMORY.md','docs/context/FAILURE-LEARNINGS.md',
    'docs/context/DEPENDENCY-MAP.md','docs/research/FOUNDATION_AUDIT.md','docs/adr/README.md',
    'docs/runbooks/MCP-SETUP.md','docs/runbooks/SKILLS-VALIDATION.md','docs/runbooks/CLEAN-SETUP.md',
    'docs/runbooks/ROLLBACK.md','Makefile','.mcp.json','.env.example','pyproject.toml'
]

EXPECTED_ADRS = 32
EXPECTED_SKILLS = 22
EXPECTED_AGENTS = 14


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def parse_frontmatter(path: Path) -> dict[str, object]:
    text = path.read_text(encoding='utf-8')
    lines = text.splitlines()
    if not lines or lines[0].strip() != '---':
        raise ValueError('missing opening ---')
    try:
        end = lines[1:].index('---') + 1
    except ValueError as exc:
        raise ValueError('missing closing ---') from exc
    data: dict[str, object] = {}
    current_list: str | None = None
    for raw in lines[1:end]:
        if not raw.strip():
            continue
        if raw.startswith('  - ') and current_list:
            assert isinstance(data[current_list], list)
            data[current_list].append(raw[4:].strip())
            continue
        if ':' not in raw:
            continue
        key, value = raw.split(':', 1)
        key, value = key.strip(), value.strip()
        if value == '':
            data[key] = []
            current_list = key
        else:
            data[key] = value
            current_list = None
    return data


def check_required_docs() -> None:
    for item in REQUIRED_DOCS:
        p = ROOT / item
        if not p.exists() or p.stat().st_size == 0:
            ERRORS.append(f'missing or empty required file: {item}')
    adrs = sorted((ROOT/'docs/adr').glob('ADR-*.md'))
    if len(adrs) != EXPECTED_ADRS:
        ERRORS.append(f'expected {EXPECTED_ADRS} ADRs, found {len(adrs)}')
    prompts = sorted((ROOT/'docs/prompts').glob('*.md'))
    if len(prompts) != 10:
        ERRORS.append(f'expected 10 Qoder prompts, found {len(prompts)}')


def _is_external_allowed(p: Path) -> bool:
    return p.parent == ROOT / 'external' and p.name in {'README.md', 'REFERENCE_LOCK.json'}


def _is_product_file(p: Path) -> bool:
    if '/.git/' in str(p):
        return False
    if 'node_modules' in p.parts:
        return False
    if '.next' in p.parts:
        return False
    if 'external' in p.parts and not _is_external_allowed(p):
        return False
    return True


def check_docs_quality() -> None:
    skip = {Path('docs/research/MASTER_PROMPT_SOURCE.md')}
    placeholder = re.compile(r'\b(?:TODO|TBD|FIXME|add details here)\b', re.I)
    for p in ROOT.rglob('*.md'):
        if not _is_product_file(p):
            continue
        if Path(rel(p).replace('\\', '/')) in skip:
            continue
        text = p.read_text(encoding='utf-8', errors='replace')
        if not text.strip():
            ERRORS.append(f'empty markdown: {rel(p)}')
        hits = placeholder.findall(text)
        if hits:
            ERRORS.append(f'forbidden placeholder in {rel(p)}: {sorted(set(h.upper() for h in hits))}')
    # Relative Markdown links only; external URLs and anchors are ignored.
    link_re = re.compile(r'\[[^\]]+\]\(([^)]+)\)')
    for p in ROOT.rglob('*.md'):
        if not _is_product_file(p):
            continue
        if Path(rel(p).replace('\\', '/')) in {Path('docs/research/MASTER_PROMPT_SOURCE.md')}:
            continue
        text = p.read_text(encoding='utf-8', errors='replace')
        for target in link_re.findall(text):
            target = target.split('#',1)[0].strip()
            if not target or '://' in target or target.startswith('mailto:'):
                continue
            candidate = (p.parent / target).resolve()
            if not candidate.exists():
                ERRORS.append(f'broken relative link in {rel(p)} -> {target}')


def check_json() -> None:
    for p in list(ROOT.rglob('*.json')):
        if not _is_product_file(p):
            continue
        try:
            json.loads(p.read_text(encoding='utf-8'))
        except Exception as exc:
            ERRORS.append(f'invalid JSON {rel(p)}: {exc}')


def check_rules() -> None:
    rule_files = sorted((ROOT/'.qoder/rules').glob('*.md'))
    total = sum(len(p.read_text(encoding='utf-8')) for p in rule_files)
    if total >= 100_000:
        ERRORS.append(f'Qoder rule character budget exceeded: {total}')
    if len(rule_files) < 17:
        ERRORS.append(f'expected at least 17 Qoder rule files, found {len(rule_files)}')


def check_skills() -> None:
    skill_files = sorted((ROOT/'.qoder/skills').glob('*/SKILL.md'))
    if len(skill_files) != EXPECTED_SKILLS:
        ERRORS.append(f'expected {EXPECTED_SKILLS} skills, found {len(skill_files)}')
    names: set[str] = set()
    for p in skill_files:
        try:
            fm = parse_frontmatter(p)
        except ValueError as exc:
            ERRORS.append(f'invalid Skill frontmatter {rel(p)}: {exc}')
            continue
        name = str(fm.get('name',''))
        desc = str(fm.get('description',''))
        if name != p.parent.name:
            ERRORS.append(f'Skill name/path mismatch {rel(p)}: {name!r}')
        if not re.fullmatch(r'[a-z0-9-]{1,64}', name):
            ERRORS.append(f'invalid Skill name {rel(p)}: {name!r}')
        if not desc.startswith('Use when'):
            ERRORS.append(f'Skill description must start with "Use when": {rel(p)}')
        if len(desc) > 1024:
            ERRORS.append(f'Skill description too long: {rel(p)}')
        if name in names:
            ERRORS.append(f'duplicate Skill name: {name}')
        names.add(name)
        body = p.read_text(encoding='utf-8')
        for heading in ['## Workflow','## Evidence requirement','## Completion criteria','## Stop condition','## Pressure scenarios']:
            if heading not in body:
                ERRORS.append(f'missing {heading} in {rel(p)}')


def check_agents() -> None:
    files = sorted((ROOT/'.qoder/agents').glob('*.md'))
    if len(files) != EXPECTED_AGENTS:
        ERRORS.append(f'expected {EXPECTED_AGENTS} agents, found {len(files)}')
    known_skills = {p.parent.name for p in (ROOT/'.qoder/skills').glob('*/SKILL.md')}
    by_name: dict[str, dict[str, object]] = {}
    for p in files:
        try:
            fm = parse_frontmatter(p)
        except ValueError as exc:
            ERRORS.append(f'invalid Agent frontmatter {rel(p)}: {exc}')
            continue
        name = str(fm.get('name',''))
        if name != p.stem:
            ERRORS.append(f'Agent name/path mismatch {rel(p)}: {name!r}')
        if not fm.get('description'):
            ERRORS.append(f'Agent missing description: {rel(p)}')
        tools = [x.strip() for x in str(fm.get('tools','')).split(',') if x.strip()]
        skills = fm.get('skills',[])
        if not isinstance(skills,list):
            ERRORS.append(f'Agent skills not a list: {rel(p)}')
            skills=[]
        missing = [x for x in skills if x not in known_skills]
        if missing:
            ERRORS.append(f'Agent references unknown Skills {rel(p)}: {missing}')
        by_name[name]={'tools':tools,'skills':skills,'mcp':fm.get('mcpServers',[])}
    for name in ['repository-analyst','fault-localizer','functional-judge','ux-judge']:
        tools = by_name.get(name,{}).get('tools',[])
        if 'Bash' in tools or 'Edit' in tools or 'Write' in tools:
            ERRORS.append(f'least-privilege violation: {name} has mutating tool {tools}')
    verifier_tools = by_name.get('verification-agent',{}).get('tools',[])
    if 'Edit' in verifier_tools or 'Write' in verifier_tools:
        ERRORS.append('verification-agent must not have Edit or Write')
    patch_tools = by_name.get('patch-agent',{}).get('tools',[])
    if not {'Edit','Write','Bash'}.issubset(set(patch_tools)):
        ERRORS.append('patch-agent lacks required constrained mutation tools')


def check_mcp() -> None:
    p = ROOT/'.mcp.json'
    try:
        data=json.loads(p.read_text(encoding='utf-8'))
    except Exception as exc:
        ERRORS.append(f'invalid .mcp.json: {exc}')
        return
    servers=data.get('mcpServers',{})
    for name in ['playwright','graphify']:
        if name not in servers:
            ERRORS.append(f'missing MCP server: {name}')
    if servers.get('playwright',{}).get('command') != 'npx':
        ERRORS.append('Playwright MCP must use npx command')
    if servers.get('graphify',{}).get('command') != 'graphify-mcp':
        ERRORS.append('Graphify MCP must use verified graphify-mcp console command')


def check_secrets() -> None:
    patterns = [
        re.compile(r'AIza[0-9A-Za-z_-]{30,}'),
        re.compile(r'sk-[0-9A-Za-z]{20,}'),
        re.compile(r'gh[pousr]_[0-9A-Za-z]{20,}'),
        re.compile(r'QODER_PERSONAL_ACCESS_TOKEN\s*=\s*[^\s#]+')
    ]
    for p in ROOT.rglob('*'):
        if not p.is_file() or '/.git/' in str(p) or p.suffix in {'.zip','.png','.jpg','.webp'}:
            continue
        if not _is_product_file(p):
            continue
        text=p.read_text(encoding='utf-8',errors='ignore')
        for pattern in patterns:
            for match in pattern.finditer(text):
                value=match.group(0)
                if value.endswith('=') or value.endswith('=<YOUR_TOKEN>'):
                    continue
                ERRORS.append(f'possible committed secret in {rel(p)}: {value[:18]}…')


def _wsl_path(p: Path) -> str:
    # Convert Windows path to a WSL-compatible /mnt/<drive>/... path.
    s = p.resolve().as_posix()
    if len(s) >= 2 and s[1] == ':':
        s = s.replace(':', '', 1)
        s = f'/mnt/{s[0].lower()}{s[1:]}'
    return s


def check_shell_syntax() -> None:
    for p in ROOT.glob('scripts/**/*.sh'):
        if not _is_product_file(p):
            continue
        bash_path = _wsl_path(p)
        proc=subprocess.run(['bash','-n',bash_path],capture_output=True,text=True)
        if proc.returncode:
            ERRORS.append(f'bash syntax error {rel(p)}: {proc.stderr.strip()}')


def check_external() -> None:
    for cmd,label in [('docker','Docker'),('qodercli','Qoder CLI'),('graphify','Graphify CLI'),('graphify-mcp','Graphify MCP')]:
        if shutil.which(cmd) is None:
            BLOCKERS.append(f'{label} is not installed in the current environment')
    graph=ROOT/'graphify-out/graph.json'
    if not graph.exists() or graph.stat().st_size == 0:
        BLOCKERS.append('real graphify-out/graph.json is missing')
    status=ROOT/'graphify-out/STATUS.json'
    if status.exists():
        try:
            state=json.loads(status.read_text(encoding='utf-8')).get('state')
            if state != 'READY':
                BLOCKERS.append(f'Graphify status is {state}')
        except Exception as exc:
            ERRORS.append(f'invalid Graphify status JSON: {exc}')


def main() -> int:
    parser=argparse.ArgumentParser()
    parser.add_argument('--allow-external-blockers',action='store_true')
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--only-docs',action='store_true')
    group.add_argument('--only-skills',action='store_true')
    group.add_argument('--only-agents',action='store_true')
    group.add_argument('--only-mcp',action='store_true')
    group.add_argument('--only-qoder',action='store_true')
    args=parser.parse_args()

    if args.only_docs:
        check_required_docs(); check_docs_quality(); check_json(); check_secrets()
    elif args.only_skills:
        check_skills()
    elif args.only_agents:
        check_agents()
    elif args.only_mcp:
        check_mcp()
    elif args.only_qoder:
        check_rules(); check_skills(); check_agents(); check_mcp()
    else:
        check_required_docs(); check_docs_quality(); check_json(); check_rules(); check_skills(); check_agents(); check_mcp(); check_secrets(); check_shell_syntax(); check_external()

    print('AutoQA Foundation Validation')
    print(f'errors={len(ERRORS)} warnings={len(WARNINGS)} external_blockers={len(BLOCKERS)}')
    for item in ERRORS: print(f'ERROR   {item}')
    for item in WARNINGS: print(f'WARNING {item}')
    for item in BLOCKERS: print(f'BLOCKER {item}')

    if ERRORS:
        return 1
    if BLOCKERS and not args.allow_external_blockers:
        return 2
    print('RESULT  PASS' if not BLOCKERS else 'RESULT  PASS_WITH_EXTERNAL_BLOCKERS')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
