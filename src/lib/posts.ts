import { getCollection, type CollectionEntry } from 'astro:content';

export type Post = CollectionEntry<'blog'>;

export async function getPosts(): Promise<Post[]> {
  return (await getCollection('blog')).sort(
    (a, b) => b.data.date.valueOf() - a.data.date.valueOf()
  );
}

export function readingTime(post: Post): number {
  const words = (post.body ?? '').split(/\s+/).filter(Boolean).length;
  return Math.max(1, Math.round(words / 200));
}

export function formatDate(d: Date, style: 'long' | 'short' = 'long'): string {
  return d.toLocaleDateString('en-US', {
    year: 'numeric',
    month: style === 'long' ? 'long' : 'short',
    day: 'numeric',
    timeZone: 'UTC',
  });
}

/**
 * Topics are a curated, small set derived from the existing tags/categories
 * (the raw tags are too noisy to browse by). Each post belongs to exactly one.
 */
export interface Topic {
  slug: string;
  name: string;
  blurb: string;
  match: (p: Post) => boolean;
}

const has = (p: Post, ...keys: string[]) => {
  const all = [...p.data.tags, ...p.data.categories].map((s) => s.toLowerCase());
  return keys.some((k) => all.includes(k.toLowerCase()));
};

export const topics: Topic[] = [
  {
    slug: 'openstack',
    name: 'OpenStack',
    blurb: 'Nova, Neutron, Cinder and the small problems that show up when you run them.',
    match: (p) => has(p, 'OpenStack', 'TripleO'),
  },
  {
    slug: 'field-reports',
    name: 'Field reports & life',
    blurb: 'Conference reports, trips, and the occasional non-technical post.',
    match: (p) => p.data.title.startsWith('[FR]') || has(p, 'Trip', 'Life', 'Field Report', 'Report'),
  },
  {
    slug: 'containers-virtualization',
    name: 'Containers & virtualization',
    blurb: 'OpenShift, Docker Swarm, Proxmox and friends.',
    match: (p) => has(p, 'OpenShift', 'docker', 'Proxmox', 'Virtualisasi', 'KVM'),
  },
  {
    slug: 'linux-networking',
    name: 'Linux & networking',
    blurb: 'openSUSE, SSH, VLANs, VRRP, storage — day-to-day Linux.',
    match: () => true, // fallback
  },
];

export function topicOf(p: Post): Topic {
  return topics.find((t) => t.match(p))!;
}

export function postsByTopic(posts: Post[]): Map<string, Post[]> {
  const m = new Map<string, Post[]>(topics.map((t) => [t.slug, []]));
  for (const p of posts) m.get(topicOf(p).slug)!.push(p);
  return m;
}

/** Related = same topic first, then shared tags; most recent first. */
export function relatedPosts(post: Post, all: Post[], n = 3): Post[] {
  const topic = topicOf(post).slug;
  const tags = new Set(post.data.tags.map((t) => t.toLowerCase()));
  return all
    .filter((p) => p.id !== post.id)
    .map((p) => ({
      p,
      s:
        (topicOf(p).slug === topic ? 2 : 0) +
        p.data.tags.filter((t) => tags.has(t.toLowerCase())).length,
    }))
    .filter((x) => x.s > 0)
    .sort((a, b) => b.s - a.s || b.p.data.date.valueOf() - a.p.data.date.valueOf())
    .slice(0, n)
    .map((x) => x.p);
}
