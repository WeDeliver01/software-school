# ---------------- Final capstone
for _n in [14860, 14871, 14882, 14891, 14901, 14916, 14924, 14934]:
    R(_n, _n, '#### ' + undash(L(_n).strip()).replace('Module ', 'Feature area ', 1))
CAP_HEAD = """*Programme A final assessment · 6-8 weeks suggested · Advanced beginner / intermediate · Individual project*"""
doc('09-final-capstone-business-management-platform.md', 'Final Capstone: Business Management Platform',
    [CAP_HEAD, (14830, 15082)], lang='ts')
