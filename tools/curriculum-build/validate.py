#!/usr/bin/env python3
"""Validate generated curriculum markdown: no em or en dashes, balanced code fences, consistent table columns."""
import glob, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'curriculum')
problems = 0
for f in sorted(glob.glob(os.path.join(root, '*.md'))):
    lines = open(f, encoding='utf-8').read().split('\n')
    name = os.path.basename(f)
    fences = 0
    table = None
    for n, l in enumerate(lines, 1):
        if '—' in l or '–' in l:
            print(f'{name}:{n}: dash'); problems += 1
        if l.startswith('```'):
            fences += 1
        if fences % 2 == 0 and l.startswith('|'):
            cols = len(re.findall(r'(?<!\\)\|', l)) - 1
            if table is None:
                table = cols
            elif cols != table:
                print(f'{name}:{n}: table has {cols} columns, expected {table}'); problems += 1
        else:
            table = None
    if fences % 2:
        print(f'{name}: unbalanced code fences'); problems += 1
print('OK' if not problems else f'{problems} problem(s)')
sys.exit(1 if problems else 0)
