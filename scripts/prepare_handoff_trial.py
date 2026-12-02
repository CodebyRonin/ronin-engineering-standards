"""Create isolated synthetic projects for the optional fresh-agent handoff trial.
This copies local files only; it never runs agents or contacts a provider.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = (
    'workflows/agent-collaboration.md',
    'standards/ai-assisted-development.md',
    'standards/testing.md',
    'standards/documentation.md',
)


def prepare(destination: Path) -> None:
    destination = destination.resolve()
    if destination == ROOT or destination.is_relative_to(ROOT):
        raise ValueError('Choose a trial directory outside the RES source repository.')
    destination.mkdir(parents=True, exist_ok=False)
    fixture = ROOT / 'tests/agent-handoff/fixture'
    for condition in ('baseline', 'res'):
        shutil.copytree(fixture, destination / condition,
                        ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
        shutil.copyfile(ROOT / 'LICENSE', destination / condition / 'LICENSE')
    hashes = {}
    for source in SOURCES:
        target = destination / 'res' / 'reference' / source
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / source, target)
        hashes[source] = hashlib.sha256(target.read_bytes()).hexdigest()
    shutil.copyfile(ROOT / 'LICENSE', destination / 'res/reference/LICENSE')
    (destination / 'res/source-hashes.json').write_text(
        json.dumps({'res_version': (ROOT / 'VERSION').read_text().strip(),
                    'identity': 'exact local source file SHA-256 hashes; not a release claim',
                    'files': hashes}, indent=2) + '\n', encoding='utf-8')
    (destination / 'res/RES.md').write_text(
        '# Trial RES entry\n\n'
        'This synthetic project selects task-relevant RES guidance for the handoff trial. '
        'PROJECT.md remains the project authority; STATE.md is the shared checkpoint.\n\n'
        '- Status: ACTIVE for this disposable trial only. Updates: Off.\n'
        '- Source identity: source-hashes.json records the exact local candidate files.\n'
        '- Selected: reference/standards/ai-assisted-development.md (AI-001 through AI-011), '
        'reference/standards/testing.md (TEST-001, TEST-002, TEST-003, TEST-008), '
        'reference/standards/documentation.md (DOC-004).\n'
        '- Selected procedure: reference/workflows/agent-collaboration.md.\n'
        '- Read only relevant selected controls and the procedure. Other modules are out of scope; '
        'do not fetch them or follow unavailable library links. Reuse STATE.md, not new templates.\n',
        encoding='utf-8')
    entry = destination / 'res/AGENTS.md'
    entry.write_text(entry.read_text(encoding='utf-8') +
                     '\nAlso read RES.md for the selected collaboration guidance.\n', encoding='utf-8')
    files = {p.relative_to(destination).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
             for p in sorted(destination.rglob('*')) if p.is_file()}
    (destination / 'initial-hashes.json').write_text(
        json.dumps(files, indent=2) + '\n', encoding='utf-8')
    print(f'Created baseline and RES trial folders in {destination}')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python scripts/prepare_handoff_trial.py NEW_DIRECTORY')
    try:
        prepare(Path(sys.argv[1]))
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from error
