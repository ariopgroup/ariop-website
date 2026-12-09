#!/usr/bin/env node
// Copies the Draco decoder that ships with three.js into 3d-lab/public/draco/,
// so compressed Blender models load from our own site instead of Google's CDN.
// Runs before `npm run 3d:dev` and `npm run 3d:build`. The copied files are git-ignored.
import { cp, mkdir } from 'node:fs/promises';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const from = join(ROOT, 'node_modules/three/examples/jsm/libs/draco/gltf');
const to = join(ROOT, '3d-lab/public/draco');
await mkdir(to, { recursive: true });
for (const file of ['draco_decoder.js', 'draco_decoder.wasm', 'draco_wasm_wrapper.js']) {
  await cp(join(from, file), join(to, file));
}
