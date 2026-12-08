/**
 * Camera Move Library
 * Reusable GSAP-driven camera moves for Three.js compositions
 * Each move is a function that returns a GSAP timeline configured for hf-seek driving
 *
 * Usage in shot composition:
 *   import { createCreepPush, createSlide, createPull, createOrbitFrozen } from 'assets/camera-moves';
 *
 *   const move = createCreepPush(camera, { duration: 25, startZ: 4.8, endZ: 3.2 });
 *   // Drive via hf-seek: move.progress(localTime / move.duration())
 */

// ============================================================
// CREEP_PUSH — Slow discovery push-in
// Purpose: Growing attention to an object/person
// ============================================================
export function createCreepPush(camera, options = {}) {
  const opts = {
    duration: options.duration || 20,
    startPosition: options.startPosition || new THREE.Vector3(0, 1.6, 4.8),
    endPosition: options.endPosition || new THREE.Vector3(0, 1.6, 3.2),
    startTarget: options.startTarget || new THREE.Vector3(0, 1.2, 0),
    endTarget: options.endTarget || new THREE.Vector3(0, 1.2, 0),
    ease: options.ease || 'sine.inOut',
    verticalDrift: options.verticalDrift || 0.02,
    horizontalDrift: options.horizontalDrift || 0.01
  };

  camera.position.copy(opts.startPosition);
  camera.lookAt(opts.startTarget);

  const timeline = gsap.timeline({ paused: true });
  timeline.to(camera.position, {
    x: opts.endPosition.x,
    y: opts.endPosition.y,
    z: opts.endPosition.z,
    duration: opts.duration,
    ease: opts.ease,
    onUpdate: () => {
      // Add subtle organic drift
      const progress = timeline.progress();
      camera.position.y += Math.sin(progress * Math.PI * 4) * opts.verticalDrift;
      camera.position.x += Math.sin(progress * Math.PI * 3) * opts.horizontalDrift;
    }
  }, 0);

  // Target animation
  if (opts.startTarget !== opts.endTarget) {
    timeline.to({}, {
      duration: opts.duration,
      ease: opts.ease,
      onUpdate: () => {
        const p = timeline.progress();
        const target = new THREE.Vector3().lerpVectors(opts.startTarget, opts.endTarget, p);
        // Add micro-drift to target
        target.y += Math.sin(p * Math.PI * 2) * 0.01;
        camera.lookAt(target);
      }
    }, 0);
  } else {
    timeline.to({}, {
      duration: opts.duration,
      onUpdate: () => {
        camera.lookAt(opts.startTarget);
      }
    }, 0);
  }

  timeline._cameraMove = {
    type: 'CREEP_PUSH',
    duration: opts.duration,
    getProgress: () => timeline.progress(),
    setProgress: (p) => timeline.progress(p)
  };

  return timeline;
}

// ============================================================
// SLIDE / MACRO_SLIDE — Parallax reveal across subject
// Purpose: Reveal detail through parallax or move across an artifact
// ============================================================
export function createSlide(camera, options = {}) {
  const opts = {
    duration: options.duration || 10,
    startX: options.startX !== undefined ? options.startX : -2.5,
    endX: options.endX !== undefined ? options.endX : 2.5,
    y: options.y || 1.6,
    z: options.z || 4.0,
    targetXFactor: options.targetXFactor || 0.3, // Target follows camera X * factor
    targetY: options.targetY || 1.2,
    targetZ: options.targetZ || 0,
    ease: options.ease || 'sine.inOut'
  };

  camera.position.set(opts.startX, opts.y, opts.z);
  camera.lookAt(opts.startX * opts.targetXFactor, opts.targetY, opts.targetZ);

  const timeline = gsap.timeline({ paused: true });
  timeline.to(camera.position, {
    x: opts.endX,
    duration: opts.duration,
    ease: opts.ease,
    onUpdate: () => {
      const targetX = camera.position.x * opts.targetXFactor;
      camera.lookAt(targetX, opts.targetY, opts.targetZ);
    }
  }, 0);

  timeline._cameraMove = {
    type: 'SLIDE',
    duration: opts.duration,
    getProgress: () => timeline.progress(),
    setProgress: (p) => timeline.progress(p)
  };

  return timeline;
}

// ============================================================
// PULL — Reveal context/isolation/consequence
// Purpose: Pull back to show environment or isolation
// ============================================================
export function createPull(camera, options = {}) {
  const opts = {
    duration: options.duration || 15,
    startPosition: options.startPosition || new THREE.Vector3(0, 1.5, 2.8),
    endPosition: options.endPosition || new THREE.Vector3(0, 2.2, 6.5),
    startTarget: options.startTarget || new THREE.Vector3(0, 1.2, 0),
    endTarget: options.endTarget || new THREE.Vector3(0, 1.0, 0),
    ease: options.ease || 'power2.out'
  };

  camera.position.copy(opts.startPosition);
  camera.lookAt(opts.startTarget);

  const timeline = gsap.timeline({ paused: true });
  timeline.to(camera.position, {
    x: opts.endPosition.x,
    y: opts.endPosition.y,
    z: opts.endPosition.z,
    duration: opts.duration,
    ease: opts.ease
  }, 0);

  timeline.to({}, {
    duration: opts.duration,
    ease: opts.ease,
    onUpdate: () => {
      const p = timeline.progress();
      const target = new THREE.Vector3().lerpVectors(opts.startTarget, opts.endTarget, p);
      camera.lookAt(target);
    }
  }, 0);

  timeline._cameraMove = {
    type: 'PULL',
    duration: opts.duration,
    getProgress: () => timeline.progress(),
    setProgress: (p) => timeline.progress(p)
  };

  return timeline;
}

// ============================================================
// CRANE_TOPDOWN — Reveal spatial order / figure-to-place relationship
// ============================================================
export function createCraneTopdown(camera, options = {}) {
  const opts = {
    duration: options.duration || 12,
    startHeight: options.startHeight || 3,
    endHeight: options.endHeight || 8,
    center: options.center || new THREE.Vector3(0, 0, 0),
    orbitAngle: options.orbitAngle || Math.PI * 0.25,
    ease: options.ease || 'power2.inOut'
  };

  const startPos = new THREE.Vector3(
    Math.sin(-opts.orbitAngle) * 3,
    opts.startHeight,
    Math.cos(-opts.orbitAngle) * 3
  );
  camera.position.copy(startPos);
  camera.lookAt(opts.center);

  const timeline = gsap.timeline({ paused: true });
  timeline.to(camera.position, {
    x: Math.sin(opts.orbitAngle) * 4,
    y: opts.endHeight,
    z: Math.cos(opts.orbitAngle) * 4,
    duration: opts.duration,
    ease: opts.ease,
    onUpdate: () => {
      camera.lookAt(opts.center);
    }
  }, 0);

  timeline._cameraMove = {
    type: 'CRANE_TOPDOWN',
    duration: opts.duration,
    getProgress: () => timeline.progress(),
    setProgress: (p) => timeline.progress(p)
  };

  return timeline;
}

// ============================================================
// ORBIT_FROZEN — Inspect held moment without exaggerated acting
// ============================================================
export function createOrbitFrozen(camera, options = {}) {
  const opts = {
    duration: options.duration || 20,
    radius: options.radius || 4.0,
    height: options.height || 1.6,
    center: options.center || new THREE.Vector3(0, 1.2, 0),
    startAngle: options.startAngle || -Math.PI * 0.3,
    endAngle: options.endAngle || Math.PI * 0.3,
    verticalBob: options.verticalBob || 0.1,
    ease: options.ease || 'sine.inOut'
  };

  camera.position.set(
    Math.sin(opts.startAngle) * opts.radius,
    opts.height,
    Math.cos(opts.startAngle) * opts.radius
  );
  camera.lookAt(opts.center);

  const timeline = gsap.timeline({ paused: true });
  timeline.to({}, {
    duration: opts.duration,
    ease: opts.ease,
    onUpdate: () => {
      const p = timeline.progress();
      const angle = THREE.MathUtils.lerp(opts.startAngle, opts.endAngle, p);
      camera.position.x = Math.sin(angle) * opts.radius;
      camera.position.z = Math.cos(angle) * opts.radius;
      camera.position.y = opts.height + Math.sin(p * Math.PI) * opts.verticalBob;
      camera.lookAt(opts.center);
    }
  }, 0);

  timeline._cameraMove = {
    type: 'ORBIT_FROZEN',
    duration: opts.duration,
    getProgress: () => timeline.progress(),
    setProgress: (p) => timeline.progress(p)
  };

  return timeline;
}

// ============================================================
// FLY_THROUGH — Link locations, exterior to interior
// ============================================================
export function createFlyThrough(camera, options = {}) {
  const opts = {
    duration: options.duration || 15,
    path: options.path || [
      { x: -10, y: 3, z: 10 },
      { x: -2, y: 2, z: 2 },
      { x: 0, y: 1.6, z: 0 }
    ],
    targets: options.targets || [
      { x: 0, y: 0, z: 0 },
      { x: 0, y: 1, z: 0 },
      { x: 0, y: 1.2, z: 0 }
    ],
    ease: options.ease || 'power1.inOut'
  };

  camera.position.copy(opts.path[0]);
  camera.lookAt(opts.targets[0]);

  const timeline = gsap.timeline({ paused: true });

  // Position along path
  opts.path.forEach((point, i) => {
    if (i === 0) return;
    const prevPoint = opts.path[i - 1];
    const segmentDuration = opts.duration / (opts.path.length - 1);
    const delay = (i - 1) * segmentDuration;

    timeline.to(camera.position, {
      x: point.x,
      y: point.y,
      z: point.z,
      duration: segmentDuration,
      ease: opts.ease
    }, delay);
  });

  // Target along path
  opts.targets.forEach((target, i) => {
    if (i === 0) return;
    const prevTarget = opts.targets[i - 1];
    const segmentDuration = opts.duration / (opts.targets.length - 1);
    const delay = (i - 1) * segmentDuration;

    timeline.to({}, {
      duration: segmentDuration,
      ease: opts.ease,
      onUpdate: () => {
        const p = (timeline.time() - delay) / segmentDuration;
        const clampedP = Math.max(0, Math.min(1, p));
        const currentTarget = new THREE.Vector3().lerpVectors(prevTarget, target, clampedP);
        camera.lookAt(currentTarget);
      }
    }, delay);
  });

  timeline._cameraMove = {
    type: 'FLY_THROUGH',
    duration: opts.duration,
    getProgress: () => timeline.progress(),
    setProgress: (p) => timeline.progress(p)
  };

  return timeline;
}

// ============================================================
// WIREFRAME_BUILD — Spatial structure resolves into textured
// (This is a material/geometry transition, not camera)
// ============================================================
export function createWireframeBuild(mesh, options = {}) {
  const opts = {
    duration: options.duration || 3,
    wireframeMaterial: options.wireframeMaterial,
    solidMaterial: options.solidMaterial,
    ease: options.ease || 'power2.out'
  };

  const timeline = gsap.timeline({ paused: true });

  if (opts.wireframeMaterial && opts.solidMaterial) {
    // Crossfade materials
    timeline.to(opts.wireframeMaterial, {
      opacity: 0,
      duration: opts.duration,
      ease: opts.ease
    }, 0);
    timeline.to(opts.solidMaterial, {
      opacity: 1,
      duration: opts.duration,
      ease: opts.ease
    }, 0);
  }

  timeline._cameraMove = {
    type: 'WIREFRAME_BUILD',
    duration: opts.duration,
    getProgress: () => timeline.progress(),
    setProgress: (p) => timeline.progress(p)
  };

  return timeline;
}

// ============================================================
// MAP_DIVE — Geographic context to location
// ============================================================
export function createMapDive(camera, options = {}) {
  const opts = {
    duration: options.duration || 10,
    startPosition: options.startPosition || new THREE.Vector3(0, 50, 0),
    endPosition: options.endPosition || new THREE.Vector3(0, 1.6, 4),
    startTarget: options.startTarget || new THREE.Vector3(0, 0, 0),
    endTarget: options.endTarget || new THREE.Vector3(0, 1.2, 0),
    ease: options.ease || 'power2.inOut'
  };

  camera.position.copy(opts.startPosition);
  camera.lookAt(opts.startTarget);

  const timeline = gsap.timeline({ paused: true });
  timeline.to(camera.position, {
    x: opts.endPosition.x,
    y: opts.endPosition.y,
    z: opts.endPosition.z,
    duration: opts.duration,
    ease: opts.ease
  }, 0);

  timeline.to({}, {
    duration: opts.duration,
    ease: opts.ease,
    onUpdate: () => {
      const p = timeline.progress();
      const target = new THREE.Vector3().lerpVectors(opts.startTarget, opts.endTarget, p);
      camera.lookAt(target);
    }
  }, 0);

  timeline._cameraMove = {
    type: 'MAP_DIVE',
    duration: opts.duration,
    getProgress: () => timeline.progress(),
    setProgress: (p) => timeline.progress(p)
  };

  return timeline;
}

// ============================================================
// OTS_SCREEN — Over-the-shoulder to screen/document
// ============================================================
export function createOTSScreen(camera, options = {}) {
  const opts = {
    duration: options.duration || 5,
    shoulderOffset: options.shoulderOffset || new THREE.Vector3(-0.3, 1.5, 0.5),
    screenTarget: options.screenTarget || new THREE.Vector3(0, 1.2, -1),
    ease: options.ease || 'power2.out'
  };

  camera.position.copy(opts.shoulderOffset);
  camera.lookAt(opts.screenTarget);

  const timeline = gsap.timeline({ paused: true });
  timeline.to({}, {
    duration: opts.duration,
    onUpdate: () => {
      camera.lookAt(opts.screenTarget);
    }
  }, 0);

  timeline._cameraMove = {
    type: 'OTS_SCREEN',
    duration: opts.duration,
    getProgress: () => timeline.progress(),
    setProgress: (p) => timeline.progress(p)
  };

  return timeline;
}

// ============================================================
// LOW_HERO / SYMMETRIC_WIDE — Establish scale/authority
// ============================================================
export function createLowHero(camera, options = {}) {
  const opts = {
    duration: options.duration || 8,
    position: options.position || new THREE.Vector3(0, 0.5, 5),
    target: options.target || new THREE.Vector3(0, 1.5, 0),
    fov: options.fov || 28,
    ease: options.ease || 'sine.inOut'
  };

  camera.position.copy(opts.position);
  camera.fov = opts.fov;
  camera.updateProjectionMatrix();
  camera.lookAt(opts.target);

  const timeline = gsap.timeline({ paused: true });
  timeline.to({}, {
    duration: opts.duration,
    onUpdate: () => {
      camera.lookAt(opts.target);
    }
  }, 0);

  timeline._cameraMove = {
    type: 'LOW_HERO',
    duration: opts.duration,
    getProgress: () => timeline.progress(),
    setProgress: (p) => timeline.progress(p)
  };

  return timeline;
}

// ============================================================
// FISHEYE_POV — Motivated device view
// ============================================================
export function createFisheyePOV(camera, options = {}) {
  const opts = {
    duration: options.duration || 5,
    position: options.position || new THREE.Vector3(0, 1.6, 0.2),
    target: options.target || new THREE.Vector3(0, 1.6, 2),
    fov: options.fov || 120,
    ease: options.ease || 'power2.inOut'
  };

  const originalFov = camera.fov;
  camera.position.copy(opts.position);
  camera.fov = opts.fov;
  camera.updateProjectionMatrix();
  camera.lookAt(opts.target);

  const timeline = gsap.timeline({ paused: true });
  timeline.to(camera, {
    fov: originalFov,
    duration: opts.duration,
    ease: opts.ease,
    onUpdate: () => {
      camera.updateProjectionMatrix();
      camera.lookAt(opts.target);
    }
  }, 0);

  timeline._cameraMove = {
    type: 'FISHEYE_POV',
    duration: opts.duration,
    getProgress: () => timeline.progress(),
    setProgress: (p) => timeline.progress(p)
  };

  return timeline;
}

// ============================================================
// HANDHELD_FLOAT — Subtle seeded variation for observational feel
// ============================================================
export function createHandheldFloat(camera, options = {}) {
  const opts = {
    duration: options.duration || 30,
    intensity: options.intensity || 0.02,
    rotationIntensity: options.rotationIntensity || 0.005,
    seed: options.seed || Date.now()
  };

  let time = 0;

  function seededRandom(seed) {
    let t = seed += 0x6D2B79F5;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  }

  const timeline = gsap.timeline({ paused: true });
  timeline.to({}, {
    duration: opts.duration,
    onUpdate: () => {
      time += 1/30; // Assume 30fps
      const seed = opts.seed;
      camera.position.x += (seededRandom(seed + time * 100) - 0.5) * opts.intensity;
      camera.position.y += (seededRandom(seed + time * 101) - 0.5) * opts.intensity * 0.5;
      camera.position.z += (seededRandom(seed + time * 102) - 0.5) * opts.intensity * 0.3;
      camera.rotation.x += (seededRandom(seed + time * 103) - 0.5) * opts.rotationIntensity;
      camera.rotation.y += (seededRandom(seed + time * 104) - 0.5) * opts.rotationIntensity;
      camera.rotation.z += (seededRandom(seed + time * 105) - 0.5) * opts.rotationIntensity;
    }
  }, 0);

  timeline._cameraMove = {
    type: 'HANDHELD_FLOAT',
    duration: opts.duration,
    getProgress: () => timeline.progress(),
    setProgress: (p) => timeline.progress(p)
  };

  return timeline;
}

// ============================================================
// Composite Move Builder — Chain multiple moves
// ============================================================
export function createSequence(camera, moves) {
  // moves: [{ createFn, options, duration }]
  const master = gsap.timeline({ paused: true });
  let currentTime = 0;

  moves.forEach((move, i) => {
    const subTimeline = move.createFn(camera, move.options);
    const duration = move.duration || subTimeline.duration();
    master.add(subTimeline, currentTime);
    currentTime += duration;
  });

  master._cameraMove = {
    type: 'SEQUENCE',
    duration: master.duration(),
    getProgress: () => master.progress(),
    setProgress: (p) => master.progress(p)
  };

  return master;
}

// Export all
export const CameraMoves = {
  creepPush: createCreepPush,
  slide: createSlide,
  pull: createPull,
  craneTopdown: createCraneTopdown,
  orbitFrozen: createOrbitFrozen,
  flyThrough: createFlyThrough,
  wireframeBuild: createWireframeBuild,
  mapDive: createMapDive,
  otsScreen: createOTSScreen,
  lowHero: createLowHero,
  fisheyePOV: createFisheyePOV,
  handheldFloat: createHandheldFloat,
  sequence: createSequence
};

export default CameraMoves;