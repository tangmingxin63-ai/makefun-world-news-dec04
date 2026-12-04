import { readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const output = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const artwork = readFileSync(new URL('./artwork.png', import.meta.url));
writeFileSync(join(output, 'entry.png'), artwork);
