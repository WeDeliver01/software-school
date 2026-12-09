#!/usr/bin/env python3
"""Convert the flattened curriculum paste (raw.txt) into clean, ordered markdown files."""
import re, os, sys, json

SP = os.path.dirname(os.path.abspath(__file__))
RAW = open(f'{SP}/raw.txt', encoding='utf-8').read().split('\n')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(SP, '..', '..', 'curriculum')

for _k, _l in enumerate(RAW):
    _m = re.match(r'^0/(\d+)$', _l.strip())
    if _m:
        RAW[_k] = '' if _m.group(1) == '100' else _m.group(1)
    if re.match(r'^(100 TOTAL MARKS|100 marks total)$', _l.strip()):
        RAW[_k] = 'Total: 100 marks.'
    _m = re.match(r'^(\d+) marks · (\d+) minutes$', _l.strip())
    if _m:
        RAW[_k] = f'**Format:** {_m.group(1)} marks, {_m.group(2)} minutes.'

def L(n):
    return RAW[n - 1]

# ---------------------------------------------------------------- junk
JUNK = set()
JUNK_LINES = [1, 2, 222, 316, 654, 916, 1035, 1270, 1429, 1512, 2203, 2427, 2537, 2661, 2820, 2894,
              2965, 2966, 2967, 3040, 3331, 3542, 3626, 3715, 3804, 3854, 3859, 3864, 3869, 4407, 4411, 4412, 4413,
              6128, 6129, 6130, 6158, 6163, 6168, 6173, 6178, 6651, 6656, 6661, 6666, 6671, 6729,
              6766, 6770, 6771, 6772, 8837, 8838, 8892, 8897, 8902, 8912, 9490, 9495, 9500, 9510,
              9623, 9627, 9628, 9629, 11411, 11412, 12037, 12041, 12093, 13639, 13644, 13649, 13654,
              13659, 15165, 15195, 15237, 15251, 15591, 15931, 16088, 16090, 16126, 16299, 16446]
JUNK.update(JUNK_LINES)
for a, b in [(12132, 12158)]:
    JUNK.update(range(a, b + 1))
DOMAIN = re.compile(r'^[a-z0-9.-]+\.(com|org|uk|fr|net|io|edu|co\.za)(\+\d)?$')
SIM = re.compile(r'^(Assessment marking simulator|0/100|Below pass threshold|Check answers?|Check answer.*)$')

for i, l in enumerate(RAW, 1):
    s = l.strip()
    if DOMAIN.match(s) or s in ('Go', 'Continue', 'Okay go', 'Worked for 14s'):
        JUNK.add(i)
    if s in ('Assessment marking simulator', '0/100', 'Below pass threshold', 'Check answers', 'Check answer'):
        JUNK.add(i)

# ---------------------------------------------------------------- dash rules
def undash(s):
    s = re.sub(r'(\d)\s*[–—]\s*(\d)', r'\1-\2', s)
    s = re.sub(r'^((?:Module|Lesson|Pathway|Programme)\b[^—–]*?)\s+[—–]\s+', r'\1: ', s)
    s = re.sub(r'^(\d+\.\s+Lesson \d+:[^—–]*?)\s+[—–]\s+', r'\1: ', s)
    s = re.sub(r'(Lesson \d+: [^—–]*?)\s+[—–]\s+', r'\1: ', s)
    s = re.sub(r'(Module \d+)\s+[—–]\s+', r'\1: ', s)
    s = re.sub(r'(Module [A-H])\s+[—–]\s+', r'\1: ', s)
    s = re.sub(r'\s+[—–]\s+', ': ', s)
    s = s.replace('—', '-').replace('–', '-')
    return s

# ---------------------------------------------------------------- tables
# start line -> dict(end=?, cols=n, header=[...] or None (first row is header), skip=[lines])
TABLES = {}
def T(start, cols, end=None, header=None, rows=None):
    TABLES[start] = dict(cols=cols, end=end, header=header, rows=rows)

# lines like 'Total: 100 marks' that precede a table become a paragraph; handled naturally.

# ---------------------------------------------------------------- replacements (start,end)->markdown
REPLACE = {}
def R(a, b, md):
    REPLACE[a] = (b, md)

LABELS = {
    'Learning objectives', 'Narration script', 'Code demonstration', 'Visual storyboard', 'Visual direction',
    'Practical exercise', 'Practical exercises', 'Knowledge check', 'Demonstration', 'Functional requirements',
    'Learning outcomes', 'Prerequisites', 'Code explanation', 'Expected output', 'Example', 'Scenario',
    'Requirements', 'Required deliverables', 'Technical requirements', 'Pass requirements',
    'Debugging exercise', 'Common mistakes', 'Key concepts', 'Guided coding', 'Independent exercise',
    'Assessment', 'Major practical assessment', 'Project scenario', 'Required functionality',
    'Suggested project architecture', 'Required technology stack', 'Required AI tutor capabilities',
    'Automated assessment', 'Expected behaviour', 'Project objective', 'Additional challenge',
    'Automated assessment cases', 'Operator reference', 'Example programme', 'Assessment rubric',
    'Passing requirements', 'Automated test suite', 'Example hidden test', 'Tutor behaviour',
    'Example AI tutor interaction', 'Tutor context architecture', 'Competency levels', 'Remediation example',
    'Standard lesson directory', 'Example lesson metadata', 'Guided practical', 'Module examination',
    'Narrated lecture script', 'Narration', 'Visual storyboard', 'Guided demonstration', 'Practical task', 'Assessment criteria',
    'Required production assets', 'Required tutor capabilities', 'Example tutor interactions', 'Production pipeline', 'AI grading rubric',
    'Required classes', 'Essential commands', 'Automated assessment scenarios', 'Recommended project structure', 'Formal examination', 'Module 04 examination',
}
TABLE_STOP = {'Learning objectives', 'Narration script', 'Practical exercise', 'Knowledge check', 'Code demonstration'}
LIST_INTRO = {'Automated assessment scenarios', 'Learning objectives', 'Learning outcomes', 'Prerequisites', 'Requirements',
              'Required deliverables', 'Technical requirements', 'Pass requirements', 'Functional requirements',
              'Required functionality'}

CODE_RE = re.compile(r'''^(
 def\s|class\s+\w+[\(:]|(AND|OR|TO|ON|WITH|AS|IN|NOT|IS|USING|REFERENCES|PRIMARY\sKEY|FOREIGN\sKEY|UNIQUE|CHECK|DEFAULT|CONSTRAINT|CASCADE)\s+\S|(GET|POST|PUT|PATCH|DELETE)\s+/|GRANT\s|REVOKE\s|ON\s+ALL\s|[a-z][\w-]*:(\s+\S.*)?$|/[\w/{}.-]*:$|(if|for|while|switch|catch)\s*\(|\}\s*else|else\s*\{|.*[{(\[]$|[\w.]+\.\w+\(|import\s|from\s+\S+\s+import|return\b|print\(|if\s.*:$|elif\s|else:|for\s.*:$|while\s.*:$|
 try:|except\b|finally:|with\s.*:$|raise\s|pass$|break$|continue$|
 const\s|let\s|var\s|function\s|export\s|async\s|await\s|interface\s|type\s+\w+(<.*>)?\s*=|enum\s|
 <[a-zA-Z!/][^>]*>?|[.#]?[a-zA-Z][\w-]*(\s*[,>:]\s*[.#]?[\w-]+)*\s*\{$|@media|@import|:root|
 [a-z-]+:\s[^.]*;$|
 SELECT\b|FROM\s+\w+|WHERE\b|INSERT\s|UPDATE\s+\w+|DELETE\s+FROM|CREATE\s|ALTER\s|DROP\s|BEGIN;?$|COMMIT;?$|ROLLBACK;?$|
 (INNER|LEFT|RIGHT)?\s*JOIN\s|GROUP\sBY|ORDER\sBY|LIMIT\s|VALUES|SET\s+\w+\s*=|ON\s+\w+\.|HAVING\s|RETURNING|
 npm\s|npx\s|pnpm\s|yarn\s|git\s|docker(-compose)?\s|cd\s|ls(\s|$)|mkdir\s|touch\s|rm\s|cp\s|mv\s|sudo\s|apt(-get)?\s|curl\s|
 wget\s|ssh(-keygen)?\s|scp\s|chmod\s|chown\s|systemctl\s|journalctl|nginx\s|cat\s|echo\s|grep\s|ps\s|top$|htop$|df\s|du\s|
 free\s|kill\s|tail\s|head\s|less\s|pwd$|whoami$|ufw\s|certbot\s|pg_dump|pg_restore|psql\s|dig\s|nslookup\s|ping\s|
 traceroute\s|python3?\s|pip\s|node\s|tsc\b|export\s|source\s|crontab|useradd|adduser|usermod|passwd|ip\s|ss\s|netstat|
 uname|lsof|find\s|tar\s|gzip|openssl|vitest|playwright|drizzle-kit|
 name:\s|on:|jobs:|steps:|runs-on:|uses:|run:|with:|env:|services:|volumes:|networks:|version:\s|image:|ports:|build:|
 environment:|depends_on:|restart:|healthcheck:|
 FROM\s+\S+|RUN\s|COPY\s|WORKDIR\s|EXPOSE\s|CMD\s|ENTRYPOINT|ENV\s|ARG\s|USER\s|
 server\s*\{|location\s|proxy_pass|proxy_set_header|listen\s|server_name|ssl_certificate|root\s+/|
 \{$|\}|\]|\)|\);|\},?|\];?|\);?|>$|/>$|
 START$|END(\sIF|\sWHILE|\sFOR)?$|INPUT\s|OUTPUT\s|DISPLAY\s|IF\s|ELSE|WHILE\s|FOR\s|REPEAT|SET\s|CALCULATE\s|STOP$|
 \#|//|/\*|\*/|\*\s|<!--|
 [A-Za-z_][\w.]*(\[[^\]]*\])*\s*(=|\+=|-=|\*=|/=)\s*[^=]|
 [A-Za-z_][\w.]*\(.*\)[;,]?$|[A-Za-z_][\w.]*\[|
 ["'][^"']*["'],?$|"[\w-]+":|`|├|└|│|\$\s|[A-Z_]{3,}=|[\w.-]+/$|[\w-]+\.(py|js|ts|tsx|json|md|css|html|sql|yml|yaml|txt|env|sh|conf)$|
 \d+\s*[-+*/%]\s*\d+|True$|False$|None$|\d+$|-?\d+\.\d+$|@\w+|=>|\.\.\.$
)''', re.X)

PROSE_RE = re.compile(r"^[A-Z][a-z'’]+(\s+\S+){3,}[.?!]$")

def code_like(s):
    t = s.strip()
    if not t:
        return False
    if s.startswith('  ') or s.startswith('\t'):
        return True
    if PROSE_RE.match(t) and not re.search(r'[(){};=<>"]', t):
        return False
    return bool(CODE_RE.match(t))

def lang_of(block, default):
    t = '\n'.join(block)
    if re.search(r'├|└|│', t): return 'text'
    if all(re.match(r'^\s*[\w.\[\]@()-]+/?$', x) for x in block if x.strip()) and any(x.strip().endswith('/') for x in block): return 'text'
    if re.search(r'^(START|INPUT|DISPLAY|IF .* THEN|END IF)', t, re.M): return 'text'
    if re.search(r'^\s*(server\s*\{|location\s|proxy_pass)', t, re.M): return 'nginx'
    if re.search(r'^(FROM \S+:\S+|FROM node|RUN |WORKDIR |COPY )', t, re.M): return 'dockerfile'
    if re.search(r'^(on:|jobs:|services:|name: .*\n(on|jobs):)', t, re.M) or re.search(r'^\s+(runs-on|uses|image|ports):', t, re.M): return 'yaml'
    if re.search(r'^(SELECT|CREATE |INSERT |UPDATE |DELETE |ALTER |BEGIN|WITH )', t, re.M | re.I) and not re.search(r'\b(const|import|def)\b', t): return 'sql'
    if re.search(r'^(<!DOCTYPE|<html|<(div|header|nav|main|section|form|p|h[1-6]|ul|li|a|img|label|input|button|footer|article|table)\b)', t, re.M) and not re.search(r'\b(return|const|function|export)\b', t): return 'html'
    if re.search(r'^(\$ |npm |npx |pnpm |git |docker |cd |ls|mkdir |sudo |apt |curl |ssh |chmod |systemctl |cat |echo |grep |pg_dump|psql |dig |nslookup |ping |ufw |certbot|python3? |pip |node |tail |journalctl|df |free |ps |kill |traceroute|ip |ss |whoami|pwd)', t, re.M) and not re.search(r'^\s*(const|def|import|function) ', t, re.M): return 'bash'
    if re.search(r'^[\w\s.#:,>\[\]=-]+\{\s*$', t, re.M) and re.search(r'^\s+[a-z-]+:\s[^;]+;', t, re.M) and not re.search(r'\b(const|let|function|return)\b', t): return 'css'
    if t.lstrip().startswith('{') and re.search(r'^\s+"[\w-]+":', t, re.M) and not re.search(r'\b(const|let|return)\b', t): return 'json'
    if re.search(r'\b(def |print\(|elif |import \w+$|f"|True|False|None|self\.)', t) and not re.search(r'\b(const|let|=>|function)\b', t): return 'python'
    if re.search(r'(className=|return \(|<\w+[^>]*/>|useState|export default function)', t): return 'tsx'
    if re.search(r'(: string|: number|interface |type \w+ =|<\w+>\(|: Promise<|as const|: boolean)', t): return 'ts'
    if re.search(r'\b(const|let|function|=>|console\.log|document\.|await |addEventListener)\b', t): return default if default in ('ts', 'tsx') else 'javascript'
    return default

# ---------------------------------------------------------------- converter
def convert(start, end, ctx):
    """Convert raw lines [start,end] into markdown lines."""
    out = []
    i = start
    mode = None          # None | 'list' | 'kc'
    default_lang = ctx.get('lang', 'text')
    lesson_meta_next = False

    def emit(s=''):
        out.append(s)

    def para(s):
        if out and out[-1] != '':
            emit('')
        emit(s)

    while i <= end:
        if i in JUNK:
            i += 1; continue
        if i in REPLACE:
            b, md = REPLACE[i]
            para(md.strip('\n'))
            emit('')
            i = b + 1; mode = None; continue
        raw = L(i)
        s = raw.strip()
        if not s:
            i += 1; continue

        # ---- explicit tables
        if i in TABLES:
            spec = TABLES[i]
            cols = spec['cols']
            cells = []
            j = i
            if spec['end']:
                while j <= spec['end']:
                    if j not in JUNK and L(j).strip():
                        cells.append(L(j).strip())
                    j += 1
            else:
                # auto: consume rows while cells are short
                hdr_n = 0 if spec['header'] else cols
                nrows = spec['rows']
                k = j
                buf = []
                while k <= end:
                    if k in JUNK or not L(k).strip():
                        k += 1; continue
                    buf.append((k, L(k).strip()))
                    k += 1
                    if len(buf) > 4000:
                        break
                taken = []
                idx = 0
                if hdr_n:
                    taken.extend(buf[:hdr_n]); idx = hdr_n
                rcount = 0
                while idx + cols <= len(buf):
                    row = buf[idx:idx + cols]
                    if nrows is not None and rcount >= nrows:
                        break
                    if nrows is None:
                        if any(L(c[0] + 1).strip() and (c[0] + 1) not in JUNK for c in row):
                            break
                        first = row[0][1]
                        if len(first) > 70 or re.match(r'^\d{1,2}\. [A-Z]', first) or first in TABLE_STOP \
                                or any(len(c[1]) > 160 for c in row) or first.endswith(':'):
                            break
                    if cols == 3 and row[0][1] == 'Total':
                        taken.extend([row[0], (row[0][0], ''), row[1]]); idx += 2; rcount += 1
                        break
                    taken.extend(row); idx += cols; rcount += 1
                    if row[0][1] == 'Total':
                        break
                cells = [c[1] for c in taken]
                j = taken[-1][0] + 1 if taken else i + 1
                sys.stderr.write(f"auto table {i}-{j-1} cols={cols} rows={len(taken)//cols} last={taken[-1][1][:40] if taken else ''!r}\n")
            header = spec['header']
            if header is None:
                header, cells = cells[:cols], cells[cols:]
            para('| ' + ' | '.join(undash(h) for h in header) + ' |')
            emit('|' + '|'.join(['---'] * cols) + '|')
            for r in range(0, len(cells), cols):
                row = cells[r:r + cols]
                row += [''] * (cols - len(row))
                emit('| ' + ' | '.join(undash(c).replace('|', '\\|') for c in row) + ' |')
            emit('')
            i = j; mode = None; continue

        # ---- tab tables
        if '\t' in raw and not raw.startswith((' ', '\t')):
            rows = []
            j = i
            while j <= end and '\t' in L(j) and not L(j).startswith(' '):
                rows.append([c.strip() for c in L(j).split('\t')]); j += 1
            n = max(len(r) for r in rows)
            para('| ' + ' | '.join(undash(c) for c in rows[0] + [''] * (n - len(rows[0]))) + ' |')
            emit('|' + '|'.join(['---'] * n) + '|')
            for r in rows[1:]:
                r = r + [''] * (n - len(r))
                emit('| ' + ' | '.join(undash(c).replace('|', '\\|') for c in r) + ' |')
            emit('')
            i = j; mode = None; continue

        # ---- headings
        m = re.match(r'^(\d{1,2})\.\s+([A-Z].{2,100})$', s)
        if m and not re.search(r'[.?:;,]$', s) and int(m.group(1)) == ctx['next_sec']:
            para(f"## {undash(s)}"); emit('')
            ctx['next_sec'] += 1
            ctx['label'] = None
            mode = None; i += 1; continue
        m = re.match(r'^Lesson (\d{1,2})\s*(?:[:—–-])\s*(.+)$', s)
        if m and not s.endswith('.') and len(s) < 110:
            para(f"### Lesson {int(m.group(1)):02d}: {undash(m.group(2))}"); emit('')
            ctx['label'] = None
            lesson_meta_next = True
            mode = None; i += 1; continue
        if lesson_meta_next:
            lesson_meta_next = False
            nx = L(i + 1).strip() if i + 1 <= end else ''
            if len(s) < 40 and nx.startswith('Estimated duration'):
                para('*' + undash(s) + ' · ' + undash(nx.replace('Estimated duration: ', '')) + '*'); emit('')
                i += 2; continue
            if re.match(r'^(Duration|Estimated duration):\s*\S', s) and len(s) < 60:
                para('*' + undash(s.split(':', 1)[1].strip()) + '*'); emit('')
                i += 1; continue
            mm = re.match(r'^(.*?)\s+(\d+\s*[–-]\s*\d+ minutes)$', s)
            if mm and len(s) < 90:
                para('*' + undash(mm.group(1)) + ' · ' + undash(mm.group(2)) + '*'); emit('')
                i += 1; continue
            if (re.search(r'\d+\s*[–-]\s*\d+ minutes$', s) or s.startswith('Estimated duration') or s in ('Foundation', 'Practical', 'Major practical assessment')) and len(s) < 90:
                # gather consecutive meta lines
                metas = [undash(s)]
                j = i + 1
                while j <= end and L(j).strip() and len(L(j).strip()) < 60 and (re.search(r'minutes|hours|Estimated', L(j)) ):
                    metas.append(undash(L(j).strip())); j += 1
                para('*' + ' · '.join(metas) + '*'); emit('')
                i = j; continue

        m = re.match(r'^(Competency(?: ID)?|Competencies|Competency IDs?):\s*(.+)$', s)
        if m:
            ids = [x.strip() for x in re.split(r',\s*', m.group(2))]
            para('**Competency:** ' + ', '.join(f'`{x}`' if re.match(r'^[A-Z0-9_]+$', x) else x for x in ids)); emit('')
            mode = None; i += 1; continue

        if s.startswith('Evidence:'):
            para('**Evidence:** ' + undash(s[9:].strip())); i += 1; continue
        if s.startswith('Check answerCorrect.') or s.startswith('Check answer'):
            para('*Answer: ' + s.replace('Check answerCorrect.', '').replace('Check answer', '').strip() + '*')
            i += 1; continue

        mm = re.match(r'^(Practical exercises?|Practical task|Code demonstration|Demonstration|Example|Visual direction|Assessment|Project objective|Project duration|Major project|Final project|Knowledge check):\s+(.+[.:?])$', s)
        if mm and mm.group(1) not in ('Project duration',):
            para(f"#### {mm.group(1)}"); emit('')
            rest = mm.group(2)
            para(undash(rest))
            ctx['label'] = mm.group(1)
            mode = 'list' if rest.endswith(':') else None
            if mm.group(1) == 'Knowledge check':
                out[-1] = '1. ' + out[-1]; mode = 'kc'; ctx['kcn'] = 1
            ctx['explicit'] = False; ctx['labelled'] = False
            i += 1; continue
        label = s.rstrip(':')
        if label in LABELS or re.match(r'^(Code demonstration|Demonstration|Practical exercise|Example|Visual direction|Knowledge check)\b[^.]{0,60}$', s):
            # drop labels that have no content before the next label/heading
            j = i + 1
            while j <= end and (j in JUNK or not L(j).strip()):
                j += 1
            nxt = L(j).strip() if j <= end else ''
            if nxt.rstrip(':') in LABELS or re.match(r'^Lesson \d', nxt) or (re.match(r'^\d{1,2}\.\s+[A-Z]', nxt) and int(nxt.split('.')[0]) == ctx['next_sec']):
                i += 1; continue
            para(f"#### {undash(label)}"); emit('')
            ctx['label'] = label
            if label in LIST_INTRO:
                mode = 'list'; ctx['explicit'] = False; ctx['labelled'] = True
            elif label.startswith('Knowledge check'):
                mode = 'kc'
            elif label.startswith(('Code demonstration', 'Demonstration', 'Example')):
                mode = 'codewant'
            else:
                mode = None
            i += 1; continue

        # ---- code blocks
        if code_like(raw) and not (mode == 'kc' and not raw.startswith(' ')):
            block = []
            j = i
            while j <= end:
                if j in JUNK:
                    j += 1; continue
                lj = L(j)
                if not lj.strip():
                    # continue only if the next non-empty line is code-like
                    k = j + 1
                    while k <= end and (k in JUNK or not L(k).strip()):
                        k += 1
                    if k <= end and code_like(L(k)) and L(k).strip().rstrip(':') not in LABELS and not (k in TABLES):
                        block.append(''); j += 1; continue
                    break
                if not code_like(lj) or lj.strip().rstrip(':') in LABELS or j in TABLES:
                    # allow plain lines inside indented blocks (e.g. text output) when next is indented code
                    break
                block.append(lj.rstrip()); j += 1
            while block and block[-1] == '':
                block.pop()
            # a single short code-like line that is actually prose? keep heuristic simple
            if len(block) == 1 and not raw.startswith(' ') and re.match(r'^[A-Z][a-z]+ [a-z]', block[0]) and not re.search(r'[(){}=;<>]', block[0]):
                pass
            else:
                lang = lang_of(block, default_lang)
                para(f'```{lang}')
                out.extend(block)
                emit('```'); emit('')
                mode = None
                i = j; continue

        # ---- knowledge check items
        if mode == 'kc':
            if s.endswith('?') or re.match(r'^\d+\.\s', s):
                q = re.sub(r'^(\d+\.|-)\s*', '', s)
                ctx['kcn'] = ctx.get('kcn', 0) + 1
                para(f"{ctx['kcn']}. {undash(q)}")
            else:
                emit(f"   - {undash(s)}")
            i += 1; continue
        else:
            ctx['kcn'] = 0

        # ---- sentence-item runs and title/description runs
        NARR = ('Narration script', 'Narrated lecture script', 'Narration')
        def item(x):
            x = x.strip()
            return 0 < len(x) < 110 and x.endswith('.') and not re.search(r'[.?!]\s+\S', x[:-1]) and not code_like(x) and not x.startswith('"')
        def nonblank_seq(k, n):
            res = []
            while k <= end and len(res) < n:
                if k in JUNK or k in REPLACE or k in TABLES:
                    if k in JUNK: k += 1; continue
                    break
                if L(k).strip():
                    res.append(k)
                k += 1
            return res
        if ctx.get('label') not in NARR and mode != 'kc':
            # definition run: Title / Description. pairs
            seq = nonblank_seq(i, 60)
            pairs = []
            q = 0
            while q + 1 < len(seq):
                a, b = L(seq[q]).strip(), L(seq[q + 1]).strip()
                if (len(a) < 60 and not re.search(r'[.?!:;,]$', a) and not code_like(a) and re.match(r'^[A-Z0-9]', a)
                        and b.endswith('.') and len(b) < 260 and not code_like(b)):
                    if re.match(r'^(\d{1,2})\.\s', a) and int(a.split('.')[0]) == ctx['next_sec']:
                        break
                    if a.rstrip(':') in LABELS or re.match(r'^Lesson \d', a):
                        break
                    pairs.append((a, b)); q += 2
                else:
                    break
            if len(pairs) >= 3:
                if out and out[-1] != '':
                    emit('')
                for a, b in pairs:
                    emit(f'- **{undash(a)}:** {undash(b)}')
                emit('')
                i = seq[q - 1] + 1; mode = None; continue
        # ---- lists
        if s.startswith('- ') or s.startswith('• '):
            ctx['explicit'] = True
            if out and out[-1] != '' and not out[-1].startswith(('- ', '  ')):
                emit('')
            emit('- ' + undash(s[2:].strip()))
            i += 1; continue
        if mode == 'list' and ctx.get('explicit'):
            mode = None
        if mode == 'list' and not ctx.get('labelled') and (re.match(r'^(This|These|It|That)\s', s) or len(s) > 110 or re.search(r'[.?!]\s+[A-Z]', s) or re.match(r'^[A-Z][\w ]{2,40}:\s', s)):
            mode = None
        if mode == 'list':
            if len(s) < 220 and not s.endswith(':'):
                if re.match(r'^\d+\.\s', s):
                    if out and out[-1] != '' and not re.match(r'^(\d+\.|\s)', out[-1]):
                        emit('')
                    emit(undash(s))
                else:
                    if out and out[-1] != '' and not out[-1].startswith('- '):
                        emit('')
                    emit('- ' + undash(s))
                i += 1; continue
            mode = None
        if re.match(r'^\d+\.\s+\S', s) and not (re.match(r'^(\d{1,2})\.\s+[A-Z]', s) and False):
            if out and out[-1] != '' and not re.match(r'^(\d+\.|\s)', out[-1]):
                emit('')
            emit(undash(s))
            i += 1; continue

        if ctx.get('label') not in NARR and mode != 'kc':
            if item(s) and mode != 'list':
                seq = nonblank_seq(i, 80)
                run = []
                for k in seq:
                    if item(L(k)):
                        run.append(k)
                    else:
                        break
                prev = next((x for x in reversed(out) if x != ''), '')
                if len(run) >= 3 and (prev.endswith(':') or prev.startswith('#')) and sum(len(L(k).strip()) for k in run) / len(run) < 75:
                    for k in run:
                        emit('- ' + undash(L(k).strip()))
                    emit('')
                    i = run[-1] + 1; continue

        # ---- tag runs (consecutive short lines, no blank between)
        def tagish(x):
            x = x.strip()
            return 0 < len(x) <= 24 and not re.search(r'[.?!:;,=(){}]$', x) and not x.startswith(('- ', '#'))
        if tagish(s) and i + 2 <= end and tagish(L(i + 1)) and tagish(L(i + 2)) and not code_like(raw):
            run = []
            j = i
            while j <= end and tagish(L(j)):
                run.append(undash(L(j).strip())); j += 1
            para(' · '.join(run)); emit('')
            i = j; continue

        # ---- paragraph / sub-heading
        nxt_j = i + 1
        while nxt_j <= end and (nxt_j in JUNK or not L(nxt_j).strip()):
            nxt_j += 1
        if len(s) < 50 and re.match(r'^[A-Z]', s) and not re.search(r'[.?!;,:]$', s) and nxt_j <= end and code_like(L(nxt_j)) and not code_like(raw):
            para(f"#### {undash(s.rstrip(':'))}"); emit(''); mode = None; i += 1; continue
        if (len(s) < 70 and re.match(r'^[A-Z0-9]', s) and ':' not in s and not re.search(r'[.?!:;,]$', s)
                and nxt_j <= end and L(i + 1).strip() != '' and len(L(nxt_j).strip()) > 0):
            # heading-like line directly followed by text
            para(f"#### {undash(s)}"); emit('')
            mode = None
            i += 1; continue
        para(undash(s))
        if s.endswith(':'):
            mode = 'list'; ctx['explicit'] = False; ctx['labelled'] = False
        i += 1
    # tidy blank lines
    res = []
    for l in out:
        if l == '' and res and res[-1] == '':
            continue
        res.append(l)
    return res

# ---------------------------------------------------------------- documents
def doc(fname, title, parts, lang='python', next_sec=1):
    ctx = {'lang': lang, 'next_sec': next_sec}
    lines = [f'# {title}', '']
    for p in parts:
        if isinstance(p, str):
            lines.extend(p.strip('\n').split('\n')); lines.append('')
        else:
            a, b = p[0], p[1]
            if len(p) > 2:
                ctx.update(p[2])
            lines.extend(convert(a, b, ctx)); lines.append('')
    txt = '\n'.join(lines)
    if 'enrich' in globals():
        txt = enrich(fname, txt)
    txt = re.sub(r'\n{3,}', '\n\n', txt).strip() + '\n'
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, fname), 'w', encoding='utf-8').write(txt)
    return txt

if __name__ == '__main__':
    exec(open(f'{SP}/config.py', encoding='utf-8').read())
