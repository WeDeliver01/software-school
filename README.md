# Software School

Curriculum and platform design for an online software engineering and AI engineering academy.

## Layout

| Path | Contents |
|---|---|
| `curriculum/` | Generated course documents: programme overview, Modules 01 to 08, final capstone, the AI Engineering programme (overview, AI 01 to AI 09 and the AI capstone), platform and AI lecture production design, archive and cleanup notes. Start with `curriculum/00-programme-overview.md`. |
| `apps/web/` | Next.js prototype of the course site (storefront, member library, course player, knowledge checks, AI tutor panel), built from the curriculum content. See `apps/web/README.md`. |
| `tools/curriculum-build/` | The converter that produces `curriculum/` from the original source paste (`raw.txt`), plus authored additions. |

## Rebuilding the curriculum

```bash
cd tools/curriculum-build
python3 build.py
python3 validate.py
python3 check_code.py
```

`build.py` writes to `curriculum/` by default. `validate.py` checks for em and en dashes, unbalanced code fences and inconsistent table columns. `check_code.py` runs every self-contained Python demonstration in the AI packs and needs NumPy, pandas, scikit-learn, SciPy and PyTorch (CPU build is enough):

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install numpy pandas scikit-learn scipy
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

### Where content comes from

- `raw.txt`: the original flattened curriculum source. Line numbers in the `cfg_*.py` files refer to it, so do not insert or delete lines in it.
- `cfg_m01.py` to `cfg_m08.py`, `cfg_cap.py`: per-module conversion rules, tables and rewritten sections.
- `cfg_rest.py`: hand-written programme overview, AI Engineering overview, platform and production design, archive and notes.
- `cfg_enrich.py` with `enrich/mNN.txt`: visual direction, knowledge checks and answer keys added to each lesson. Format: `@NN` starts a lesson, `V:` adds a visual direction bullet, `Q:` and `A:` add a question and its answer, and an `A:` line on its own answers an existing question in order.

- `ai/*.src.md` with `ai_build.py`: the AI Engineering module packs and capstone. Plain Markdown passes through. `@@LESSON_TABLE@@` and `@@COMPETENCY_MAP@@` are generated from the lessons. A lesson starts with `=== NN | Title | format | COMPETENCY_ID` and the last is followed by `=== end`. Lesson lines are prefixed `O:` objective, `N:` narration, `V:` visual, `D:` demonstration, `P:` practical, `Q:`/`A:` question and answer, `E:` evidence; a `D:` line that opens a code fence starts a verbatim block.

Edit the sources and rebuild, rather than editing generated files in `curriculum/` by hand.
