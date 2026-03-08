#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = [
    ROOT / 'logs' / 'agent_conversation.jsonl',
    ROOT / 'logs' / 'system_events.log',
    ROOT / 'logs' / 'error_report.json',
    ROOT / 'logs' / 'error_screenshots',
    ROOT / 'memory' / 'context_snapshot.json',
    ROOT / 'memory' / 'role_skills.yaml',
    ROOT / 'reports' / 'test_summary.md',
    ROOT / 'reports' / 'experience_notes.md',
    ROOT / 'meta' / 'env_info.json',
    ROOT / 'meta' / 'execution_id.txt',
]

def main() -> int:
    missing = [str(path.relative_to(ROOT)) for path in REQUIRED if not path.exists()]
    if missing:
        print('Missing artifacts:')
        for path in missing:
            print(f'- {path}')
        return 1
    try:
        json.loads((ROOT / 'meta' / 'env_info.json').read_text(encoding='utf-8'))
        json.loads((ROOT / 'logs' / 'error_report.json').read_text(encoding='utf-8'))
        json.loads((ROOT / 'memory' / 'context_snapshot.json').read_text(encoding='utf-8'))
    except json.JSONDecodeError as exc:
        print(f'Invalid JSON artifact: {exc}')
        return 1
    if not (ROOT / 'logs' / 'error_screenshots').is_dir():
        print('error_screenshots is not a directory')
        return 1
    print('Artifact validation passed.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
