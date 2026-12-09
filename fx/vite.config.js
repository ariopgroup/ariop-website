// Builds the Glow effects for the live site into /assets/fx/ (committed, because GitHub Pages serves files as they are).
//   npm run fx:build
// The pages stay plain HTML from tools/build_site.py; this script only adds motion, shaders and 3D on top.
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import { fileURLToPath } from 'node:url';

const here = (p) => fileURLToPath(new URL(p, import.meta.url));

export default defineConfig({
  base: '/assets/fx/',
  plugins: [react()],
  publicDir: false,
  build: {
    outDir: here('../assets/fx'),
    emptyOutDir: true,
    assetsInlineLimit: 0,
    chunkSizeWarningLimit: 2500,
    modulePreload: { polyfill: false },
    rollupOptions: {
      input: here('src/main.js'),
      output: { entryFileNames: 'ariop-fx.js', chunkFileNames: '[name]-[hash].js', assetFileNames: '[name]-[hash][extname]' },
    },
  },
});
