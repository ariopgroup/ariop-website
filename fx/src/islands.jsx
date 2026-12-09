// WebGL effects, mounted into the page's data-fx placeholders. Loaded only when WebGL works.
// Colours come from DESIGN.md. Logo shapes come from the official SVG files and are never redrawn.
import { Component, Suspense, useMemo, useRef, useSyncExternalStore } from 'react';
import { createRoot } from 'react-dom/client';
import { Canvas, useFrame } from '@react-three/fiber';
import { View, PerspectiveCamera, Float, Environment, Lightformer, RoundedBox, ContactShadows } from '@react-three/drei';
import { SVGLoader } from 'three/examples/jsm/loaders/SVGLoader.js';
import * as THREE from 'three';
import { ShaderGradientCanvas, ShaderGradient } from '@shadergradient/react';
import { LiquidMetal } from '@paper-design/shaders-react';
import { fx } from './store.js';
import logoRaw from '../../assets/ariop-logo.svg?raw';
import iconUrl from '../../assets/ariop-icon.svg?url';

const C = { indigo: '#23277A', coral: '#FF6A4D', night: '#05061A', blue: '#4D8DFF', violet: '#9B5CFF', electric: '#2F6BFF', white: '#FFFFFF', soft: '#C9CBEF' };
const useMoving = () => useSyncExternalStore(fx.subscribe, () => fx.get().moving);
const small = () => window.matchMedia('(max-width: 640px)').matches;

class Safe extends Component {
  state = { broken: false };
  static getDerivedStateFromError() { return { broken: true }; }
  componentDidCatch() {}
  render() { return this.state.broken ? (this.props.fallback ?? null) : this.props.children; }
}

/* ---------- moving background (ShaderGradient) ---------- */
function GradientBg() {
  const moving = useMoving();
  return (
    <ShaderGradientCanvas style={{ position: 'absolute', inset: 0 }} pixelDensity={small() ? 0.8 : 1} fov={45} pointerEvents="none" lazyLoad={false}>
      <ShaderGradient control="props" type="waterPlane" animate={moving ? 'on' : 'off'} uTime={2} uSpeed={0.12} uStrength={2.4}
        uDensity={1.3} uFrequency={5.5} uAmplitude={0} positionX={0} positionY={0.9} positionZ={0} rotationX={50} rotationY={0} rotationZ={-60}
        color1={C.electric} color2={C.night} color3="#8B3DFF" reflection={0.1} lightType="3d" brightness={1.1} grain="off"
        cAzimuthAngle={180} cPolarAngle={80} cDistance={2.8} cameraZoom={9.1} />
    </ShaderGradientCanvas>
  );
}

/* ---------- the Ascent "A", extruded from the official logo file ---------- */
function useOfficialA() {
  return useMemo(() => {
    const paths = new SVGLoader().parse(logoRaw).paths.slice(0, 2); // the icon: Indigo A + Coral triangle
    const parts = paths.map((p, i) => ({
      geo: new THREE.ExtrudeGeometry(SVGLoader.createShapes(p), { depth: i === 0 ? 16 : 22, bevelEnabled: true, bevelThickness: 2.2, bevelSize: 1.4, bevelSegments: 8, curveSegments: 6 }),
      color: p.userData.style.fill,
    }));
    const box = new THREE.Box3();
    parts.forEach(({ geo }) => { geo.computeBoundingBox(); box.union(geo.boundingBox); });
    const c = box.getCenter(new THREE.Vector3());
    parts.forEach(({ geo }) => geo.translate(-c.x, -c.y, -8));
    const size = box.getSize(new THREE.Vector3());
    return { parts, scale: 2.6 / Math.max(size.x, size.y) };
  }, []);
}
function GlowRim() {
  return <><pointLight position={[-2, 2, -2]} intensity={14} color={C.blue} /><pointLight position={[2.5, -1, 1]} intensity={6} color={C.violet} /></>;
}
function AscentA() {
  const moving = useMoving();
  const { parts, scale } = useOfficialA();
  const ref = useRef();
  useFrame((state, dt) => {
    if (!ref.current) return;
    const t = state.clock.elapsedTime;
    const ty = moving ? Math.sin(t * 0.45) * 0.55 + state.pointer.x * 0.35 : -0.42;
    const tx = moving ? -state.pointer.y * 0.18 + 0.08 : 0.1;
    ref.current.rotation.y = THREE.MathUtils.damp(ref.current.rotation.y, ty, 3, dt);
    ref.current.rotation.x = THREE.MathUtils.damp(ref.current.rotation.x, tx, 3, dt);
  });
  return (
    <Float enabled={moving} speed={1.4} rotationIntensity={0.15} floatIntensity={0.6}>
      <group ref={ref} scale={[scale, -scale, scale]}>
        {parts.map(({ geo, color }, i) => (
          <mesh key={i} geometry={geo}>
            <meshPhysicalMaterial color={color} metalness={0.25} roughness={i ? 0.4 : 0.22} clearcoat={i ? 0.25 : 1} clearcoatRoughness={0.08} envMapIntensity={i ? 0.45 : 0.9} />
          </mesh>
        ))}
      </group>
    </Float>
  );
}
function AscentScene() {
  return (
    <Canvas dpr={[1, 1.75]} camera={{ position: [0, 0, 6], fov: 32 }} gl={{ antialias: true, alpha: true }}>
      <ambientLight intensity={0.5} />
      <directionalLight position={[3, 4, 5]} intensity={1.1} />
      <GlowRim />
      <Suspense fallback={null}>
        <AscentA />
        <Environment resolution={256}>
          {/* studio light built in code: nothing is downloaded */}
          <Lightformer form="rect" intensity={1.6} position={[0, 4, 3]} scale={[8, 2, 1]} />
          <Lightformer form="rect" intensity={1.2} color={C.coral} position={[-5, 0, 2]} rotation-y={Math.PI / 2} scale={[6, 3, 1]} />
          <Lightformer form="rect" intensity={2} color="#9EA3FF" position={[5, -1, 2]} rotation-y={-Math.PI / 2} scale={[6, 3, 1]} />
          <Lightformer form="circle" intensity={0.8} position={[0, -4, 4]} scale={3} />
        </Environment>
      </Suspense>
      <ContactShadows position={[0, -1.75, 0]} opacity={0.35} scale={6} blur={2.6} far={3} color="#000" />
    </Canvas>
  );
}

/* ---------- one small object per division (stand-ins for Blender models) ---------- */
function Spin({ children, speed = 0.4, tilt = 0.25, sway = 0 }) {
  const moving = useMoving();
  const ref = useRef();
  useFrame((s, dt) => {
    if (!ref.current || !moving) return;
    if (sway) ref.current.rotation.y = -0.35 + Math.sin(s.clock.elapsedTime * speed * 2) * sway;
    else ref.current.rotation.y += dt * speed;
  });
  return <group ref={ref} rotation={[tilt, sway ? -0.35 : -0.5, 0]}>{children}</group>;
}
const mat = (color, extra = {}) => <meshStandardMaterial color={color} roughness={0.35} metalness={0.15} {...extra} />;
const TRI = (() => {
  const sh = new THREE.Shape(); sh.moveTo(-0.3, -0.38); sh.lineTo(0.42, 0); sh.lineTo(-0.3, 0.38); sh.closePath();
  return new THREE.ExtrudeGeometry(sh, { depth: 0.14, bevelEnabled: true, bevelThickness: 0.03, bevelSize: 0.03, bevelSegments: 3 });
})();
function Bars() {
  const moving = useMoving();
  const hs = [0.55, 0.95, 0.75, 1.3, 1.8];
  const refs = useRef([]);
  useFrame(({ clock }) => refs.current.forEach((m, i) => {
    if (!m) return;
    const k = moving ? 0.85 + Math.sin(clock.elapsedTime * 1.2 + i * 0.8) * 0.15 : 1;
    m.scale.y = k; m.position.y = -0.9 + (hs[i] * k) / 2;
  }));
  return <Spin speed={0.3}>{hs.map((h, i) => (
    <RoundedBox key={i} ref={(el) => (refs.current[i] = el)} args={[0.3, h, 0.3]} radius={0.05} position={[-0.8 + i * 0.4, -0.9 + h / 2, 0]}>{mat(i === 4 ? C.coral : C.indigo)}</RoundedBox>
  ))}</Spin>;
}
function Knot() {
  return <Spin speed={0.5} tilt={0.4}>
    <mesh><torusKnotGeometry args={[0.62, 0.2, 180, 28]} />{mat(C.indigo, { metalness: 0.4, roughness: 0.25 })}</mesh>
    <mesh position={[0.95, 0.55, 0.2]}><sphereGeometry args={[0.14, 32, 32]} />{mat(C.coral)}</mesh>
  </Spin>;
}
function Sheets() {
  return <Spin speed={0.5} tilt={0.12} sway={0.6}>{[0, 1, 2].map((i) => (
    <group key={i} position={[(i - 1) * 0.18, (i - 1) * -0.05, i * 0.12]} rotation={[0, 0, (1 - i) * 0.14]}>
      <RoundedBox args={[1.2, 1.6, 0.04]} radius={0.02}>{mat(C.white, { roughness: 0.6 })}</RoundedBox>
      {i === 2 && <>
        <mesh position={[0, 0.62, 0.025]}><boxGeometry args={[1.2, 0.26, 0.01]} />{mat(C.indigo)}</mesh>
        {[0, 1, 2, 3].map((r) => (
          <group key={r} position={[0, 0.2 - r * 0.28, 0.025]}>
            <mesh position={[-0.38, 0, 0]}><boxGeometry args={[0.12, 0.12, 0.01]} />{mat(r === 0 ? C.coral : C.soft)}</mesh>
            <mesh position={[0.1, 0, 0]}><boxGeometry args={[0.7, 0.05, 0.01]} />{mat(C.soft)}</mesh>
          </group>
        ))}
      </>}
    </group>
  ))}</Spin>;
}
function Play() {
  return <Spin speed={0.6} tilt={0.1} sway={0.55}>
    <mesh rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[1, 1, 0.22, 64]} />{mat(C.indigo, { metalness: 0.3 })}</mesh>
    <mesh geometry={TRI} position={[0.04, 0, 0.1]}>{mat(C.coral)}</mesh>
  </Spin>;
}
function Parcel() {
  return <Spin speed={0.35} tilt={0.35}>
    <RoundedBox args={[1.5, 1, 1.1]} radius={0.06}>{mat(C.indigo)}</RoundedBox>
    <mesh position={[0, 0.505, 0]}><boxGeometry args={[0.28, 0.02, 1.12]} />{mat(C.coral)}</mesh>
    <mesh position={[0, 0, 0.555]}><boxGeometry args={[0.28, 1.0, 0.02]} />{mat(C.coral)}</mesh>
  </Spin>;
}
const OBJECTS = { bars: Bars, knot: Knot, sheets: Sheets, play: Play, parcel: Parcel };

function Badges({ items }) {
  return (
    <Canvas className="fx-views" eventSource={document.body} dpr={[1, 1.5]} gl={{ alpha: true, antialias: true }}>
      {items.map(({ el, Obj }, i) => (
        <View key={i} track={{ current: el }}>
          <PerspectiveCamera makeDefault position={[0, 0, 5.6]} fov={36} />
          <ambientLight intensity={0.9} />
          <directionalLight position={[2, 3, 4]} intensity={2.2} />
          <directionalLight position={[-3, -1, 2]} intensity={0.8} color={C.coral} />
          <GlowRim />
          <Obj />
        </View>
      ))}
      <View.Port />
    </Canvas>
  );
}

/* ---------- silver liquid metal "A" (Paper shaders): a decorative effect, not the logo ---------- */
function Metal() {
  const moving = useMoving();
  return <LiquidMetal image={iconUrl} colorBack="#00000000" colorTint="#FFFFFF" speed={moving ? 0.6 : 0} frame={4000}
    repetition={2} softness={0.12} shiftRed={0.08} shiftBlue={0.12} distortion={0.08} contour={0.45} angle={70}
    scale={0.7} fit="contain" style={{ width: '100%', height: '100%' }} />;
}

export function mount() {
  const fallbackA = <img className="flat-a" src={iconUrl} alt="" width="280" height="280" />;
  document.querySelectorAll('[data-fx="gradient"]').forEach((el) => createRoot(el).render(<Safe><GradientBg /></Safe>));
  document.querySelectorAll('[data-fx="ascent"]').forEach((el) => createRoot(el).render(<Safe fallback={fallbackA}><AscentScene /></Safe>));
  document.querySelectorAll('[data-fx="metal"]').forEach((el) => createRoot(el).render(<Safe><Metal /></Safe>));
  const items = [...document.querySelectorAll('[data-fx="obj"]')].map((el) => ({ el, Obj: OBJECTS[el.dataset.obj] })).filter((x) => x.Obj);
  if (items.length) {
    const host = document.createElement('div');
    document.body.appendChild(host);
    createRoot(host).render(<Safe><Badges items={items} /></Safe>);
  }
  document.documentElement.classList.add('fx-on');
}
