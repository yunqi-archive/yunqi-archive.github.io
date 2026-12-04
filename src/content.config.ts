import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const projects = defineCollection({
  loader: glob({
    pattern: '**/*.md',
    base: './src/content/projects',
  }),
  schema: z.object({
    title: z.string(),
    subtitle: z.string().optional(),
    description: z.string(),
    category: z.string(),
    year: z.number(),
    cover: z.string().optional(),
    coverAlt: z.string().optional(),
    coverBackground: z.string().default('#DFE6E9'),
    liveUrl: z.string().url().optional(),
    tools: z.string().optional(),
    period: z.string().optional(),
    introHeading: z.string().optional(),
    overview: z.string().optional(),
    liveLabel: z.string().optional(),
    caseStudyReady: z.boolean().default(false),
    featured: z.boolean().default(true),
    draft: z.boolean().default(false),
  }),
});

export const collections = { projects };
