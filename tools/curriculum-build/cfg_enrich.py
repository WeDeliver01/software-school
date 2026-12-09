# Post-processor: adds visual direction, knowledge checks and answer keys per lesson.
import re as _re, os as _os

def _load_enrich(mod):
    p = f'{SP}/enrich/m{mod}.txt'
    data = {}
    if not _os.path.exists(p):
        return data
    cur = None
    for line in open(p, encoding='utf-8'):
        line = line.rstrip('\n')
        if not line.strip() or line.startswith('#'):
            continue
        if line.startswith('@'):
            cur = {'V': [], 'QA': []}
            data[line[1:].strip().zfill(2)] = cur
        elif line.startswith('V: '):
            cur['V'].append(undash(line[3:].strip()))
        elif line.startswith('Q: '):
            cur['QA'].append([undash(line[3:].strip()), None])
        elif line.startswith('A: '):
            a = undash(line[3:].strip())
            if cur['QA'] and cur['QA'][-1][0] is not None and cur['QA'][-1][1] is None:
                cur['QA'][-1][1] = a
            else:
                cur['QA'].append([None, a])
        else:
            raise SystemExit(f'enrich m{mod}: bad line {line!r}')
    return data

_STOP_V = _re.compile(r'^(#### (Code demonstration|Demonstration|TypeScript demonstration|Example|Practical exercise|Guided practical|Knowledge check|Essential commands|Key concepts|Project objective|Scenario|Project scenario|Functional requirements|Final project|Major project)|\*\*Competency)', _re.M)

def _enrich_lesson(num, body, e, mod):
    if e['V'] and '#### Visual' not in body:
        block = '#### Visual direction\n\n' + '\n'.join('- ' + v for v in e['V']) + '\n\n'
        m = _STOP_V.search(body)
        body = body[:m.start()] + block + body[m.start():] if m else body.rstrip('\n') + '\n\n' + block
    qa = e['QA']
    if not qa:
        return body
    new_q = [q for q, a in qa if q is not None]
    answers = [a for q, a in qa]
    if any(a is None for a in answers):
        raise SystemExit(f'enrich m{mod} L{num}: question without answer')
    if '#### Knowledge check' in body:
        i = body.index('#### Knowledge check')
        rest = body[i:]
        m = _re.search(r'\n(?=\*\*Competency|#### |### |## )', rest[5:])
        end = i + 5 + m.start() + 1 if m else len(body)
        kc = body[i:end].rstrip('\n')
        n_exist = len(_re.findall(r'^\d+\. ', kc, _re.M))
        if n_exist != len(answers) - len(new_q):
            raise SystemExit(f'enrich m{mod} L{num}: {n_exist} existing questions, {len(answers)-len(new_q)} answers')
        kc += ''.join(f'\n\n{n_exist + k + 1}. {q}' for k, q in enumerate(new_q))
    else:
        if len(new_q) != len(answers):
            raise SystemExit(f'enrich m{mod} L{num}: answers without questions')
        kc = '#### Knowledge check\n\n' + '\n\n'.join(f'{k+1}. {q}' for k, q in enumerate(new_q))
        m = _re.search(r'^\*\*Competency', body, _re.M)
        i = end = m.start() if m else len(body.rstrip('\n')) + 1
        if not m:
            body = body.rstrip('\n') + '\n\n'
            i = end = len(body)
    kc += '\n\n**Answer key** (instructors and AI tutor; hidden from students until submission)\n\n'
    kc += '\n'.join(f'{k+1}. {a}' for k, a in enumerate(answers)) + '\n\n'
    return body[:i] + kc + body[end:].lstrip('\n')

def enrich(fname, txt):
    mod = fname[:2]
    data = _load_enrich(mod)
    if not data:
        return txt
    used = set()
    parts = _re.split(r'\n(?=### Lesson \d)', txt)
    out = [parts[0]]
    for p in parts[1:]:
        num = _re.match(r'### Lesson (\d+)', p).group(1).zfill(2)
        tail = ''
        m = _re.search(r'\n(?=## )', p)
        if m:
            p, tail = p[:m.start() + 1], p[m.start() + 1:]
        if num in data:
            p = _enrich_lesson(num, p, data[num], mod)
            used.add(num)
        out.append(p.rstrip('\n') + '\n' + ('\n' + tail if tail else ''))
    missing = set(data) - used
    if missing:
        raise SystemExit(f'enrich m{mod}: lessons not found {sorted(missing)}')
    return '\n'.join(out)
