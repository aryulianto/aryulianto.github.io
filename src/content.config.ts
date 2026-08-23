import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const blog = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/blog' }),
  schema: z.object({
    title: z.string(),
    date: z.coerce.date(),
    tags: z.array(z.coerce.string()).default([]),
    categories: z.array(z.coerce.string()).default([]),
    description: z.string().default(''),
  }),
});

export const collections = { blog };
