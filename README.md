# ROAR — aryulianto.com

Personal site & blog of **Saputro Aryulianto** — cloud, OpenStack, Kubernetes, Linux, and travel stories since 2015.

## Stack

- [Astro](https://astro.build) 7 (static site generator)
- Content collections with a glob loader over `src/content/blog/*.md`
- Shiki (github-dark) code highlighting, RSS, sitemap, client-side search index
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
  pages/            # index, blog, [...slug] (posts), about, 404, rss, search-index
  components/       # Header, Footer, TerminalHero, PostCard, SearchBox
  layouts/Base.astro
  styles/global.css
public/             # images + static assets
scripts/            # asset generators (OG image, favicons)
migration/          # one-off Jekyll→Astro migration scripts (not used at runtime)
```

## Deployment

Push to `main` — the `deploy.yml` workflow builds and publishes via GitHub Actions
(repo **Settings → Pages → Source: GitHub Actions**).

## Notes

- Post URLs are preserved from the old Jekyll site: `/post-title/` (no `/blog/` prefix).
- Regenerate brand assets: `node scripts/make-assets.mjs`.
