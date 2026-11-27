#!/usr/bin/env python3
"""Install selected skills for Codex and/or Claude Code."""
import argparse
import shutil
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--target', required=True, choices=['codex', 'claude', 'both'])
    parser.add_argument('--scope', required=True, choices=['user', 'project'])
    parser.add_argument('--dest', help='Project root; required for project scope')
    parser.add_argument('--skill', action='append', help='Skill name; repeat to select multiple')
    parser.add_argument('--force', action='store_true', help='Replace existing skill directories')
    args = parser.parse_args()
    if args.scope == 'project' and not args.dest:
        parser.error('--dest is required for project scope')
    source = Path(__file__).resolve().parent.parent / 'skills'
    available = {p.name: p for p in source.iterdir() if p.is_dir() and (p / 'SKILL.md').is_file()}
    selected = args.skill or sorted(available)
    if set(selected) - available.keys():
        parser.error('Unknown skill: ' + ', '.join(sorted(set(selected) - available.keys())))
    base = Path.home() if args.scope == 'user' else Path(args.dest).expanduser().resolve()
    targets = ['codex', 'claude'] if args.target == 'both' else [args.target]
    for target in targets:
        root = base / ('.agents' if target == 'codex' else '.claude') / 'skills'
        root.mkdir(parents=True, exist_ok=True)
        for name in selected:
            dest = root / name
            if dest.is_symlink() or (dest.exists() and not dest.is_dir()):
                raise SystemExit(f'Refusing unexpected target: {dest}')
            if dest.exists():
                if not args.force:
                    print(f'SKIP {dest} (already exists)')
                    continue
                shutil.rmtree(dest)
            shutil.copytree(available[name], dest)
            print(f'INSTALLED {dest}')


if __name__ == '__main__':
    main()
