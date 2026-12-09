# Software School

Curriculum and platform design for an online software engineering and AI engineering academy.

## Layout

| Path | Contents |
|---|---|
| `curriculum/` | Generated course documents: programme overview, Modules 01 to 08, final capstone, AI Engineering programme, platform and AI lecture production design, archive and cleanup notes. Start with `curriculum/00-programme-overview.md`. |
| `tools/curriculum-build/` | The converter that produces `curriculum/` from the original source paste (`raw.txt`), plus authored additions. |

## Rebuilding the curriculum

```bash
cd tools/curriculum-build
python3 build.py
python3 validate.py
```

`build.py` writes to `curriculum/` by default. `validate.py` checks for em and en dashes, unbalanced code fences and inconsistent table columns.

### Where content comes from

- `raw.txt`: the original flattened curriculum source. Line numbers in the `cfg_*.py` files refer to it, so do not insert or delete lines in it.
- `cfg_m01.py` to `cfg_m08.py`, `cfg_cap.py`: per-module conversion rules, tables and rewritten sections.
- `cfg_rest.py`: hand-written programme overview, AI Engineering programme, platform and production design, archive and notes.
- `cfg_enrich.py` with `enrich/mNN.txt`: visual direction, knowledge checks and answer keys added to each lesson. Format: `@NN` starts a lesson, `V:` adds a visual direction bullet, `Q:` and `A:` add a question and its answer, and an `A:` line on its own answers an existing question in order.

Edit the sources and rebuild, rather than editing generated files in `curriculum/` by hand.
