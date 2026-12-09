import Link from "next/link";
import { notFound } from "next/navigation";
import { SiteFooter, SiteHeader } from "@/components/SiteHeader";
import { modulesFor, programmes, type ProgrammeSlug } from "@/lib/content";

export function generateStaticParams() {
  return Object.keys(programmes).map((slug) => ({ slug }));
}

export default async function ProgrammePage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  if (!(slug in programmes)) notFound();
  const p = programmes[slug as ProgrammeSlug];
  const mods = modulesFor(p.slug);
  const lessons = mods.reduce((n, m) => n + m.lessons.length, 0);
  return (
    <>
      <SiteHeader />
      <main>
        <section className="prog-hero">
          <div className="container">
            <span className="eyebrow">{p.label}</span>
            <h1>{p.name}</h1>
            <p className="lead">{p.summary}</p>
            <div className="hero-actions">
              <Link href={`/learn/${mods[0].id}/01`} className="btn btn-primary">Watch the first lesson free</Link>
              <Link href="#pricing" className="btn btn-ghost">Enrolment options</Link>
            </div>
            <div className="fact-row">
              <div className="fact"><strong>{p.duration.split(",")[0]}</strong><span>self-paced</span></div>
              <div className="fact"><strong>{mods.length} + capstone</strong><span>modules</span></div>
              <div className="fact"><strong>{lessons}</strong><span>video lessons with practice</span></div>
              <div className="fact"><strong>{p.entry.split(" or ")[0]}</strong><span>entry requirement</span></div>
            </div>
          </div>
        </section>

        <section className="section">
          <div className="container">
            <div className="section-head">
              <span className="eyebrow">Curriculum</span>
              <h2>What you will learn, module by module</h2>
              <p>Every module has a project, a knowledge check in every lesson and a competency map. Open a module to see its lessons.</p>
            </div>
            <div className="outline">
              {mods.map((m, i) => (
                <details key={m.id} open={i === 0}>
                  <summary>
                    <span className="code">{m.code}</span>
                    <h3>{m.title}</h3>
                    <span className="meta">{m.lessons.length} lessons · {m.duration.split(",")[0]}</span>
                  </summary>
                  <ol>
                    {m.lessons.map((l) => (
                      <li key={l.num}>
                        <Link href={`/learn/${m.id}/${l.num}`}>{l.title}</Link>
                      </li>
                    ))}
                  </ol>
                  {m.project && <p className="project-line"><strong>Project:</strong> {m.project}</p>}
                </details>
              ))}
              <details>
                <summary>
                  <span className="code">Capstone</span>
                  <h3>{p.capstone.title}</h3>
                  <span className="meta">Final assessment</span>
                </summary>
                <p className="project-line">{p.capstone.text}</p>
              </details>
            </div>
          </div>
        </section>

        <section className="section" id="pricing" style={{ paddingTop: 0 }}>
          <div className="container">
            <div className="section-head">
              <span className="eyebrow">Enrolment</span>
              <h2>Choose how you pay</h2>
              <p>Prices and plan terms are being finalised. The options below show the planned structure.</p>
            </div>
            <div className="pricing">
              {[
                { name: "Pay once", note: "One payment", items: ["Full programme access", "AI tutor and project assessment", "Certificate on completion"] },
                { name: "Instalments", note: "Fixed monthly payments", items: ["Same access as paying once", "Payment plan terms to be confirmed"] },
                { name: "Monthly", note: "Subscription", items: ["Access while subscribed", "Subscription terms to be confirmed"] },
              ].map((plan) => (
                <div key={plan.name} className="card price-card">
                  <h3>{plan.name}</h3>
                  <p className="price">Price to be confirmed · {plan.note}</p>
                  <ul>{plan.items.map((i) => <li key={i}>{i}</li>)}</ul>
                </div>
              ))}
            </div>
            <p className="muted" style={{ marginTop: 18, fontSize: 14 }}>
              Academy certificate with a public verification page. Not an accredited qualification.
            </p>
          </div>
        </section>
      </main>
      <SiteFooter />
    </>
  );
}
