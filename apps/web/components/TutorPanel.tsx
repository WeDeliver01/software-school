"use client";

import { useEffect, useRef, useState } from "react";

type Msg = { role: "user" | "assistant" | "note"; content: string };

export function TutorPanel({ moduleId, lessonNum, lessonTitle, onClose }: { moduleId: string; lessonNum: string; lessonTitle: string; onClose: () => void }) {
  const [messages, setMessages] = useState<Msg[]>([]);
  const [input, setInput] = useState("");
  const [busy, setBusy] = useState(false);
  const bodyRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    bodyRef.current?.scrollTo({ top: bodyRef.current.scrollHeight });
  }, [messages]);

  const suggestions = [
    `Explain the main idea of "${lessonTitle}" in two sentences.`,
    "Give me a hint for the exercise without the answer.",
    "Quiz me with one question on this lesson.",
  ];

  async function send(text: string) {
    if (!text.trim() || busy) return;
    const next: Msg[] = [...messages, { role: "user", content: text }];
    setMessages(next);
    setInput("");
    setBusy(true);
    try {
      const res = await fetch("/api/tutor", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          moduleId,
          lesson: lessonNum,
          messages: next.filter((m) => m.role !== "note").map(({ role, content }) => ({ role, content })),
        }),
      });
      const data = await res.json();
      if (data.reply) setMessages((m) => [...m, { role: "assistant", content: data.reply }]);
      else if (data.error === "tutor_not_configured")
        setMessages((m) => [...m, { role: "note", content: "The tutor is not connected in this preview build. Set ANTHROPIC_API_KEY on the server to enable it." }]);
      else setMessages((m) => [...m, { role: "note", content: "The tutor is unavailable right now. Please try again shortly." }]);
    } catch {
      setMessages((m) => [...m, { role: "note", content: "The tutor is unavailable right now. Please try again shortly." }]);
    } finally {
      setBusy(false);
    }
  }

  return (
    <aside className="tutor" aria-label="AI tutor">
      <div className="tutor-head">
        <div>
          <h2>AI tutor</h2>
          <p>Explains, hints and reviews. It will not do assessed work for you.</p>
          <span className="context-chip" style={{ marginTop: 10 }}>Lesson {lessonNum}: {lessonTitle}</span>
        </div>
        <button className="tutor-close" onClick={onClose} aria-label="Close tutor">×</button>
      </div>
      <div className="tutor-body" ref={bodyRef}>
        <div className="msg msg-tutor">I have this lesson open. What would you like to work through?</div>
        {messages.length === 0 && (
          <div className="suggestions">
            {suggestions.map((s) => <button key={s} onClick={() => send(s)}>{s}</button>)}
          </div>
        )}
        {messages.map((m, i) => (
          <div key={i} className={`msg ${m.role === "user" ? "msg-user" : m.role === "note" ? "msg-note" : "msg-tutor"}`}>{m.content}</div>
        ))}
        {busy && <div className="msg msg-tutor muted">Thinking…</div>}
      </div>
      <form className="tutor-form" onSubmit={(e) => { e.preventDefault(); send(input); }}>
        <input value={input} onChange={(e) => setInput(e.target.value)} placeholder="Ask about this lesson" aria-label="Message the tutor" />
        <button className="btn btn-primary btn-small" type="submit" disabled={busy || !input.trim()}>Send</button>
      </form>
    </aside>
  );
}
