// news-image-20261203 entry (Node 22, standard library only).
// The image beside this file sums up the world news of Thursday 3 December 2026
// as a one-page front page; the program copies it to /output/entry.png.
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const source = new URL('./entry.png', import.meta.url);
const target = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');

copyFileSync(source, target);

const bytes = statSync(source).size;
if (bytes > 1048576) {
  console.error(`entry.png is ${bytes} bytes, over the 1 MiB gate limit`);
  process.exitCode = 1;
} else {
  console.log(`copied entry.png (${bytes} bytes) to ${target}`);
}
