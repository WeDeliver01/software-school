import { marked } from "marked";
import data from "@/content/curriculum.json";

export type Lesson = {
  num: string;
  title: string;
  meta: string;
  competency: string;
  questions?: string[];
  sections: Partial<Record<"objectives" | "narration" | "visual" | "demonstration" | "practical" | "check", string>>;
};

export type Module = {
  id: string;
  programme: "software-engineering" | "ai-engineering";
  code: string;
  title: string;
  level: string;
  duration: string;
  project: string;
  lessons: Lesson[];
};

export const modules = (data as { modules: Module[] }).modules;

export const programmes = {
  "software-engineering": {
    slug: "software-engineering",
    name: "Software Engineering",
    label: "Programme A",
    summary:
      "From your first Python program to a deployed, tested, full-stack business platform. Eight modules and a capstone.",
    duration: "42-52 weeks, self-paced",
    entry: "No prior experience required",
    capstone: {
      title: "Business Management Platform",
      text: "A multi-tenant platform for customers, products, inventory, sales and reporting, built with Next.js, TypeScript and PostgreSQL, tested and deployed to production.",
    },
  },
  "ai-engineering": {
    slug: "ai-engineering",
    name: "AI Engineering",
    label: "Programme B",
    summary:
      "Build, evaluate and deploy AI systems: machine learning, deep learning, LLM applications, retrieval, agents and production safety. Nine modules and a capstone.",
    duration: "52-63 weeks, self-paced",
    entry: "Programme A or equivalent programming foundations",
    capstone: {
      title: "Intelligent Operations Suite",
      text: "A predictive model, an AI assistant, a knowledge system and an operations agent for the Business Management Platform, evaluated, secured, monitored and governed.",
    },
  },
} as const;

export type ProgrammeSlug = keyof typeof programmes;

export function modulesFor(slug: ProgrammeSlug) {
  return modules.filter((m) => m.programme === slug);
}

export function getModule(id: string) {
  return modules.find((m) => m.id === id);
}

export function getLesson(moduleId: string, num: string) {
  const mod = getModule(moduleId);
  if (!mod) return undefined;
  const index = mod.lessons.findIndex((l) => l.num === num);
  if (index < 0) return undefined;
  return { mod, lesson: mod.lessons[index], index, prev: mod.lessons[index - 1], next: mod.lessons[index + 1] };
}

export function md(text: string | undefined) {
  return text ? (marked.parse(text, { async: false }) as string) : "";
}

export function plain(text: string | undefined, max = 220) {
  if (!text) return "";
  const t = text.replace(/[#*`>_|-]+/g, " ").replace(/\s+/g, " ").trim();
  return t.length > max ? t.slice(0, max).replace(/\s\S*$/, "") + "…" : t;
}

export function firstBullets(text: string | undefined, n = 3) {
  if (!text) return [];
  return text
    .split("\n")
    .filter((l) => /^\s*[-*]\s+/.test(l))
    .slice(0, n)
    .map((l) => l.replace(/^\s*[-*]\s+/, "").replace(/\*\*/g, ""));
}

export const totals = {
  modules: modules.length,
  lessons: modules.reduce((n, m) => n + m.lessons.length, 0),
};
