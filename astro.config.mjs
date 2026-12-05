// @ts-check
import { defineConfig } from 'astro/config';
import { unified } from '@astrojs/markdown-remark';
import sitemap from '@astrojs/sitemap';
import { rehypeImageDims } from './src/lib/rehype-image-dims.mjs';

export default defineConfig({
  site: 'https://www.aryulianto.com',
  integrations: [sitemap()],
  // Keep classic HTML-aware whitespace compression (Astro 7 defaults to JSX rules).
  compressHTML: true,
  markdown: {
    // Explicit unified pipeline (Astro 7): full remark/rehype with GFM.
    processor: unified(),
    rehypePlugins: [rehypeImageDims],
    shikiConfig: {
      // Dual themes: colours come from CSS variables so code follows light/dark.
      themes: { light: 'github-light', dark: 'github-dark' },
      defaultColor: false,
      wrap: false,
    },
  },
  vite: {
    build: {
      target: 'es2020',
    },
  },
});
