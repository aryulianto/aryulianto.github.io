# ROAR — aryulianto.com

Personal site & blog of **Saputro Aryulianto** — cloud, OpenStack, Kubernetes, Linux, and field reports since 2015.

## Stack

- [Astro](https://astro.build) 7 (static site generator)
- Content collections with a glob loader over `src/content/blog/*.md`
- Shiki dual-theme (github-light / github-dark) code highlighting, RSS, sitemap, client-side search index
- Newsreader (serif) + JetBrains Mono, self-hosted via Fontsource; light/dark follows the system, with a toggle
- GitHub Actions → GitHub Pages

## Development

```bash
npm install
npm run dev       # http://localhost:4321
npm run build     # outputs ./dist
```

## Structure

```
src/
  content/blog/     # one markdown file per post (filename = URL slug)
  data/site.ts      # name, social links, projects list (edit here)
  lib/posts.ts      # sorting, reading time, topics, related posts
  lib/rehype-image-dims.mjs  # adds width/height + lazy loading to images
  pages/            # index, blog, topics, projects, about, [...slug] (posts), 404, rss, search-index
  components/       # Header, Footer, Entry, SearchBox
  layouts/Base.astro
  styles/global.css # design tokens + all styles
public/             # images + static assets
scripts/            # asset generators (OG image, favicons)
migration/          # one-off Jekyll→Astro migration scripts (not used at runtime)
```

## Deployment

Push to `main` — the `deploy.yml` workflow builds and publishes via GitHub Actions
(repo **Settings → Pages → Source: GitHub Actions**).

## Notes

- Post URLs are preserved from the old Jekyll site: `/post-title/` (no `/blog/` prefix).
- Topics are a curated grouping (see `topics` in `src/lib/posts.ts`), not raw tags.
- Regenerate brand assets: `node scripts/make-assets.mjs`.
