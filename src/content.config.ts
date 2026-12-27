import { glob } from "astro/loaders";
import { defineCollection } from "astro:content";
import { z } from "astro/zod";

const blogCollection = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./src/content/blog" }),
  schema: ({ image }) => z.object({
    title: z.string(),
    date: z.date(),
    tags: z.array(z.string()),
    cover: image().optional(),
    coverAlt: z.string().optional(),
  }),
});

const interactiveBlogCollection = defineCollection({
  loader: glob({ pattern: "**/*.mdx", base: "./src/content/blog" }),
  schema: ({ image }) => z.object({
    title: z.string(),
    date: z.date(),
    tags: z.array(z.string()),
    cover: image().optional(),
    coverAlt: z.string().optional(),
  }),
});

export const collections = {
  blog: blogCollection,
  interactiveBlog: interactiveBlogCollection,
};
