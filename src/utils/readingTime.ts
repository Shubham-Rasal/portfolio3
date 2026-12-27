/** Whole minutes to read a post, leaving out code, markup and figures. */
export function readingMinutes(body: string): number {
  const words = body
    .replace(/```[\s\S]*?```/g, "")
    .replace(/<figure>[\s\S]*?<\/figure>/g, "")
    .replace(/<[^>]+>/g, "")
    .split(/\s+/)
    .filter(Boolean).length;
  return Math.max(1, Math.round(words / 230));
}
