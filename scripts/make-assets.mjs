#!/usr/bin/env node
/**
 * Renders static brand assets (OG image + PNG favicon) from SVG.
 * Run: node scripts/make-assets.mjs
 */
import { Resvg } from '@resvg/resvg-js';
import { writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const out = join(root, 'public');

const MONO = "'JetBrains Mono','SFMono-Regular',Menlo,Consolas,monospace";
const SANS = "'Inter','Helvetica Neue',Arial,sans-serif";

function render(svg, file, w, h) {
  const r = new Resvg(svg, {
    fitTo: { mode: 'width', value: w },
    font: { loadSystemFonts: true, defaultFontFamily: 'sans-serif' },
    background: '#0a0d13',
  });
  writeFileSync(join(out, file), r.render().asPng());
  console.log('wrote public/' + file);
}

/* ---------------- OG image 1200×630 ---------------- */
const ogSvg = `
<svg width="1200" height="630" viewBox="0 0 1200 630" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="glow" cx="22%" cy="28%" r="65%">
      <stop offset="0%" stop-color="#ff5a2e" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#ff5a2e" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow2" cx="80%" cy="75%" r="55%">
      <stop offset="0%" stop-color="#4ade80" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#4ade80" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="42" height="42" patternUnits="userSpaceOnUse">
      <path d="M 42 0 L 0 0 0 42" fill="none" stroke="#1b2331" stroke-width="1"/>
    </pattern>
  </defs>

  <rect width="1200" height="630" fill="#0a0d13"/>
  <rect width="1200" height="630" fill="url(#grid)"/>
  <rect width="1200" height="630" fill="url(#glow)"/>
  <rect width="1200" height="630" fill="url(#glow2)"/>

  <!-- terminal window frame -->
  <rect x="80" y="84" width="1040" height="462" rx="18" fill="#0d1119" stroke="#2c3850" stroke-width="1.5"/>
  <circle cx="116" cy="122" r="8" fill="#ff5f57"/>
  <circle cx="142" cy="122" r="8" fill="#febc2e"/>
  <circle cx="168" cy="122" r="8" fill="#28c840"/>
  <text x="600" y="128" font-family="${MONO}" font-size="20" fill="#7d8798" text-anchor="middle">ary@cloud: ~/roar</text>

  <text x="130" y="220" font-family="${MONO}" font-size="26" fill="#4ade80">ary@cloud:~$ whoami</text>
  <text x="130" y="272" font-family="${SANS}" font-size="34" font-weight="700" fill="#e8ecf4">Saputro Aryulianto — Cloud Solutions Architect</text>

  <text x="130" y="352" font-family="${MONO}" font-size="26" fill="#4ade80">ary@cloud:~$ cat credentials</text>
  <text x="130" y="404" font-family="${SANS}" font-size="34" font-weight="700" fill="#ff8c62">RHCA  ·  CKA  ·  CKS  ·  CKAD</text>

  <text x="130" y="484" font-family="${MONO}" font-size="26" fill="#4ade80">ary@cloud:~$ <tspan fill="#ff5a2e">▊</tspan></text>

  <text x="80" y="600" font-family="${MONO}" font-size="21" fill="#8b95ab">
    OpenStack · Kubernetes · Linux · conferences — 30 stories since 2015
  </text>
  <text x="1120" y="600" font-family="${MONO}" font-size="21" fill="#ff5a2e" text-anchor="end" font-weight="700">aryulianto.com</text>
</svg>`;
render(ogSvg, 'og-image.png', 1200, 630);

/* ---------------- Favicon 512×512 ---------------- */
const favSvg = `
<svg width="512" height="512" viewBox="0 0 512 512" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ff5a2e"/>
      <stop offset="100%" stop-color="#b91c1c"/>
    </linearGradient>
  </defs>
  <rect width="512" height="512" rx="112" fill="#0a0d13"/>
  <rect x="18" y="18" width="476" height="476" rx="98" fill="none" stroke="url(#g)" stroke-width="10" opacity="0.9"/>
  <text x="256" y="330" font-family="${MONO}" font-size="270" font-weight="700" fill="#e8ecf4" text-anchor="middle">A</text>
  <rect x="176" y="352" width="160" height="18" rx="9" fill="#ff5a2e"/>
</svg>`;
render(favSvg, 'favicon.png', 512, 512);
render(favSvg, 'apple-touch-icon.png', 180, 180);
