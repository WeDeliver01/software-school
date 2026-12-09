import Link from "next/link";
import { notFound } from "next/navigation";
import { Brand } from "@/components/SiteHeader";
import { LessonView } from "@/components/LessonView";
import { firstBullets, getLesson, md } from "@/lib/content";

export default async function LessonPage({ params }: { params: Promise<{ module: string; lesson: string }> }) {
  const { module: moduleId, lesson: num } = await params;
  const found = getLesson(moduleId, num);
  if (!found) notFound();
  const { mod, lesson, prev, next } = found;
  const s = lesson.sections;
  const cue = firstBullets(s.visual, 1)[0] || "";

  return (
    <>
      <div className="player-bar">
        <div className="crumbs">
          <Brand />
          <span className="muted crumb-sep" aria-hidden="true">/</span>
          <Link href="/dashboard" className="crumb-library">My library</Link>
          <span className="muted" aria-hidden="true">/</span>
          <strong>{mod.code}: {mod.title}</strong>
        </div>
        <div className="bar-progress" id="bar-progress" />
      </div>
      <LessonView
        moduleId={mod.id}
        moduleCode={mod.code}
        moduleTitle={mod.title}
        outline={mod.lessons.map((l) => ({ num: l.num, title: l.title, meta: l.meta.split("·")[0].trim() }))}
        lesson={{
          num: lesson.num,
          title: lesson.title,
          meta: lesson.meta,
          competency: lesson.competency,
          cue,
          questions: lesson.questions || [],
          html: {
            objectives: md(s.objectives),
            narration: md(s.narration),
            visual: md(s.visual),
            demonstration: md(s.demonstration),
            practical: md(s.practical),
          },
        }}
        prev={prev?.num}
        next={next?.num}
      />
    </>
  );
}
