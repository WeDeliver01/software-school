import answers from "@/content/answers.json";

// Model answers are released only after a submission with an attempt for every question.
export async function POST(req: Request) {
  const body = (await req.json().catch(() => null)) as { moduleId?: string; lesson?: string; responses?: string[] } | null;
  const key = `${body?.moduleId}/${body?.lesson}`;
  const list = (answers as Record<string, string[]>)[key];
  if (!list) return Response.json({ error: "not_found" }, { status: 404 });
  if (!Array.isArray(body?.responses) || body.responses.length < list.length || body.responses.some((r) => !r || r.trim().length < 3)) {
    return Response.json({ error: "answer_every_question" }, { status: 400 });
  }
  return Response.json({ answers: list });
}
