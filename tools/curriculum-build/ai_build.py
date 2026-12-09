"""Expand the compact AI Engineering module sources in ai/ into curriculum markdown.

Executed by config.py after the other module configs, so undash() and OUT come from build.py.

Source format (ai/NN-*.src.md):
  Plain markdown passes through unchanged.
  @@LESSON_TABLE@@ and @@COMPETENCY_MAP@@ are replaced with tables built from the lessons.
  A lesson starts with:  === NN | Title | meta line | COMPETENCY_ID
  and ends at the next === line or at a line that is exactly: === end
  Inside a lesson every line starts with a prefix:
    O: learning objective           N: narration paragraph
    V: visual direction bullet      D: demonstration text   P: practical exercise text
    Q: knowledge-check question     A: its answer           E: evidence statement
  In D: and P: a text starting with "- " is a bullet. A D: or P: line whose text starts with ```
  opens a code block that is copied verbatim, up to its closing ```, into that section.

Full lecture scripts (optional) live in ai/scripts/aiNN.md, one per module:
  === NN starts the script for lesson NN. Paragraphs are separated by blank lines.
  A paragraph in italics (*On screen: ...*) is a visual cue for the editor and is not voiced.
When a lesson has a script, it replaces the short N: narration paragraphs in the output.
"""
import glob as _glob, os as _os, re as _re

_AI_DIR = _os.path.join(SP, 'ai')
_AI_SCRIPTS = {}


def _ai_load_scripts(module_key):
    path = _os.path.join(_AI_DIR, 'scripts', f'{module_key}.md')
    if not _os.path.exists(path):
        return {}
    out, cur = {}, None
    for line in open(path, encoding='utf-8').read().split('\n'):
        m = _re.match(r'^=== (\d\d)\s*$', line)
        if m:
            cur = m.group(1)
            out[cur] = []
            continue
        if cur is None:
            if line.strip():
                raise SystemExit(f'{path}: text before the first === NN line')
            continue
        out[cur].append(undash(line))
    return {k: '\n'.join(v).strip() for k, v in out.items()}


def _ai_render_items(items):
    out = []
    for kind, text in items:
        if out and not (kind == 'bullet' and out[-1][0] == 'bullet'):
            out.append(('sep', ''))
        out.append((kind, text))
    return '\n'.join('' if k == 'sep' else t for k, t in out)


def _ai_lesson(head, body_lines, src):
    parts = [p.strip() for p in head[3:].split('|')]
    if len(parts) != 4:
        raise SystemExit(f'{src}: bad lesson header {head!r}')
    num, title, meta, comp = parts
    L = {'O': [], 'N': [], 'V': [], 'D': [], 'P': [], 'QA': [], 'E': []}
    cur = None
    i = 0
    while i < len(body_lines):
        line = body_lines[i]
        if line.startswith('```'):
            if cur not in ('D', 'P'):
                raise SystemExit(f'{src} L{num}: code block outside D or P')
            block = [line]
            i += 1
            while i < len(body_lines) and not body_lines[i].startswith('```'):
                block.append(body_lines[i])
                i += 1
            if i == len(body_lines):
                raise SystemExit(f'{src} L{num}: unclosed code block')
            block.append(body_lines[i])
            L[cur].append(('code', '\n'.join(block)))
            i += 1
            continue
        if not line.strip():
            i += 1
            continue
        m = _re.match(r'^([ONVDPQAE]): (.*)$', line)
        if not m:
            raise SystemExit(f'{src} L{num}: bad line {line!r}')
        k, text = m.group(1), undash(m.group(2).strip())
        if k in ('D', 'P') and m.group(2).startswith('```'):
            cur = k
            block = [m.group(2)]
            i += 1
            while i < len(body_lines) and not body_lines[i].startswith('```'):
                block.append(body_lines[i])
                i += 1
            if i == len(body_lines):
                raise SystemExit(f'{src} L{num}: unclosed code block')
            block.append(body_lines[i])
            L[k].append(('code', '\n'.join(block)))
            i += 1
            continue
        if k in ('D', 'P'):
            cur = k
            L[k].append(('bullet' if text.startswith('- ') else 'text', text))
        elif k == 'Q':
            L['QA'].append([text, None])
        elif k == 'A':
            if not L['QA'] or L['QA'][-1][1] is not None:
                raise SystemExit(f'{src} L{num}: answer without question')
            L['QA'][-1][1] = text
        else:
            L[k].append(text)
        i += 1
    for k in ('O', 'N', 'V', 'D', 'P', 'QA', 'E'):
        if not L[k]:
            raise SystemExit(f'{src} L{num}: missing {k}')
    if any(a is None for q, a in L['QA']):
        raise SystemExit(f'{src} L{num}: question without answer')
    md = [f'### Lesson {num}: {title}', '', f'*{meta}*', '',
          '#### Learning objectives', '', 'Students should be able to:', '']
    md += [f'- {o}' for o in L['O']]
    md += ['', '#### Narration script', '']
    script = _AI_SCRIPTS.get(num)
    if script:
        words = len(_re.sub(r'^\*On screen:.*$', '', script, flags=_re.M).split())
        md += [f'*Full lecture script, about {round(words / 140)} minutes at 140 words a minute. Italic lines are on-screen cues and are not voiced.*', '', script]
    else:
        md += ['\n\n'.join(L['N'])]
    md += ['', '#### Visual direction', '']
    md += [f'- {v}' for v in L['V']]
    md += ['', '#### Demonstration', '', _ai_render_items(L['D']), '',
           '#### Practical exercise', '', _ai_render_items(L['P']), '',
           '#### Knowledge check', '']
    md += ['\n\n'.join(f'{n}. {q}' for n, (q, a) in enumerate(L['QA'], 1)), '',
           '**Answer key** (instructors and AI tutor; hidden from students until submission)', '']
    md += [f'{n}. {a}' for n, (q, a) in enumerate(L['QA'], 1)]
    md += ['', f'**Competency:** `{comp}`', '', f'**Evidence:** {" ".join(L["E"])}', '']
    return {'num': num, 'title': title, 'meta': meta, 'comp': comp, 'evidence': ' '.join(L['E'])}, '\n'.join(md)


def ai_build_file(path):
    global _AI_SCRIPTS
    src = _os.path.basename(path)
    _m = _re.match(r'10-(\d\d)-ai-', src)
    _AI_SCRIPTS = _ai_load_scripts(f'ai{_m.group(1)}') if _m else {}
    lines = open(path, encoding='utf-8').read().split('\n')
    out, lessons = [], []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith('=== ') and line.strip() != '=== end':
            j = i + 1
            while j < len(lines) and not lines[j].startswith('==='):
                j += 1
            info, md = _ai_lesson(line, lines[i + 1:j], src)
            lessons.append(info)
            out.append(md)
            i = j + 1 if j < len(lines) and lines[j].strip() == '=== end' else j
            continue
        out.append(undash(line) if not line.startswith('```') else line)
        i += 1
    txt = '\n'.join(out)
    table = ['| Lesson | Title | Format | Competency |', '|---|---|---|---|']
    table += [f'| {l["num"]} | {l["title"]} | {l["meta"]} | `{l["comp"]}` |' for l in lessons]
    comps = {}
    for l in lessons:
        comps.setdefault(l['comp'], []).append(l)
    cmap = ['| Competency | Lessons | Evidence required |', '|---|---|---|']
    for c, ls in comps.items():
        cmap.append(f'| `{c}` | {", ".join(l["num"] for l in ls)} | {" ".join(dict.fromkeys(l["evidence"] for l in ls))} |')
    txt = txt.replace('@@LESSON_TABLE@@', '\n'.join(table)).replace('@@COMPETENCY_MAP@@', '\n'.join(cmap))
    txt = _re.sub(r'\n{3,}', '\n\n', txt).strip() + '\n'
    name = src.replace('.src.md', '.md')
    _os.makedirs(OUT, exist_ok=True)
    open(_os.path.join(OUT, name), 'w', encoding='utf-8').write(txt)
    return name, len(lessons)


for _p in sorted(_glob.glob(_os.path.join(_AI_DIR, '*.src.md'))):
    _n, _c = ai_build_file(_p)
    print(f'ai: {_n} ({_c} lessons)', file=__import__('sys').stderr)
