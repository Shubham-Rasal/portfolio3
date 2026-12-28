import type { APIRoute } from "astro";
import { renderCard } from "../../utils/socialCard";

/** The preview for every page that isn't a post. */
export const GET: APIRoute = async () => {
  const card = await renderCard({
    title: "Shubham Rasal",
    line: "I build AI agents at Oracle, and Sam, a video editor you talk to.",
    coverPath: "src/content/blog/covers/stop-fixing-the-codebase-fix-the-agent.webp",
  });
  return new Response(card, { headers: { "Content-Type": "image/jpeg" } });
};
