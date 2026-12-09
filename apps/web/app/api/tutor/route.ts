import Anthropic from "@anthropic-ai/sdk";
import { getLesson } from "@/lib/content";

const MODEL = process.env.TUTOR_MODEL || "claude-opus-5-5";

type ChatMessage = { role: "user" | "assistant"; content: string };

function systemPrompt(moduleCode: string, moduleTitle: string, lessonTitle: string, context: string) {
  return `You are the AI tutor of an online software engineering academy. The student is on ${moduleCode} (${moduleTitle}), lesson "${lessonTitle}".

Teach, do not do the work. Explain concepts clearly and briefly, ask a guiding question when the student is stuck, give hints before full solutions and review code the student shares. Do not write solutions to module projects, examinations or other assessed work. If asked to, explain that you can help them understand the problem instead.

Keep answers short and practical, at the level of this lesson. Use plain language and small examples.

Lesson material for context:
<lesson>
${context}
</lesson>`;
}

export async function POST(req: Request) {
  const body = (await req.json().catch(() => null)) as { moduleId?: string; lesson?: string; messages?: ChatMessage[] } | null;
  const found = body?.moduleId && body.lesson ? getLesson(body.moduleId, body.lesson) : undefined;
  if (!found || !Array.isArray(body?.messages) || !body.messages.length) {
    return Response.json({ error: "bad_request" }, { status: 400 });
  }
  if (!process.env.ANTHROPIC_API_KEY && !process.env.ANTHROPIC_AUTH_TOKEN) {
    return Response.json({ error: "tutor_not_configured" }, { status: 503 });
  }

  const { mod, lesson } = found;
  const context = [lesson.sections.objectives, lesson.sections.narration].filter(Boolean).join("\n\n").slice(0, 8000);
  const messages = body.messages
    .filter((m) => (m.role === "user" || m.role === "assistant") && typeof m.content === "string" && m.content.trim())
    .slice(-12)
    .map((m) => ({ role: m.role, content: m.content.slice(0, 4000) }));

  try {
    const client = new Anthropic();
    const response = await client.messages.create({
      model: MODEL,
      max_tokens: 1500,
      output_config: { effort: "low" },
      system: systemPrompt(mod.code, mod.title, lesson.title, context),
      messages,
    });
    if (response.stop_reason === "refusal") {
      return Response.json({ reply: "I can't help with that one. Try asking about the lesson in a different way." });
    }
    const reply = response.content.flatMap((b) => (b.type === "text" ? [b.text] : [])).join("");
    return Response.json({ reply });
  } catch (err) {
    console.error("tutor_error", err instanceof Error ? err.message : err);
    return Response.json({ error: "tutor_unavailable" }, { status: 502 });
  }
}
