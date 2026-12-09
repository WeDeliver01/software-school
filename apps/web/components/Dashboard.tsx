"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { readProgress, type Progress } from "@/lib/progress";

type CatalogueModule = {
  id: string;
  programme: string;
  code: string;
  title: string;
  project: string;
  lessons: { num: string; title: string; competency: string }[];
};

export function Dashboard({ catalogue }: { catalogue: CatalogueModule[] }) {
  const [progress, setProgress] = useState<Progress>({ completed: [] });
  useEffect(() => setProgress(readProgress()), []);
  const done = new Set(progress.completed);

  const [lastModule, lastLesson] = (progress.last || "m01/01").split("/");
  const mod = catalogue.find((m) => m.id === lastModule) || catalogue[0];
  const lesson = mod.lessons.find((l) => l.num === lastLesson) || mod.lessons[0];
  const nextUp = mod.lessons.find((l) => !done.has(`${mod.id}/${l.num}`)) || lesson;

  const programmeStats = (programme: string) => {
    const mods = catalogue.filter((m) => m.programme === programme);
    const total = mods.reduce((n, m) => n + m.lessons.length, 0);
    const complete = mods.reduce((n, m) => n + m.lessons.filter((l) => done.has(`${m.id}/${l.num}`)).length, 0);
    return { mods, total, complete };
  };

  const comps = new Map<string, { done: number; total: number }>();
  for (const l of mod.lessons) {
    if (!l.competency) continue;
    const c = comps.get(l.competency) || { done: 0, total: 0 };
    c.total += 1;
    if (done.has(`${mod.id}/${l.num}`)) c.done += 1;
    comps.set(l.competency, c);
  }

  return (
    <main className="dash container">
      <div className="dash-head">
        <div>
          <span className="eyebrow">My library</span>
          <h1 style={{ marginTop: 6 }}>Welcome back</h1>
        </div>
        <span className="muted" style={{ fontSize: 14 }}>Demo account · progress is stored in this browser</span>
      </div>

      <div className="dash-grid">
        <div style={{ display: "flex", flexDirection: "column", gap: 24 }}>
          <Link href={`/learn/${mod.id}/${nextUp.num}`} className="card continue">
            <div className="continue-thumb">
              <small>{mod.code} · Lesson {nextUp.num}</small>
              <strong style={{ fontSize: 20 }}>{nextUp.title}</strong>
            </div>
            <div className="continue-body">
              <span className="eyebrow">Continue where you left off</span>
              <h2 style={{ fontSize: 22 }}>{mod.title}</h2>
              <p className="muted">Next lesson: {nextUp.title}</p>
              <span className="btn btn-primary btn-small" style={{ alignSelf: "flex-start" }}>Resume lesson</span>
            </div>
          </Link>

          <section className="card">
            <h2 className="panel-title">My programmes</h2>
            {(["software-engineering", "ai-engineering"] as const).map((p) => {
              const s = programmeStats(p);
              const pct = Math.round((100 * s.complete) / s.total);
              return (
                <div key={p}>
                  <div className="course-row">
                    <div>
                      <h3>{p === "software-engineering" ? "Programme A: Software Engineering" : "Programme B: AI Engineering"}</h3>
                      <p className="muted" style={{ fontSize: 14 }}>
                        {s.complete} of {s.total} lessons · {s.mods.filter((m) => m.lessons.every((l) => done.has(`${m.id}/${l.num}`))).length} of {s.mods.length} modules complete
                      </p>
                      <div className="progress"><div style={{ width: `${pct}%` }} /></div>
                    </div>
                    <strong>{pct}%</strong>
                  </div>
                  {s.mods
                    .filter((m) => {
                      const c = m.lessons.filter((l) => done.has(`${m.id}/${l.num}`)).length;
                      return c > 0 && c < m.lessons.length;
                    })
                    .map((m) => {
                      const c = m.lessons.filter((l) => done.has(`${m.id}/${l.num}`)).length;
                      return (
                        <div key={m.id} className="course-row" style={{ paddingLeft: 18 }}>
                          <div>
                            <h3 style={{ fontSize: 15 }}>{m.code}: {m.title}</h3>
                            <div className="progress"><div style={{ width: `${(100 * c) / m.lessons.length}%` }} /></div>
                          </div>
                          <Link href={`/learn/${m.id}/01`} className="btn btn-ghost btn-small">Open</Link>
                        </div>
                      );
                    })}
                </div>
              );
            })}
          </section>
        </div>

        <aside style={{ display: "flex", flexDirection: "column", gap: 24 }}>
          <section className="card">
            <h2 className="panel-title">Competencies in {mod.code}</h2>
            <ul className="comp-list">
              {[...comps.entries()].slice(0, 7).map(([id, c]) => (
                <li key={id}>
                  <code>{id}</code>
                  <span className={`status ${c.done === c.total ? "status-ok" : c.done ? "status-progress" : "status-new"}`}>
                    {c.done === c.total ? "Ready for assessment" : c.done ? "In progress" : "Not started"}
                  </span>
                </li>
              ))}
            </ul>
          </section>
          <section className="card">
            <h2 className="panel-title">Coming up</h2>
            <ul className="comp-list">
              <li><span>Module project: {mod.project.replace(/:.*$/, "") || "see module"}</span></li>
              <li><span>{mod.code} examination</span><span className="status status-new">After the project</span></li>
            </ul>
          </section>
        </aside>
      </div>
    </main>
  );
}
