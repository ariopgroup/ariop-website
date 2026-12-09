// Liquid glass (liquid-glass-react, MIT). Refraction is fullest in Chromium; Safari and Firefox
// show a softer blur. Keep text on glass at WCAG AA contrast and never put body copy on it.
import LiquidGlass from 'liquid-glass-react';

export default function GlassPanel({ children, overLight = false }) {
  return (
    <LiquidGlass
      displacementScale={48}
      blurAmount={0.08}
      saturation={130}
      aberrationIntensity={1.5}
      elasticity={0.15}
      cornerRadius={16}
      padding="18px 28px"
      overLight={overLight}
      // The library centres itself on top/left with translate(-50%, -50%), so place it at the
      // centre of a position: relative parent.
      style={{ position: 'absolute', top: '50%', left: '50%' }}
    >
      {children}
    </LiquidGlass>
  );
}
