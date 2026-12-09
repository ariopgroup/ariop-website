// ShaderGradient (@shadergradient/react, MIT). Locked to brand colours.
// lightType "3d" uses plain lights; "env" would download HDR files from another site.
import { ShaderGradientCanvas, ShaderGradient } from '@shadergradient/react';
import { brand, prefersReducedMotion } from '../brand.js';

export default function BrandGradient() {
  return (
    <ShaderGradientCanvas style={{ position: 'absolute', inset: 0 }} pixelDensity={1} pointerEvents="none" lazyLoad>
      <ShaderGradient
        type="waterPlane"
        animate={prefersReducedMotion() ? 'off' : 'on'}
        uSpeed={0.15}
        uStrength={2.2}
        uDensity={1.2}
        color1={brand.indigo}
        color2={brand.indigoDark}
        color3={brand.coral}
        lightType="3d"
        brightness={0.8}
        grain="off"
        cDistance={3.6}
        cPolarAngle={90}
        cAzimuthAngle={180}
        rotationZ={50}
      />
    </ShaderGradientCanvas>
  );
}
