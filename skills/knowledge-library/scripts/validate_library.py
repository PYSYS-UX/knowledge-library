#!/usr/bin/env python3
"""Dependency-free structural checks for a focused Markdown library."""
from __future__ import annotations
import re
import sys
from urllib.parse import unquote
from pathlib import Path

REQUIRED = ('**→ Main idea:**', '## 🟢 Do this now', '## 🔴 Avoid', '## 🧭 Learn next', '## Sources')
SKIP = {'README.md', 'quick-reference.md', 'library-readme.md', 'trusted-sources.md'}
LINK = re.compile(r'(?<!!)\[[^]]+\]\(([^)#]+)(?:#[^)]+)?\)')

def main() -> int:
    if len(sys.argv) != 2:
        print('Usage: validate_library.py /path/to/library', file=sys.stderr)
        return 2
    root = Path(sys.argv[1]).expanduser().resolve()
    if not root.is_dir():
        print(f'Not a directory: {root}', file=sys.stderr)
        return 2
    docs = sorted(root.rglob('*.md'))
    errors: list[str] = []
    checked = 0
    for doc in docs:
        if doc.name in SKIP or 'templates' in doc.parts or 'sources' in doc.parts:
            continue
        checked += 1
        text = doc.read_text(encoding='utf-8')
        for heading in REQUIRED:
            if heading not in text:
                errors.append(f'{doc.relative_to(root)}: missing {heading}')
        for match in LINK.finditer(text):
            target = match.group(1)
            if '://' in target or target.startswith('mailto:'):
                continue
            if not (doc.parent / unquote(target)).resolve().exists():
                errors.append(f'{doc.relative_to(root)}: broken link {target}')
    print(f'Checked {checked} quick-reference document(s).')
    if errors:
        print(f'Found {len(errors)} issue(s):')
        print('\n'.join(f'- {error}' for error in errors))
        return 1
    print('No structural issues found.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
