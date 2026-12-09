// Spline (spline.design): design the scene in the Spline app, then Export > Code > download
// the .splinecode file and save it in 3d-lab/public/spline/. Load it from our own site;
// never link to prod.spline.design, because the privacy notice promises no third-party requests.
// Run `npm run 3d:check` after adding a scene: the Spline runtime can also try to reach
// cdn.spline.design (for example for fonts or physics) and the check will catch that.
import { lazy, Suspense } from 'react';

const Spline = lazy(() => import('@splinetool/react-spline'));

export default function SplineScene({ scene, label = '3D scene' }) {
  if (!scene) {
    return (
      <p className="lab-note">
        No Spline scene yet. Export one as <code>.splinecode</code> into <code>3d-lab/public/spline/</code>
        and pass <code>scene="./spline/name.splinecode"</code>.
      </p>
    );
  }
  return (
    <Suspense fallback={<p className="lab-note">Loading scene…</p>}>
      <Spline scene={scene} aria-label={label} />
    </Suspense>
  );
}
