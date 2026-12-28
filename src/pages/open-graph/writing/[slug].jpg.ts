import fs from "node:fs/promises";
import path from "node:path";
import type { APIRoute } from "astro";
import { getCollection, type CollectionEntry } from "astro:content";
import { renderCard } from "../../../utils/socialCard";

type Post = CollectionEntry<"blog"> | CollectionEntry<"interactiveBlog">;

export async function getStaticPaths() {
  const posts: Post[] = [...(await getCollection("blog")), ...(await getCollection("interactiveBlog"))];
  return posts.map((post) => ({ params: { slug: post.id }, props: { post } }));
}

export const GET: APIRoute<{ post: Post }> = async ({ props: { post } }) => {
  // The collection turns `cover` into a built asset, so read the source path from the file.
  const source = await fs.readFile(post.filePath!, "utf8");
  const cover = post.data.cover && source.match(/^cover:\s*["']?(.+?)["']?\s*$/m)?.[1];
  const card = await renderCard({
    title: post.data.title,
    coverPath: cover ? path.resolve(path.dirname(post.filePath!), cover) : undefined,
  });
  return new Response(card, { headers: { "Content-Type": "image/jpeg" } });
};
