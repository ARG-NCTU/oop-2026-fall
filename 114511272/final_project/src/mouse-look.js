const TAU = Math.PI * 2;
export function normalizeYaw(angle) {
  return ((angle + Math.PI) % TAU + TAU) % TAU - Math.PI;
}

/** Apply relative mouse motion independently of mouse buttons. */
export function applyMouseLook(player, event, { active = true, sensitivity = 4 } = {}) {
  if (!active || !player) return false;
  const dx = Number(event.movementX) || 0;
  const dy = Number(event.movementY) || 0;
  if (!Number.isFinite(dx) || !Number.isFinite(dy)) return false;
  const speed = .00055 * Math.max(1, Math.min(10, Number(sensitivity) || 4)) * (player.aiming ? .65 : 1);
  player.yaw = normalizeYaw(player.yaw - dx * speed);
  player.pitch = Math.max(-1.35, Math.min(1.35, player.pitch - dy * speed));
  return dx !== 0 || dy !== 0;
}

/** Keep relative input and window-coordinate input on separate baselines. */
export class MouseLookTracker {
  constructor() { this.reset(); }
  reset() { this.mode = null; this.previous = null; this.skipLockedSample = true; }

  sample(event, { active = true, locked = false } = {}) {
    if (!active) { this.reset(); return null; }
    const mode = locked ? 'locked' : 'window';
    if (this.mode !== mode) { this.reset(); this.mode = mode; }
    if (locked) {
      // The first event after capture may be the browser centering the cursor.
      if (this.skipLockedSample) { this.skipLockedSample = false; return null; }
      const dx = Number(event.movementX), dy = Number(event.movementY);
      if (!Number.isFinite(dx) || !Number.isFinite(dy)) return null;
      // Reject cursor-warps, without scaling or clipping normal fast flicks.
      if (Math.abs(dx) > 8192 || Math.abs(dy) > 8192) return null;
      return { movementX: dx, movementY: dy };
    }
    const x = Number(event.clientX), y = Number(event.clientY);
    if (!Number.isFinite(x) || !Number.isFinite(y)) { this.previous = null; return null; }
    const previous = this.previous;
    this.previous = { x, y };
    if (!previous) return null;
    return { movementX: x - previous.x, movementY: y - previous.y };
  }
}

/** Use raw input if supported; do not retry permission failures. */
export async function requestMouseCapture(target) {
  try { await target.requestPointerLock({ unadjustedMovement: true }); }
  catch (error) {
    if (error?.name !== 'NotSupportedError') throw error;
    await target.requestPointerLock();
  }
}
