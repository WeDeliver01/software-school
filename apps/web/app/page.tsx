import Link from "next/link";
import { SiteFooter, SiteHeader } from "@/components/SiteHeader";
import { modulesFor, programmes, totals } from "@/lib/content";

const steps = [
  { title: "Watch", text: "Short, screen-based video lessons: real code, diagrams and running applications, with captions and a searchable transcript." },
  { title: "Practise", text: "Exercises and knowledge checks sit under every video, with an in-browser editor so you never leave the lesson." },
  { title: "Ask the tutor", text: "An AI tutor that knows the lesson you are on. It explains, gives hints and reviews your code. It does not do assessed work for you." },
  { title: "Prove it", text: "Every module ends with a project marked against a rubric, automated tests and a short explanation of your own code." },
];

const faqs = [
  { q: "Do I need experience to start?", a: "No. Software Engineering starts from how computers work and your first Python program. AI Engineering expects Programme A or equivalent programming foundations." },
  { q: "How much time does it take?", a: "Plan for 6-10 hours a week. Software Engineering takes about 42-52 weeks and AI Engineering about 52-63 weeks. Both are self-paced, with no fixed deadlines." },
  { q: "What does the AI tutor do?", a: "It answers questions about the lesson you are on, explains errors, gives hints and reviews your code. During assessments it does not provide answers or complete work for you." },
  { q: "What do I get at the end?", a: "An academy certificate with a verification page, and a portfolio of deployed projects. The certificate is not an accredited qualification." },
];

export default function Home() {
  const se = modulesFor("software-engineering");
  const ai = modulesFor("ai-engineering");
  return (
    <>
      <SiteHeader />
      <main>
        <section className="hero">
          <div className="container hero-grid">
            <div>
              <span className="eyebrow">Software and AI engineering, online</span>
              <h1>Become an engineer who can build, ship and explain real systems.</h1>
              <p className="lead">
                Two self-paced programmes with video lessons, in-browser practice, an AI tutor and projects assessed against professional engineering standards.
              </p>
              <div className="hero-actions">
                <Link href="#programmes" className="btn btn-primary">See the programmes</Link>
                <Link href="/learn/m01/01" className="btn btn-ghost">Watch a free lesson</Link>
              </div>
              <p className="hero-note">The first lesson of every module is free to watch without an account.</p>
            </div>
            <div className="preview" aria-hidden="true">
              <div className="preview-top"><span /><span /><span /></div>
              <div className="preview-body">
                <div className="preview-stage">
                  <span className="tag">AI 06 · Lesson 05 · Tool use fundamentals</span>
                  <code>{`response = client.messages.create(\n    model=MODEL, tools=TOOLS,\n    messages=messages,\n)\nif response.stop_reason == "tool_use":\n    run_tools(response.content)`}</code>
                </div>
                <div className="preview-outline">
                  <strong>Lessons</strong>
                  <ul>
                    <li><span className="tick done" />Service layer</li>
                    <li><span className="tick done" />FastAPI backend</li>
                    <li><span className="tick done" />Streaming</li>
                    <li><span className="tick" />Tool use</li>
                    <li><span className="tick" />Designing tools</li>
                  </ul>
                </div>
              </div>
              <div className="preview-foot">
                <span className="muted">Knowledge check · 3 questions</span>
                <span className="chip chip-accent">Ask the tutor</span>
              </div>
            </div>
          </div>
        </section>

        <section className="stats" aria-label="Programme facts">
          <div className="container">
            <div className="stat"><strong>2</strong><span>programmes</span></div>
            <div className="stat"><strong>{totals.modules}</strong><span>modules</span></div>
            <div className="stat"><strong>{totals.lessons}</strong><span>lessons</span></div>
            <div className="stat"><strong>19</strong><span>assessed projects, including 2 capstones</span></div>
          </div>
        </section>

        <section className="section" id="programmes">
          <div className="container">
            <div className="section-head">
              <span className="eyebrow">Programmes</span>
              <h2>Start with software engineering. Specialise in AI.</h2>
              <p>Programme A takes you from zero to a deployed full-stack platform. Programme B builds AI systems on top of that foundation.</p>
            </div>
            <div className="cards-2">
              {([["software-engineering", se], ["ai-engineering", ai]] as const).map(([slug, mods]) => {
                const p = programmes[slug];
                return (
                  <article key={slug} className="card programme-card">
                    <div>
                      <span className="eyebrow">{p.label}</span>
                      <h3 style={{ marginTop: 6 }}>{p.name}</h3>
                    </div>
                    <p className="muted">{p.summary}</p>
                    <div className="facts">
                      <span className="chip">{p.duration}</span>
                      <span className="chip">{mods.length} modules + capstone</span>
                      <span className="chip">{mods.reduce((n, m) => n + m.lessons.length, 0)} lessons</span>
                    </div>
                    <ul className="module-list">
                      {mods.slice(0, 5).map((m) => (
                        <li key={m.id}><span>{m.code}</span><span>{m.title}</span></li>
                      ))}
                      <li><span>+{mods.length - 5}</span><span className="muted">more modules and the capstone</span></li>
                    </ul>
                    <Link href={`/programmes/${slug}`} className="btn btn-dark" style={{ alignSelf: "flex-start" }}>View the {p.name} curriculum</Link>
                  </article>
                );
              })}
            </div>
          </div>
        </section>

        <section className="section" id="how" style={{ paddingTop: 0 }}>
          <div className="container">
            <div className="section-head">
              <span className="eyebrow">How every lesson works</span>
              <h2>Learn it, practise it, prove it.</h2>
            </div>
            <div className="cards-4">
              {steps.map((s, i) => (
                <div key={s.title} className="step">
                  <div className="step-num">{i + 1}</div>
                  <h3>{s.title}</h3>
                  <p>{s.text}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

        <section className="section" style={{ paddingTop: 0 }}>
          <div className="container">
            <div className="section-head">
              <span className="eyebrow">Your portfolio</span>
              <h2>Projects you will build</h2>
              <p>Every module ends with a project you can show an employer and explain line by line.</p>
            </div>
            <div className="projects">
              {[...se, ...ai].filter((m) => m.project).slice(0, 12).map((m) => (
                <div key={m.id}>
                  <small>{m.code}</small>
                  <p>{m.project.replace(/\s*\(.*?\)\s*$/, "").replace(/:.*$/, "")}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

        <section className="section" style={{ paddingTop: 0 }}>
          <div className="container">
            <div className="band">
              <div>
                <h2>Try the first lesson now. No account needed.</h2>
                <p>Module 01 starts with how computers actually work, then gets you writing Python.</p>
              </div>
              <Link href="/learn/m01/01" className="btn btn-primary">Start Lesson 01</Link>
            </div>
          </div>
        </section>

        <section className="section faq" style={{ paddingTop: 0 }}>
          <div className="container" style={{ maxWidth: 820 }}>
            <div className="section-head"><span className="eyebrow">Questions</span><h2>Frequently asked</h2></div>
            {faqs.map((f) => (
              <details key={f.q}><summary>{f.q}</summary><p>{f.a}</p></details>
            ))}
          </div>
        </section>
      </main>
      <SiteFooter />
    </>
  );
}
