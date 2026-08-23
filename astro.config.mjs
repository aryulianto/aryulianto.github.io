// @ts-check
import { defineConfig } from 'astro/config';
import { unified } from '@astrojs/markdown-remark';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: 'https://www.aryulianto.com',
  integrations: [sitemap()],
  // Keep classic HTML-aware whitespace compression (Astro 7 defaults to JSX rules).
  compressHTML: true,
  markdown: {
    // Explicit unified pipeline (Astro 7): full remark/rehype with GFM.
    processor: unified(),
    shikiConfig: {
      themes: {
        light: 'github-light',
        dark: 'github-dark',
      },
      wrap: true,
    },
  },
  vite: {
    build: {
      // Slightly lower target for broad browser support.
      target: 'es2020',
    },
  },
});
