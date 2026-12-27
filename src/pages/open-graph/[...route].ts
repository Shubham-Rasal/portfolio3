import { OGImageRoute } from 'astro-og-canvas';

// Posts have their own cards: see writing/[slug].jpg.ts
const pages: Record<string, { title: string; description: string }> = {
  // Other pages
  'writing': {
    title: 'Writing',
    description: 'My blog page',
  },
  'index': {
    title: 'Home Page',
    description: 'Welcome to my home page.',
  },
  'projects': {
    title: 'Projects',
    description: 'My projects page.',
  }
};

export const { getStaticPaths, GET } = OGImageRoute({
  // Tell us the name of your dynamic route segment.
  // In this case it's `route`, because the file is named `[...route].ts`.
  param: 'route',

  // A collection of pages to generate images for.
  // The keys of this object are used to generate the path for that image.
  pages,

  // For each page, this callback will be used to customize the OpenGraph image.
  getImageOptions: (_path, page) => ({
    title: page.title,
    description: page.description,
    bgGradient: [[24, 24, 27]],
    border: { color: [63, 63, 70], width: 20 },
    padding: 60,
  }),
});
