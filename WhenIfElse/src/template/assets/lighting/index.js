/**
 * Lighting Rig Library
 * Reusable lighting setups for Three.js compositions
 * Each rig provides HDRI environment + practical lights
 */

import * as THREE from 'three';

// ============================================================
// Base Lighting Setup Helper
// ============================================================
export async function setupBaseLighting(scene, options = {}) {
  const opts = {
    ambientColor: options.ambientColor || 0x222233,
    ambientIntensity: options.ambientIntensity || 0.3,
    hdriPath: options.hdriPath,
    hdriIntensity: options.hdriIntensity || 1.0,
    practicals: options.practicals || []
  };

  // Ambient base
  const ambient = new THREE.AmbientLight(opts.ambientColor, opts.ambientIntensity);
  scene.add(ambient);

  // HDRI Environment
  if (opts.hdriPath) {
    try {
      const loader = new THREE.RGBELoader();
      loader.setDataType(THREE.HalfFloatType);
      const hdri = await new Promise((resolve, reject) => {
        loader.load(opts.hdriPath, resolve, undefined, reject);
      });
      hdri.mapping = THREE.EquirectangularReflectionMapping;
      scene.environment = hdri;
      if (opts.hdriIntensity !== 1.0) {
        scene.environmentIntensity = opts.hdriIntensity;
      }
    } catch (e) {
      console.warn('[Lighting] HDRI load failed:', e.message);
    }
  }

  // Practical lights
  opts.practicals.forEach((lightConfig, i) => {
    const light = createPracticalLight(lightConfig);
    if (light) {
      light.userData = { isPractical: true, index: i, ...lightConfig };
      scene.add(light);
      if (light.target) scene.add(light.target);
    }
  });

  return { ambient, environment: scene.environment };
}

function createPracticalLight(config) {
  const { type, position, target, color, intensity, distance, decay, angle, penumbra, width, height, shadow } = config;

  let light;
  switch (type) {
    case 'spot':
      light = new THREE.SpotLight(
        color || 0xffffff,
        intensity || 1,
        distance || 10,
        angle || Math.PI / 6,
        penumbra || 0.3,
        decay || 2
      );
      if (target) light.target.position.set(...target);
      break;
    case 'point':
      light = new THREE.PointLight(
        color || 0xffffff,
        intensity || 1,
        distance || 10,
        decay || 2
      );
      break;
    case 'rect':
      light = new THREE.RectAreaLight(
        color || 0xffffff,
        intensity || 1,
        width || 2,
        height || 2
      );
      break;
    case 'dir':
      light = new THREE.DirectionalLight(
        color || 0xffffff,
        intensity || 1
      );
      break;
    case 'hemi':
      light = new THREE.HemisphereLight(
        color || 0xffffff,
        config.groundColor || 0x444444,
        intensity || 1
      );
      break;
    default:
      return null;
  }

  if (position) light.position.set(...position);
  light.castShadow = shadow !== false;

  if (light.castShadow) {
    light.shadow.mapSize.width = config.shadowMapSize || 2048;
    light.shadow.mapSize.height = config.shadowMapSize || 2048;
    light.shadow.camera.near = config.shadowNear || 0.1;
    light.shadow.camera.far = config.shadowFar || 20;
    if (light.shadow.camera.left !== undefined) {
      light.shadow.camera.left = config.shadowLeft || -5;
      light.shadow.camera.right = config.shadowRight || 5;
      light.shadow.camera.top = config.shadowTop || 5;
      light.shadow.camera.bottom = config.shadowBottom || -5;
    }
    light.shadow.bias = config.shadowBias || -0.0005;
    light.shadow.normalBias = config.shadowNormalBias || 0.02;
  }

  return light;
}

// ============================================================
// PRESET LIGHTING RIGS
// ============================================================

// --- NIGHT STUDIO: Cool monitor + warm practical ---
export const nightStudio = {
  name: 'nightStudio',
  description: 'Dark room lit by cool monitor and warm practical lamp',
  hdriPath: 'assets/lighting/night-studio.hdr',
  hdriIntensity: 0.5,
  ambientColor: 0x111122,
  ambientIntensity: 0.2,
  practicals: [
    // Cool monitor key light
    {
      type: 'rect',
      position: [1.8, 1.4, -0.5],
      width: 1.2,
      height: 0.7,
      color: 0x4488ff,
      intensity: 10,
      shadow: false
    },
    // Warm practical lamp (side)
    {
      type: 'spot',
      position: [-2.5, 2.8, 1.5],
      target: [0, 1.3, 0],
      color: 0xffcc88,
      intensity: 15,
      angle: Math.PI / 5,
      penumbra: 0.4,
      distance: 8,
      shadow: true,
      shadowMapSize: 2048
    },
    // Subtle rim/back light
    {
      type: 'spot',
      position: [0, 3.5, -3],
      target: [0, 1.2, 0],
      color: 0xffffff,
      intensity: 5,
      angle: Math.PI / 4,
      penumbra: 0.5,
      distance: 10,
      shadow: false
    },
    // Fill from below (monitor bounce)
    {
      type: 'rect',
      position: [0, 0.5, -1],
      width: 2,
      height: 1,
      color: 0x66aaff,
      intensity: 3,
      shadow: false
    }
  ]
};

// --- DAY INTERIOR: Warm daylight through blinds ---
export const dayInterior = {
  name: 'dayInterior',
  description: 'Warm daylight interior with blinds pattern',
  hdriPath: 'assets/lighting/day-interior.hdr',
  hdriIntensity: 1.2,
  ambientColor: 0xffeedd,
  ambientIntensity: 0.4,
  practicals: [
    // Sun shaft through window
    {
      type: 'spot',
      position: [5, 4, -3],
      target: [0, 1, 0],
      color: 0xffeecc,
      intensity: 25,
      angle: Math.PI / 8,
      penumbra: 0.5,
      distance: 15,
      shadow: true,
      shadowMapSize: 4096
    },
    // Bounce fill
    {
      type: 'rect',
      position: [-3, 2, 1],
      width: 3,
      height: 2,
      color: 0xffeedd,
      intensity: 8,
      shadow: false
    },
    // Practical desk lamp
    {
      type: 'spot',
      position: [1.5, 1.8, 0.8],
      target: [0.5, 1.0, 0],
      color: 0xffddaa,
      intensity: 12,
      angle: Math.PI / 6,
      penumbra: 0.3,
      distance: 4,
      shadow: true
    }
  ]
};

// --- OFFICE COOL: Blue office with pendant lamps ---
export const officeCool = {
  name: 'officeCool',
  description: 'Blue-tinted office with overhead pendant lighting',
  hdriPath: 'assets/lighting/office-cool.hdr',
  hdriIntensity: 0.8,
  ambientColor: 0x223344,
  ambientIntensity: 0.35,
  practicals: [
    // Pendant lamp 1
    {
      type: 'spot',
      position: [-1.5, 3.2, -1],
      target: [-1.5, 1.2, -1],
      color: 0xaaaaff,
      intensity: 18,
      angle: Math.PI / 5,
      penumbra: 0.4,
      distance: 5,
      shadow: true
    },
    // Pendant lamp 2
    {
      type: 'spot',
      position: [1.5, 3.2, -1],
      target: [1.5, 1.2, -1],
      color: 0xaaaaff,
      intensity: 18,
      angle: Math.PI / 5,
      penumbra: 0.4,
      distance: 5,
      shadow: true
    },
    // Pendant lamp 3
    {
      type: 'spot',
      position: [0, 3.2, 1.5],
      target: [0, 1.2, 1.5],
      color: 0xaaaaff,
      intensity: 18,
      angle: Math.PI / 5,
      penumbra: 0.4,
      distance: 5,
      shadow: true
    },
    // Monitor glow
    {
      type: 'rect',
      position: [2, 1.3, -1],
      width: 1,
      height: 0.6,
      color: 0x66aaff,
      intensity: 6,
      shadow: false
    }
  ]
};

// --- DARK ROOM WINDOW: Isolation, moonlight ---
export const darkRoomWindow = {
  name: 'darkRoomWindow',
  description: 'Dark room with single moonlit window',
  hdriPath: 'assets/lighting/dark-room-window.hdr',
  hdriIntensity: 0.3,
  ambientColor: 0x0a0a15,
  ambientIntensity: 0.1,
  practicals: [
    // Moonlight through window
    {
      type: 'spot',
      position: [0, 3, -5],
      target: [0, 1, 0],
      color: 0x88aaff,
      intensity: 8,
      angle: Math.PI / 4,
      penumbra: 0.6,
      distance: 12,
      shadow: true,
      shadowMapSize: 2048
    },
    // Very dim practical
    {
      type: 'point',
      position: [-2, 1.2, 1],
      color: 0x334466,
      intensity: 2,
      distance: 3,
      shadow: false
    }
  ]
};

// --- TACTICAL HALLWAY: Warm hallway, cove LEDs ---
export const tacticalHallway = {
  name: 'tacticalHallway',
  description: 'Warm corridor with cove LED lighting',
  hdriPath: 'assets/lighting/tactical-hallway.hdr',
  hdriIntensity: 0.6,
  ambientColor: 0x332211,
  ambientIntensity: 0.25,
  practicals: [
    // Cove LED strip 1
    {
      type: 'rect',
      position: [0, 2.8, -3],
      width: 6,
      height: 0.15,
      color: 0xffcc88,
      intensity: 12,
      shadow: false
    },
    // Cove LED strip 2
    {
      type: 'rect',
      position: [0, 2.8, 3],
      width: 6,
      height: 0.15,
      color: 0xffcc88,
      intensity: 12,
      shadow: false
    },
    // Doorway spill
    {
      type: 'spot',
      position: [0, 2.2, -5],
      target: [0, 1.2, -2],
      color: 0xffddaa,
      intensity: 10,
      angle: Math.PI / 3,
      penumbra: 0.5,
      distance: 8,
      shadow: true
    }
  ]
};

// --- RED VOID: Abstract red-grid register ---
export const redVoid = {
  name: 'redVoid',
  description: 'Abstract red monochrome void with red accent lighting',
  hdriPath: 'assets/lighting/red-void.hdr',
  hdriIntensity: 0.4,
  ambientColor: 0x330000,
  ambientIntensity: 0.15,
  practicals: [
    // Red key
    {
      type: 'spot',
      position: [0, 3, 2],
      target: [0, 1.2, 0],
      color: 0xff2222,
      intensity: 15,
      angle: Math.PI / 4,
      penumbra: 0.5,
      distance: 8,
      shadow: true
    },
    // Red rim
    {
      type: 'spot',
      position: [0, 2, -3],
      target: [0, 1.2, 0],
      color: 0xff4444,
      intensity: 8,
      angle: Math.PI / 3,
      penumbra: 0.6,
      distance: 8,
      shadow: false
    },
    // Subtle white fill for specular
    {
      type: 'rect',
      position: [0, 3, 0],
      width: 4,
      height: 2,
      color: 0xff8888,
      intensity: 3,
      shadow: false
    }
  ]
};

// --- BLACK VOID SPOTLIGHT: Isolated subject ---
export const blackVoidSpotlight = {
  name: 'blackVoidSpotlight',
  description: 'Black void with single spotlight pool',
  hdriPath: null,
  hdriIntensity: 0,
  ambientColor: 0x000000,
  ambientIntensity: 0,
  practicals: [
    // Main spotlight
    {
      type: 'spot',
      position: [0, 5, 0],
      target: [0, 1.2, 0],
      color: 0xffffff,
      intensity: 30,
      angle: Math.PI / 6,
      penumbra: 0.3,
      distance: 10,
      shadow: true,
      shadowMapSize: 2048
    },
    // Subtle rim
    {
      type: 'spot',
      position: [0, 2, -3],
      target: [0, 1.2, 0],
      color: 0x444444,
      intensity: 3,
      angle: Math.PI / 3,
      penumbra: 0.8,
      distance: 8,
      shadow: false
    }
  ]
};

// --- WIREFRAME BUILD: Construction lighting ---
export const wireframeBuild = {
  name: 'wireframeBuild',
  description: 'Neutral lighting for wireframe-to-textured transitions',
  hdriPath: 'assets/lighting/studio-neutral.hdr',
  hdriIntensity: 1.0,
  ambientColor: 0x444444,
  ambientIntensity: 0.5,
  practicals: [
    // Overhead softbox
    {
      type: 'rect',
      position: [0, 4, 0],
      width: 5,
      height: 3,
      color: 0xffffff,
      intensity: 15,
      shadow: false
    },
    // Front fill
    {
      type: 'rect',
      position: [0, 2, 3],
      width: 3,
      height: 2,
      color: 0xffffff,
      intensity: 8,
      shadow: false
    }
  ]
};

// ============================================================
// Registry
// ============================================================
export const LightingRigs = {
  nightStudio,
  dayInterior,
  officeCool,
  darkRoomWindow,
  tacticalHallway,
  redVoid,
  blackVoidSpotlight,
  wireframeBuild
};

export default LightingRigs;