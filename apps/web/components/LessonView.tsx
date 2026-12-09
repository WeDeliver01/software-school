"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { readProgress, writeProgress, type Progress } from "@/lib/progress";
import { KnowledgeCheck } from "./KnowledgeCheck";
import { TutorPanel } from "./TutorPanel";

type Props = {
  moduleId: string;
  moduleCode: string;
  moduleTitle: string;
  outline: { num: string; title: string; meta: string }[];
  lesson: {
    num: string;
    title: string;
    meta: string;
    competency: string;
    cue: string;
    questions: string[];
    html: Record<"objectives" | "narration" | "visual" | "demonstration" | "practical", string>;
  };
  prev?: string;
  next?: string;
};

const TABS = [
  ["overview", "Overview"],
  ["transcript", "Transcript"],
  ["exercise", "Exercise"],
  ["check", "Knowledge check"],
  ["resources", "Resources"],
] as const;

export function LessonView({ moduleId, moduleCode, moduleTitle, outline, lesson, prev, next }: Props) {
  const key = `${moduleId}/${lesson.num}`;
  const [progress, setProgress] = useState<Progress>({ completed: [] });
  const [tab, setTab] = useState<(typeof TABS)[number][0]>("overview");
  const [tutorOpen, setTutorOpen] = useState(false);

  useEffect(() => {
    const p = readProgress();
    const updated = { ...p, last: key };
    writeProgress(updated);
    setProgress(updated);
    setTab("overview");
  }, [key]);

  const done = new Set(progress.completed);
  const isDone = done.has(key);
  const moduleDone = outline.filter((l) => done.has(`${moduleId}/${l.num}`)).length;

  function toggleComplete() {
    const completed = isDone ? progress.completed.filter((k) => k !== key) : [...progress.completed, key];
    const updated = { ...progress, completed };
    writeProgress(updated);
    setProgress(updated);
  }

  return (
    <>
      <div className="player">
        <aside className="sidebar" aria-label="Lessons in this module">
          <div className="sidebar-head">
            <small>{moduleCode}</small>
            <h2>{moduleTitle}</h2>
            <div className="progress" style={{ marginTop: 12 }}>
              <div style={{ width: `${(100 * moduleDone) / outline.length}%` }} />
            </div>
            <p className="muted" style={{ fontSize: 13, marginTop: 6 }}>{moduleDone} of {outline.length} lessons complete</p>
          </div>
          <nav>
            {outline.map((l) => (
              <Link
                key={l.num}
                href={`/learn/${moduleId}/${l.num}`}
                className={`lesson-link${l.num === lesson.num ? " active" : ""}`}
                aria-current={l.num === lesson.num ? "page" : undefined}
              >
                <span className={`tick${done.has(`${moduleId}/${l.num}`) ? " done" : ""}`} />
                <span>
                  {l.num}. {l.title}
                  <small>{l.meta}</small>
                </span>
              </Link>
            ))}
          </nav>
        </aside>

        <div>
          <div className="stage-wrap">
            <div className="stage" role="img" aria-label={`Lecture video for ${lesson.title}`}>
              <span className="slide-code">{moduleCode} · Lesson {lesson.num}</span>
              <div className="slide-row">
                <h2 className="slide-title">{lesson.title}</h2>
                <button className="play" aria-label="Play lecture (video in production)" onClick={() => setTab("transcript")} />
              </div>
              {lesson.cue ? <p className="slide-cue">{lesson.cue}</p> : <span />}
            </div>
            <div className="stage-controls">
              <span>0:00</span>
              <div className="track" />
              <span className="pill">1x</span>
              <span className="pill">CC</span>
              <span className="note">Video in production · transcript available</span>
            </div>
          </div>

          <div className="lesson-main">
            <div className="lesson-title-row">
              <div>
                <span className="eyebrow">Lesson {lesson.num}</span>
                <h1 style={{ marginTop: 6 }}>{lesson.title}</h1>
                <p className="muted" style={{ marginTop: 6, fontSize: 14 }}>{lesson.meta}</p>
              </div>
              <div className="actions">
                <button className={`btn btn-small ${isDone ? "btn-ghost" : "btn-primary"}`} onClick={toggleComplete}>
                  {isDone ? "Completed ✓" : "Mark complete"}
                </button>
                {next && <Link href={`/learn/${moduleId}/${next}`} className="btn btn-ghost btn-small">Next lesson</Link>}
              </div>
            </div>

            <div className="tabs" role="tablist">
              {TABS.map(([id, label]) => (
                <button key={id} role="tab" className="tab" aria-selected={tab === id} onClick={() => setTab(id)}>
                  {label}
                </button>
              ))}
            </div>

            {tab === "overview" && (
              <div className="overview-grid">
                <div className="prose">
                  <h3 style={{ marginTop: 0 }}>In this lesson you will</h3>
                  <div dangerouslySetInnerHTML={{ __html: lesson.html.objectives }} />
                </div>
                <div className="side-note">
                  <p className="muted" style={{ fontSize: 12, textTransform: "uppercase", letterSpacing: "0.08em", fontWeight: 600 }}>Competency</p>
                  <code style={{ fontFamily: "var(--mono)", fontSize: 13 }}>{lesson.competency || "Module project"}</code>
                  <p style={{ marginTop: 14 }} className="muted">Finish the knowledge check and the exercise to count this lesson towards the competency.</p>
                  <button className="btn btn-ghost btn-small" style={{ marginTop: 14 }} onClick={() => setTutorOpen(true)}>Ask the tutor about this lesson</button>
                </div>
              </div>
            )}
            {tab === "transcript" && <div className="prose" dangerouslySetInnerHTML={{ __html: lesson.html.narration }} />}
            {tab === "exercise" && (
              <div className="prose">
                {lesson.html.demonstration && (<><h3 style={{ marginTop: 0 }}>Demonstration</h3><div dangerouslySetInnerHTML={{ __html: lesson.html.demonstration }} /></>)}
                {lesson.html.practical && (<><h3>Your exercise</h3><div dangerouslySetInnerHTML={{ __html: lesson.html.practical }} /></>)}
              </div>
            )}
            {tab === "check" && <KnowledgeCheck moduleId={moduleId} lesson={lesson.num} questions={lesson.questions} />}
            {tab === "resources" && (
              <div className="prose">
                <h3 style={{ marginTop: 0 }}>Lesson resources</h3>
                <ul>
                  <li>Transcript: see the Transcript tab.</li>
                  <li>Starter code and slides: published with the lecture video.</li>
                </ul>
                <h3>Visual direction for this lecture</h3>
                <div dangerouslySetInnerHTML={{ __html: lesson.html.visual }} />
              </div>
            )}

            <div style={{ display: "flex", justifyContent: "space-between", marginTop: 40 }}>
              {prev ? <Link href={`/learn/${moduleId}/${prev}`} className="btn btn-ghost btn-small">Previous lesson</Link> : <span />}
              {next ? <Link href={`/learn/${moduleId}/${next}`} className="btn btn-dark btn-small">Next lesson</Link> : <span />}
            </div>
          </div>
        </div>
      </div>

      {!tutorOpen && (
        <button className="btn btn-primary tutor-fab" onClick={() => setTutorOpen(true)}>Ask the tutor</button>
      )}
      {tutorOpen && (
        <TutorPanel
          moduleId={moduleId}
          lessonNum={lesson.num}
          lessonTitle={lesson.title}
          onClose={() => setTutorOpen(false)}
        />
      )}
    </>
  );
}
