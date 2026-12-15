"""Render public project entries into the README without network access."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
START, END = '<!-- directory -->', '<!-- /directory -->'
PUBLIC = {'dwd-drip-visualizer6.3', 'Dwd-Visualizer-', 'EMERGENT', 'DeFooocus'}
STATUSES = {'Available', 'Design', 'Prototype', 'Legacy', 'Separate fork'}


def render(items):
    names, links = set(), set()
    rows = []
    for item in items:
        if set(item) != {'name', 'status', 'description', 'repo'}:
            raise ValueError('Unexpected project fields')
        name, status, desc, repo = (item[k] for k in ('name', 'status', 'description', 'repo'))
        if not all(isinstance(s, str) and s.strip() and not re.search(r'[<>|\[\]\r\n]|https?://', s)
                   for s in (name, desc)):
            raise ValueError('Use plain text and the dedicated repository field')
        if name.casefold() in names or status not in STATUSES:
            raise ValueError('Duplicate name or unrecognized stage')
        names.add(name.casefold())
        if repo is not None:
            if repo not in PUBLIC or repo in links:
                raise ValueError('Duplicate or unreviewed destination')
            links.add(repo)
            name = f'[{name}](https://github.com/gdoss5150/{repo})'
        elif status == 'Available':
            raise ValueError('Available projects need a public destination')
        rows.append(f'| {name} | {status} | {desc} |')
    if not rows:
        raise ValueError('Empty directory')
    return '\n'.join(['| Project | Stage | What it does |', '| --- | --- | --- |', *rows])


def update(readme, items):
    if readme.count(START) != 1 or readme.count(END) != 1 or readme.index(END) < readme.index(START):
        raise ValueError('Expected one ordered pair of directory markers')
    return readme.split(START)[0] + START + '\n\n' + render(items) + '\n\n' + END + readme.split(END)[1]


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    path = ROOT / 'README.md'
    original = path.read_text(encoding='utf8')
    expected = update(original, json.loads((ROOT / 'projects.json').read_text(encoding='utf8')))
    if args.write:
        path.write_text(expected, encoding='utf8')
    elif expected != original:
        raise SystemExit('Run python3 scripts/directory.py --write')
    for dest in re.findall(r'\]\(([^)]+)\)', expected):
        if not dest.startswith('https://github.com/gdoss5150/') and not (ROOT / dest).is_file():
            raise SystemExit('Unexpected or missing link target')
    print('Directory and local links checked')
