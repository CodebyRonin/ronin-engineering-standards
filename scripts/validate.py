"""Check RES files, links and rule structure after a library change.
These checks do not assess whether a project follows RES.
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
RULE = re.compile(r'^## ([A-Z]+-[0-9]{3}) — (MUST|SHOULD|MAY) — (\S.*)$', re.M)
INDEX = re.compile(r'^\| \[[^\]]+\]\(([^)]+)\) \| `([A-Z]+)` \| (\d+) \|$', re.M)
LINK = re.compile(r'(?<!!)\[[^\]\n]+\]\(([^\s)]+)\)')
VERSION = re.compile(r'(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)')
REQUIRED = (
    'README.md', 'foundation/principles.md', 'foundation/governance.md',
    'docs/adoption.md', 'AGENTS.md', 'RES.md', 'templates/RES.md',
    'docs/customization.md', 'docs/removing-res.md', 'docs/maintaining.md',
    'CLAUDE.md', 'CHANGELOG.md', 'VERSION', 'CONTRIBUTING.md',
    'standards/README.md', 'workflows/README.md', 'profiles/README.md',
    'templates/README.md', 'templates/PROJECT.md', 'templates/AGENTS.md',
    'templates/audit.md', 'templates/exception.md', 'examples/README.md',
    'templates/PROJECT_STATE.md', 'templates/verification-plan.md',
    'templates/adoption-prompt.md', 'workflows/ai-session.md',
    'standards/project-lifecycle.md', 'workflows/project-assessment.md',
    'templates/project-assessment.md', 'templates/launch-plan.md',
)


def validate(root: Path) -> tuple[list[str], Counter[str]]:
    """Return errors and requirement-level counts. Check local paths, not anchors."""
    root = root.resolve()
    errors: list[str] = []
    counts: Counter[str] = Counter()
    ids: dict[str, Path] = {}
    for name in REQUIRED:
        if not (root / name).is_file():
            errors.append(f'Missing required file: {name}')

    version_file = root / 'VERSION'
    changelog = root / 'CHANGELOG.md'
    if version_file.is_file():
        version = version_file.read_text(encoding='utf-8').strip()
        if not VERSION.fullmatch(version):
            errors.append(f'Invalid VERSION: {version!r}')
        elif changelog.is_file() and not re.search(r'^## ' + re.escape(version) + r'(?:\s|$)', changelog.read_text(encoding='utf-8'), re.M):
            errors.append(f'CHANGELOG.md has no entry for {version}')

    index_path = root / 'standards/README.md'
    index_text = index_path.read_text(encoding='utf-8') if index_path.is_file() else ''
    rows = INDEX.findall(index_text)
    indexed = {name: (prefix, int(count)) for name, prefix, count in rows}
    if len(indexed) != len(rows):
        errors.append('Duplicate standards index entry')
    if len({prefix for _, prefix, _ in rows}) != len(rows):
        errors.append('Duplicate standards module prefix')
    modules = sorted(p for p in (root / 'standards').glob('*.md') if p.name != 'README.md')
    actual = {p.name for p in modules}
    if not modules:
        errors.append('No standards modules found')
    for name in sorted(actual ^ set(indexed)):
        errors.append(f'Standards index mismatch: {name}')

    for path in modules:
        name = path.relative_to(root)
        source = path.read_text(encoding='utf-8')
        matches = list(RULE.finditer(source))
        headings = re.findall(r'^## .*$', source, re.M)
        if len(headings) != len(matches) or not matches:
            errors.append(f'{name}: malformed or missing rule heading')
        if path.name in indexed:
            prefix, expected = indexed[path.name]
            if expected != len(matches):
                errors.append(f'{name}: index count {expected} != {len(matches)}')
            if any(not m.group(1).startswith(prefix + '-') for m in matches):
                errors.append(f'{name}: rule prefix differs from index')
        for i, match in enumerate(matches):
            rid, level, _ = match.groups()
            if rid in ids:
                errors.append(f'Duplicate rule ID {rid}: {ids[rid]} and {name}')
            ids[rid] = name
            counts[level] += 1
            end = matches[i+1].start() if i+1 < len(matches) else len(source)
            body = source[match.end():end]
            if not re.search(r'^\*\*Evidence:\*\* \S', body, re.M):
                errors.append(f'{name}: {rid} missing evidence guidance')
            if not body.strip() or body.strip().startswith('**Evidence:**'):
                errors.append(f'{name}: {rid} missing requirement text')

    if not re.search(r'^\*\*Total: ' + str(sum(counts.values())) + r' controls\.\*\*$', index_text, re.M):
        errors.append('Standards index total does not match actual controls')

    for path in sorted(root.rglob('*.md')):
        if any(part in {'.git', '.venv', '__pycache__'} for part in path.relative_to(root).parts):
            continue
        for target in LINK.findall(path.read_text(encoding='utf-8')):
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            dest = (path.parent / unquote(parsed.path)).resolve()
            if not dest.is_relative_to(root) or not dest.exists():
                errors.append(f'{path.relative_to(root)}: invalid local link {target}')
    return errors, counts


def main() -> int:
    errors, counts = validate(ROOT)
    if errors:
        print('\n'.join(f'ERROR: {e}' for e in errors), file=sys.stderr)
        return 1
    detail = ', '.join(f'{level}={counts[level]}' for level in ('MUST', 'SHOULD', 'MAY'))
    print(f'RES structure valid: {sum(counts.values())} controls ({detail}).')
    print('Application compliance is not assessed.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
