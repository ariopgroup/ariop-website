// The 3D lab: one card per tool so each can be tried in isolation.
// Nothing here is linked from or loaded by the live website.
import ThreeScene from './components/ThreeScene.jsx';
import GsapReveal from './components/GsapReveal.jsx';
import MotionReveal from './components/MotionReveal.jsx';
import SplineScene from './components/SplineScene.jsx';
import BlenderModel from './components/BlenderModel.jsx';
import GlassPanel from './components/GlassPanel.jsx';
import BrandGradient from './components/BrandGradient.jsx';
import LiquidLogo from './components/LiquidLogo.jsx';
import { logoWhiteUrl } from './brand.js';

function Card({ title, tools, children, dark = false }) {
  return (
    <section className="lab-card" aria-label={title}>
      <header>
        <h2>{title}</h2>
        <p>{tools}</p>
      </header>
      <div className={`lab-stage${dark ? ' is-dark' : ''}`}>{children}</div>
    </section>
  );
}

export default function App() {
  return (
    <main className="lab">
      <p className="eyebrow">Internal sandbox</p>
      <h1>Ariop 3D lab</h1>
      <p className="lab-intro">
        Each card tries one tool in brand colours. Use it to explore ideas before anything is proposed for
        ariop.co.uk. Nothing here is on the live website.
      </p>

      <GsapReveal>
        <div className="lab-grid">
          <div data-reveal>
            <Card title="3D scene" tools="Three.js · React Three Fiber · Drei">
              <ThreeScene />
            </Card>
          </div>
          <div data-reveal>
            <Card title="Brand gradient" tools="ShaderGradient" dark>
              <BrandGradient />
            </Card>
          </div>
          <div data-reveal>
            <Card title="Liquid logo" tools="Paper Liquid Logo (LiquidMetal shader), official wordmark">
              <LiquidLogo />
            </Card>
          </div>
          <div data-reveal>
            <Card title="Liquid glass" tools="liquid-glass-react" dark>
              <GlassPanel>
                <img src={logoWhiteUrl} alt="Ariop" width="160" style={{ display: 'block' }} />
              </GlassPanel>
            </Card>
          </div>
          <div data-reveal>
            <Card title="Spline scene" tools="Spline (exported .splinecode, self-hosted)">
              <SplineScene />
            </Card>
          </div>
          <div data-reveal>
            <Card title="Blender model" tools="Blender (.glb export) · Drei useGLTF">
              <BlenderModel />
            </Card>
          </div>
        </div>
      </GsapReveal>

      <MotionReveal>
        <p className="lab-intro" style={{ marginTop: 40 }}>
          Scroll reveals above use GSAP with ScrollTrigger; this line uses Motion. Both switch off when the
          visitor asks for reduced motion.
        </p>
      </MotionReveal>
    </main>
  );
}
