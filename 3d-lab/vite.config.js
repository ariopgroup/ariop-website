// Vite setup for the 3D lab. It is separate from the live site: the live pages are
// still plain HTML from tools/build_site.py and do not load anything built here.
//
//   npm run 3d:dev     -> local preview at http://localhost:5173
//   npm run 3d:build   -> production bundle in 3d-lab/dist/ (git-ignored)
//   npm run 3d:check   -> builds, opens the bundle in Chromium, fails on any third-party request
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import { fileURLToPath } from 'node:url';

export default defineConfig({
  root: fileURLToPath(new URL('.', import.meta.url)),
  base: './',
  plugins: [react()],
  server: { port: 5173, fs: { allow: ['..'] } },
  build: {
    outDir: 'dist',
    emptyOutDir: true,
    assetsInlineLimit: 0,
    chunkSizeWarningLimit: 2500,
  },
});
