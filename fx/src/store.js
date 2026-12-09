// Tiny shared state: is motion allowed right now?
const listeners = new Set();
let state = { reduced: false, paused: false, moving: true };
export const fx = {
  get: () => state,
  set(patch) {
    state = { ...state, ...patch };
    state.moving = !state.reduced && !state.paused;
    listeners.forEach((fn) => fn(state));
  },
  subscribe(fn) { listeners.add(fn); return () => listeners.delete(fn); },
};
