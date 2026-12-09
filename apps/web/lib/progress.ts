"use client";

export type Progress = { completed: string[]; last?: string };
const KEY = "academy-progress";

export function readProgress(): Progress {
  if (typeof window === "undefined") return { completed: [] };
  try {
    return JSON.parse(window.localStorage.getItem(KEY) || "") as Progress;
  } catch {
    return { completed: [] };
  }
}

export function writeProgress(p: Progress) {
  window.localStorage.setItem(KEY, JSON.stringify(p));
}
