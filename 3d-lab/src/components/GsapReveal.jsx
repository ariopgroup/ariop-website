// GSAP (free "standard no-charge" licence, all plugins included) with the official React hook.
// Use for scroll-linked timelines. Always skip motion when the visitor prefers reduced motion.
import { useRef } from 'react';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { useGSAP } from '@gsap/react';
import { prefersReducedMotion } from '../brand.js';

gsap.registerPlugin(useGSAP, ScrollTrigger);

export default function GsapReveal({ children }) {
  const scope = useRef();
  useGSAP(() => {
    if (prefersReducedMotion()) return;
    gsap.from('[data-reveal]', {
      y: 24, opacity: 0, duration: 0.7, ease: 'power2.out', stagger: 0.12,
      scrollTrigger: { trigger: scope.current, start: 'top 80%' },
    });
  }, { scope });
  return <div ref={scope}>{children}</div>;
}
