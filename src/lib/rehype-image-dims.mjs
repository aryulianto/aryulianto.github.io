// Adds width/height (read from /public) plus lazy loading to markdown images,
// so posts don't shift layout while images load.
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { imageSize } from 'image-size';

function walk(node, fn) {
  fn(node);
  if (node.children) node.children.forEach((c) => walk(c, fn));
}

export function rehypeImageDims() {
  return (tree) => {
    walk(tree, (node) => {
      if (node.type !== 'element' || node.tagName !== 'img') return;
      const src = String(node.properties?.src ?? '');
      node.properties.loading = 'lazy';
      node.properties.decoding = 'async';
      if (!src.startsWith('/')) return;
      try {
        const { width, height } = imageSize(readFileSync(join(process.cwd(), 'public', src)));
        if (width && height) {
          node.properties.width = width;
          node.properties.height = height;
        }
      } catch {
        /* missing file: leave as is */
      }
    });
  };
}
