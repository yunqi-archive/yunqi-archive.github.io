import type { MarkdownInstance } from 'astro';
import order from '../data/project-order.json';

const entries = import.meta.glob<
  MarkdownInstance<Record<string, any>>
>('../content/projects/*.md', { eager: true });

export function getProjects() {
  return Object.entries(entries).map(([path, entry]) => ({
    id: path.split('/').pop()!.replace(/\.md$/, ''),
    data: entry.frontmatter,
    Content: entry.Content,
  }));
}

export type Project = ReturnType<typeof getProjects>[number];

export async function getFeaturedProjects() {
  const projects = getProjects().filter(
    p => p.data.featured !== false && !p.data.draft
  );

  const rank = (id: string) => {
    const i = order.indexOf(id);
    return i === -1 ? Infinity : i;
  };

  return projects.sort((a, b) =>
    rank(a.id) - rank(b.id) ||
    b.data.year - a.data.year ||
    a.id.localeCompare(b.id)
  );
}
