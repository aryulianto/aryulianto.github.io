// Recovers dead blog.aryulianto.com images from the Wayback Machine into public/images/
// Writes migration/image-map.json: { originalUrl: "/images/fileName" }
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { join, basename } from 'node:path';

const root = new URL('..', import.meta.url).pathname;
const imgDir = join(root, 'public/images');
mkdirSync(imgDir, { recursive: true });

const urls = readFileSync('/tmp/wpicms.txt', 'utf8')
  .split('\n').map(s => s.trim()).filter(Boolean);

const map = {};
let ok = 0, fail = 0;

for (const url of urls) {
  const file = basename(url);
  const dest = join(imgDir, file);
  if (existsSync(dest) && readFileSync(dest).length > 1000) {
    map[url] = `/images/${file}`;
    ok++;
    continue;
  }
  // query wayback availability
  const api = `http://archive.org/wayback/available?url=${encodeURIComponent(url)}`;
  let snapshot = null;
  try {
    const r = await fetch(api, { signal: AbortSignal.timeout(20000) });
    const j = await r.json();
    snapshot = j?.archived_snapshots?.closest?.url ?? null;
  } catch {}
  if (!snapshot) {
    console.log(`MISS  ${url}`);
    fail++;
    continue;
  }
  // use id_ raw mode to get original bytes
  const raw = snapshot.replace('/web/', '/web/id_');
  try {
    const r = await fetch(raw, { signal: AbortSignal.timeout(60000) });
    if (!r.ok) throw new Error(`HTTP ${r.status}`);
    const buf = Buffer.from(await r.arrayBuffer());
    if (buf.length < 500) throw new Error('too small, likely not an image');
    writeFileSync(dest, buf);
    map[url] = `/images/${file}`;
    ok++;
    console.log(`OK    ${file}  (${(buf.length/1024).toFixed(0)} KB)`);
  } catch (e) {
    console.log(`FAIL  ${url}  (${e.message})`);
    fail++;
  }
  await new Promise(r => setTimeout(r, 300));
}

writeFileSync(join(root, 'migration/image-map.json'), JSON.stringify(map, null, 2));
console.log(`\nDone: ${ok} recovered, ${fail} missing`);
