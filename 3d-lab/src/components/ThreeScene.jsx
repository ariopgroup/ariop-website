// Three.js + React Three Fiber + Drei.
// A neutral sample scene in brand colours. No Drei <Environment preset>: presets download
// HDR files from a third-party CDN. Use lights, or self-host an .hdr and pass files="/...".
import { Canvas, useFrame } from '@react-three/fiber';
import { Float, ContactShadows, OrbitControls, RoundedBox } from '@react-three/drei';
import { useRef } from 'react';
import { brand, prefersReducedMotion } from '../brand.js';

function Spinner({ children, speed = 0.25 }) {
  const ref = useRef();
  const still = prefersReducedMotion();
  useFrame((_, delta) => { if (!still && ref.current) ref.current.rotation.y += delta * speed; });
  return <group ref={ref}>{children}</group>;
}

export default function ThreeScene() {
  const still = prefersReducedMotion();
  return (
    <Canvas camera={{ position: [0, 1.2, 5], fov: 40 }} dpr={[1, 2]} aria-label="3D sample scene">
      <ambientLight intensity={0.6} />
      <directionalLight position={[3, 5, 4]} intensity={1.6} />
      <Float enabled={!still} speed={1.4} rotationIntensity={0.4} floatIntensity={0.6}>
        <Spinner>
          <RoundedBox args={[1.4, 1.4, 1.4]} radius={0.18} smoothness={4}>
            <meshStandardMaterial color={brand.indigo} roughness={0.35} metalness={0.1} />
          </RoundedBox>
          <mesh position={[1.3, 0.6, 0.4]}>
            <sphereGeometry args={[0.32, 48, 48]} />
            <meshStandardMaterial color={brand.coral} roughness={0.3} />
          </mesh>
        </Spinner>
      </Float>
      <ContactShadows position={[0, -1.3, 0]} opacity={0.35} blur={2.4} far={3} color={brand.ink} />
      <OrbitControls enableZoom={false} enablePan={false} />
    </Canvas>
  );
}
