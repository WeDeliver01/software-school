"use client";

import { useState } from "react";

export function KnowledgeCheck({ moduleId, lesson, questions }: { moduleId: string; lesson: string; questions: string[] }) {
  const [responses, setResponses] = useState<string[]>(() => questions.map(() => ""));
  const [answers, setAnswers] = useState<string[] | null>(null);
  const [error, setError] = useState("");

  if (!questions.length) return <p className="muted">This lesson is assessed through the module project.</p>;

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setError("");
    const res = await fetch("/api/check", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ moduleId, lesson, responses }),
    });
    if (!res.ok) return setError("Could not load the model answers. Try again.");
    setAnswers((await res.json()).answers);
  }

  return (
    <form onSubmit={submit} style={{ maxWidth: 760 }}>
      <p className="muted" style={{ marginBottom: 18 }}>Answer in your own words. Model answers appear after you submit.</p>
      {questions.map((q, i) => (
        <div key={i} className="question">
          <label htmlFor={`q${i}`}>{i + 1}. {q}</label>
          <textarea
            id={`q${i}`}
            value={responses[i]}
            onChange={(e) => setResponses((r) => r.map((v, j) => (j === i ? e.target.value : v)))}
            disabled={!!answers}
          />
          {answers?.[i] && <div className="model-answer"><strong>Model answer: </strong>{answers[i]}</div>}
        </div>
      ))}
      {error && <p style={{ color: "#a23b16" }}>{error}</p>}
      {!answers && (
        <button className="btn btn-primary" type="submit" disabled={responses.some((r) => r.trim().length < 3)}>
          Submit answers
        </button>
      )}
    </form>
  );
}
