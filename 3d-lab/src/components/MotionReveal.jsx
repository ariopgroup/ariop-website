// Motion (the library formerly called Framer Motion; same team, MIT, import from "motion/react").
// Use for small UI transitions: hover, enter/exit, layout. GSAP is better for long scroll timelines.
import { motion, useReducedMotion } from 'motion/react';

export default function MotionReveal({ children, delay = 0 }) {
  const reduce = useReducedMotion();
  return (
    <motion.div
      initial={reduce ? false : { opacity: 0, y: 16 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true, amount: 0.4 }}
      transition={{ duration: 0.5, ease: 'easeOut', delay }}
    >
      {children}
    </motion.div>
  );
}
