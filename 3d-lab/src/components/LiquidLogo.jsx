// Liquid Logo by Paper (paper.design). Paper's Liquid Logo effect ships as the LiquidMetal
// shader in @paper-design/shaders-react (Apache-2.0). It takes the OFFICIAL logo file as a
// mask and renders a liquid-metal surface inside its shape: the logo itself is not redrawn.
// Rules: only assets/ariop-logo*.svg or the icon files from the brand pack; never any
// ariop-logo-standard* file; keep the static logo for screen readers and reduced motion.
import { LiquidMetal } from '@paper-design/shaders-react';
import { brand, logoUrl, prefersReducedMotion } from '../brand.js';

export default function LiquidLogo({ src = logoUrl, width = 360, height = 140 }) {
  if (prefersReducedMotion()) {
    return <img src={src} alt="Ariop" width={width} />;
  }
  return (
    <div role="img" aria-label="Ariop" style={{ width, height }}>
      <LiquidMetal
        image={src}
        colorBack="#00000000"
        colorTint={brand.coral}
        repetition={4}
        softness={0.4}
        distortion={0.08}
        contour={0.4}
        shape="none"
        speed={0.6}
        fit="contain"
        style={{ width: '100%', height: '100%' }}
      />
    </div>
  );
}
