#!/usr/bin/env python3
"""Extract the course catalogue from ../../curriculum/*.md into content/curriculum.json.

Answer keys are written to content/answers.json, which only server code reads,
so knowledge check answers are never sent to the browser before submission.
"""
import glob, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
CUR = os.path.join(HERE, '..', '..', '..', 'curriculum')
OUT = os.path.join(HERE, '..', 'content')

SECTION_KEYS = {
    'learning objectives': 'objectives',
    'narration script': 'narration', 'narrated lecture script': 'narration',
    'visual direction': 'visual', 'visual storyboard': 'visual',
    'demonstration': 'demonstration', 'code demonstration': 'demonstration',
    'typescript demonstration': 'demonstration', 'guided practical': 'practical',
    'practical exercise': 'practical', 'knowledge check': 'check',
}


def module_meta(fname, text):
    title = re.search(r'^# (.+)$', text, re.M).group(1)
    if fname.startswith('10-'):
        n = int(fname[3:5])
        return {'id': f'ai{n:02d}', 'programme': 'ai-engineering', 'code': f'AI {n:02d}',
                'title': title.split(': ', 1)[1]}
    n = int(fname[:2])
    return {'id': f'm{n:02d}', 'programme': 'software-engineering', 'code': f'Module {n:02d}',
            'title': title.split(': ', 1)[1]}


def overview_rows(text):
    m = re.search(r'## 1\. Module overview\n\n(\|.*?)\n\n', text, re.S)
    rows = {}
    if m:
        for line in m.group(1).splitlines()[2:]:
            cells = [c.strip() for c in line.strip('|').split('|')]
            if len(cells) >= 2:
                rows[cells[0]] = cells[1]
    return rows


def split_check(md):
    parts = re.split(r'\n\*\*Answer key\*\*[^\n]*\n', '\n' + md, maxsplit=1)
    questions = parts[0].strip()
    answers = []
    if len(parts) > 1:
        answers = [re.sub(r'^\d+\.\s*', '', l).strip() for l in parts[1].strip().splitlines()
                   if re.match(r'^\d+\.', l.strip())]
    qs = [re.sub(r'^\d+\.\s*', '', l).strip() for l in questions.splitlines() if re.match(r'^\d+\.', l.strip())]
    return qs, answers


def lessons(text, module_id, answers_out):
    out = []
    chunks = re.split(r'^### Lesson (\d+): (.+)$', text, flags=re.M)
    for i in range(1, len(chunks), 3):
        num, title, body = chunks[i], chunks[i + 1].strip(), chunks[i + 2]
        body = re.split(r'^## ', body, flags=re.M)[0]
        meta = re.search(r'^\*([^*\n]+)\*\s*$', body, re.M)
        lesson = {'num': num, 'title': title, 'meta': meta.group(1) if meta else '', 'sections': {}}
        comp = re.search(r'\*\*Competency:\*\*\s*`([^`]+)`', body)
        lesson['competency'] = comp.group(1) if comp else ''
        for s in re.split(r'^#### ', body, flags=re.M)[1:]:
            head, _, content = s.partition('\n')
            key = SECTION_KEYS.get(head.strip().lower())
            content = re.split(r'\n\*\*Competency:\*\*', content)[0].strip()
            if not key or not content:
                continue
            if key == 'check':
                qs, ans = split_check(content)
                lesson['questions'] = qs
                if ans:
                    answers_out[f'{module_id}/{num}'] = ans
                content = re.split(r'\n\*\*Answer key\*\*', content)[0].strip()
            lesson['sections'].setdefault(key, content)
        out.append(lesson)
    return out


def programme_a_table():
    text = open(os.path.join(CUR, '00-programme-overview.md'), encoding='utf-8').read()
    rows = {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) == 6 and re.fullmatch(r'\d\d', cells[0]):
            rows[f'm{cells[0]}'] = {'duration': cells[2], 'project': cells[5]}
    return rows


def main():
    modules, answers = [], {}
    table_a = programme_a_table()
    files = sorted(glob.glob(os.path.join(CUR, '0[1-8]-module-*.md'))) + \
        sorted(glob.glob(os.path.join(CUR, '10-0[1-9]-ai-*.md')))
    for f in files:
        text = open(f, encoding='utf-8').read()
        meta = module_meta(os.path.basename(f), text)
        rows = overview_rows(text)
        pick = lambda word: next((v for k, v in rows.items() if word in k.lower()), '')
        meta.update({'level': pick('level'), 'duration': pick('duration'), 'project': pick('project'),
                     'lessons': lessons(text, meta['id'], answers)})
        for k, v in table_a.get(meta['id'], {}).items():
            meta[k] = v
        meta['level'] = meta['level'] or ('Beginner' if meta['id'] == 'm01' else 'Intermediate')
        modules.append(meta)
    os.makedirs(OUT, exist_ok=True)
    json.dump({'modules': modules}, open(os.path.join(OUT, 'curriculum.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump(answers, open(os.path.join(OUT, 'answers.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print(f'{len(modules)} modules, {sum(len(m["lessons"]) for m in modules)} lessons, {len(answers)} answer keys')


if __name__ == '__main__':
    main()
