#!/usr/bin/env python3
"""Run self-contained Python demonstration blocks from the AI module files.

A block is run only if it imports nothing outside the allowed libraries and reads no files,
calls no APIs and contains no placeholders. Usage: python check_code.py [curriculum_dir]
"""
import glob, os, re, subprocess, sys, tempfile

root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'curriculum')
ALLOWED = {'numpy', 'torch', 'scipy', 'sklearn', 'pandas', 're', 'math', 'json', 'random', 'collections', 'dataclasses', 'typing', 'statistics', 'itertools', 'functools'}
SKIP = re.compile(r'read_csv|open\(|anthropic|\.\.\.|requests|httpx|fastapi|from mathkit|plt\.|input\(|os\.environ|sqlalchemy|psycopg|pgvector|sentence_transformers|redis|uvicorn|pydantic|langgraph|mlflow|joblib\.load|\bdf\[|\bdf\.')
ran = failed = skipped = 0
for f in sorted(glob.glob(os.path.join(root, '10-*.md'))):
    text = open(f, encoding='utf-8').read()
    for n, block in enumerate(re.findall(r'```python\n(.*?)```', text, re.S), 1):
        mods = {m.split('.')[0] for m in re.findall(r'^\s*(?:from|import)\s+([\w.]+)', block, re.M)}
        if mods - ALLOWED or SKIP.search(block):
            skipped += 1
            continue
        with tempfile.NamedTemporaryFile('w', suffix='.py', delete=False) as t:
            t.write(block)
        r = subprocess.run([sys.executable, t.name], capture_output=True, text=True, timeout=120, cwd=tempfile.gettempdir())
        os.unlink(t.name)
        ran += 1
        if r.returncode:
            failed += 1
            print(f'FAIL {os.path.basename(f)} block {n}:\n{block}\n{r.stderr[-800:]}')
print(f'ran {ran}, failed {failed}, skipped {skipped}')
sys.exit(1 if failed else 0)
