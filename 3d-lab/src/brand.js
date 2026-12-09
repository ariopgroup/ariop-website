// Brand tokens for 3D, shader and motion work. Copied from DESIGN.md / styles.css;
// those files win if they ever differ. Never add colours that are not listed here.
export const brand = {
  indigo: '#23277A',
  indigoDark: '#1A1D5E',
  coral: '#FF6A4D',
  coralText: '#C24127', // coral for text on light backgrounds (WCAG AA)
  ink: '#1A1C3D',
  night: '#1A1C3D',
  muted: '#5D6080',
  background: '#FBFAF7',
  surface: '#FFFFFF',
  line: '#E4E2DC',
  peach: '#FFF1EC',
  tagSurface: '#ECEDF8',
  // Glow look (9 Dec 2026): page background and light-only colours
  glowBackground: '#05061A',
  glowBlue: '#4D8DFF',
  glowViolet: '#9B5CFF',
  glowCyan: '#5FE3FF',
};

// Official logo files. Import them, never redraw or recolour them.
// Never use any ariop-logo-standard* file.
export { default as logoUrl } from '../../assets/ariop-logo.svg?url';
export { default as logoWhiteUrl } from '../../assets/ariop-logo-white.svg?url';

// True when the visitor asked for less motion. Every effect must honour it.
export const prefersReducedMotion = () =>
  typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
