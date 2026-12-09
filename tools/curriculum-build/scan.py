import re,sys
for f in sys.argv[1:]:
    t=open(f).read().split('\n'); inc=False
    for n,l in enumerate(t,1):
        if l.startswith('```'): inc=not inc; continue
        if inc and re.match(r'^[A-Z][a-z]+( [a-z]+){4,}.*\.$',l): print('PROSE-IN-CODE',n,l[:100])
        if not inc and l and not l.startswith(('#','|','-','*','>','`',' ')) and not re.match(r'^\d+\.',l) and len(l)<30 and not l.endswith(':'): print('SHORT',n,l)
        if l.startswith('- ') and len(l)>150: print('LONGBULLET',n,l[:100])
        if l.startswith('#### ') and len(l)>60: print('LONGHEAD',n,l[:100])
    hs=[l[5:] for l in t if l.startswith('#### ')]
    from collections import Counter
    print('RARE HEADINGS:', [h for h,c in Counter(hs).items() if c<2])
