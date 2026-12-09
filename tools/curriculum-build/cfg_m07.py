# ---------------- Module 07
T(12208, 3, end=12332)
for _t, _c in [(13125, 2), (13371, 2), (13454, 2), (13497, 2)]:
    T(_t, _c)
T(13300, 2)
for _n in [13172, 13182, 13192, 13204, 13216, 13226, 13238, 13246, 13256]:
    R(_n, _n, '##### ' + L(_n).strip())
R(13100, 13100, '*Major practical assessment*')
R(12364, 12399, '''**Software development lifecycle**

| # | Stage | Purpose |
|---|---|---|
| 01 | Planning | Define the problem |
| 02 | Requirements | Specify what is needed |
| 03 | Design | Plan the solution |
| 04 | Implementation | Write the software |
| 05 | Testing | Verify behaviour |
| 06 | Deployment | Release the product |
| 07 | Maintenance | Monitor and improve |''')
R(13449, 13453, '**Format:** 60 marks, 90 minutes.')
M07_HEAD = """*Software Engineering Academy · Programme A: Software Engineering*
*Intermediate · 4 weeks · 20 lessons · 8-10 hours/week*

**Prerequisites:** Modules 01-06

**Primary stack:** """ + L(12165).split(':', 1)[1].strip()
doc('07-module-07-professional-software-engineering.md', 'Module 07: Professional Software Engineering',
    [M07_HEAD, (12167, 13728)], lang='ts')
