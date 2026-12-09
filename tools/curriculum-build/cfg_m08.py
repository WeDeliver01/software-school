# ---------------- Module 08
R(14583, 14583, '*Major practical assessment*')
R(14589, 14604, '''#### Required application architecture

**Production deployment architecture**

| Layer | Detail |
|---|---|
| Users and browsers | HTTPS requests |
| DNS and Nginx reverse proxy | Domain routing and TLS termination |
| Frontend | Next.js |
| Backend | Node.js / TypeScript |
| PostgreSQL | Private network and persistent storage |
| CI/CD | GitHub Actions, testing and deployment |
| Operations | Logs, monitoring and backups |''')
for _n in [14631, 14636, 14642, 14647, 14653, 14659, 14664, 14669]:
    R(_n, _n, '##### ' + L(_n).strip())
R(14730, 14734, '#### Module 08 examination\n\n**Format:** 60 marks, 90 minutes.')
R(13821, 13827, '''**Three application environments**

| Environment | Purpose |
|---|---|
| Development | Local development and experimentation |
| Staging | Pre-release testing |
| Production | Live users and real operations |''')
M08_HEAD = """*Software Engineering Academy · Programme A: Software Engineering*
*Intermediate · 4-5 weeks · 20 lessons · 8-10 hours/week*

**Prerequisites:** Modules 01-07

**Primary stack:** """ + L(13735).split(':', 1)[1].strip()
doc('08-module-08-deployment-and-production-engineering.md', 'Module 08: Deployment and Production Engineering',
    [M08_HEAD, (13736, 14824)], lang='bash')
