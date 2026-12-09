import { SiteHeader } from "@/components/SiteHeader";
import { Dashboard } from "@/components/Dashboard";
import { modules } from "@/lib/content";

export default function DashboardPage() {
  const catalogue = modules.map((m) => ({
    id: m.id,
    programme: m.programme,
    code: m.code,
    title: m.title,
    project: m.project,
    lessons: m.lessons.map((l) => ({ num: l.num, title: l.title, competency: l.competency })),
  }));
  return (
    <>
      <SiteHeader />
      <Dashboard catalogue={catalogue} />
    </>
  );
}
