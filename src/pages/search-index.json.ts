import { getCollection } from 'astro:content';
import type { APIContext } from 'astro';

export async function GET(): Promise<Response> {
  const posts = (await getCollection('blog')).sort(
    (a, b) => b.data.date.valueOf() - a.data.date.valueOf()
  );

  const strip = (s: string) =>
    s
      .replace(/```[\s\S]*?```/g, ' ')
      .replace(/`([^`]*)`/g, '$1')
      .replace(/!\[[^\]]*\]\([^)]*\)/g, ' ')
      .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1')
      .replace(/[#>*_~|=-]+/g, ' ')
      .replace(/<[^>]+>/g, ' ')
      .replace(/\s+/g, ' ')
      .trim();

  const index = posts.map((post) => ({
    title: post.data.title,
    url: `/${post.id}/`,
    date: post.data.date.toISOString().slice(0, 10),
    tags: post.data.tags,
    text: strip(post.body ?? '').slice(0, 2500),
  }));

  return new Response(JSON.stringify(index), {
    headers: { 'content-type': 'application/json; charset=utf-8' },
  });
}
