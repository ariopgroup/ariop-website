// Blender models: File > Export > glTF 2.0, format "glTF Binary (.glb)", +Y up, apply modifiers,
// Draco compression on for big meshes. Save into 3d-lab/public/models/.
// The Draco decoder is served from our own site (./draco/), copied by tools/copy-draco.mjs,
// so loading never touches Google's CDN.
import { Canvas } from '@react-three/fiber';
import { Center, OrbitControls, useGLTF } from '@react-three/drei';
import { Suspense } from 'react';

const DRACO_PATH = './draco/';

function Model({ url }) {
  const { scene } = useGLTF(url, DRACO_PATH);
  return <Center><primitive object={scene} /></Center>;
}

export default function BlenderModel({ url, label = '3D model' }) {
  if (!url) {
    return (
      <p className="lab-note">
        No Blender model yet. Export a <code>.glb</code> into <code>3d-lab/public/models/</code>
        and pass <code>url="./models/name.glb"</code>.
      </p>
    );
  }
  return (
    <Canvas camera={{ position: [0, 1, 4], fov: 40 }} dpr={[1, 2]} aria-label={label}>
      <ambientLight intensity={0.7} />
      <directionalLight position={[3, 5, 4]} intensity={1.5} />
      <Suspense fallback={null}><Model url={url} /></Suspense>
      <OrbitControls enableZoom={false} enablePan={false} />
    </Canvas>
  );
}
