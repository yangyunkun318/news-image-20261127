// THE WORLD — Friday 27 November 2026 (news-image-20261127 entry).
//
// The front page was drawn ahead of time by render.py (Pillow: flat
// vector scenes plus real text, deterministic) and ships in this
// repository as entry.png. This program only carries that file to the
// output directory, after checking the PNG signature, the 1024x1024
// dimensions and the 1 MiB size limit.
//
// Try it outside the grader's container with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const LIMIT_PX = 1024;
const LIMIT_BYTES = 1024 * 1024;

const root = dirname(fileURLToPath(import.meta.url));
const bytes = readFileSync(join(root, 'entry.png'));

if (!bytes.subarray(0, MAGIC.length).equals(MAGIC)) {
  throw new Error('entry.png does not start with the PNG signature');
}
// Width and height live in the IHDR chunk as big-endian uint32s at
// offsets 16 and 20.
const wide = bytes.readUInt32BE(16);
const high = bytes.readUInt32BE(20);
if (wide > LIMIT_PX || high > LIMIT_PX) {
  throw new Error(`image is ${wide}x${high}, over the 1024x1024 limit`);
}
if (bytes.length > LIMIT_BYTES) {
  throw new Error(`image is ${bytes.length} bytes, over the 1 MiB limit`);
}

const dest = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(dest, { recursive: true });
writeFileSync(join(dest, 'entry.png'), bytes);
console.log(`wrote entry.png (${wide}x${high}, ${bytes.length} bytes)`);
