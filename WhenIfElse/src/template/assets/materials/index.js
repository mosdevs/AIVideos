/**
 * PBR Material Library
 * Reusable material definitions for mannequin, clothing, props, and environments
 * All materials use MeshPhysicalMaterial for consistency with MANNEQUIN.md specs
 */

import * as THREE from 'three';

// ============================================================
// MANNEQUIN SKIN (per MANNEQUIN.md §5)
// ============================================================
export const skinMaterial = new THREE.MeshPhysicalMaterial({
  name: 'mannequin_skin',
  color: 0xE2E4E8,
  metalness: 0.02,
  roughness: 0.22,
  clearcoat: 1.0,
  clearcoatRoughness: 0.06,
  specularIntensity: 0.5,
  specularColor: 0xffffff,
  // Transmission for subsurface feel (optional)
  transmission: 0.0,
  thickness: 0.0,
  ior: 1.4
});

// Variant: darker skin tone
export const skinMaterialDark = skinMaterial.clone();
skinMaterialDark.color.setHex(0xB8A99A);
skinMaterialDark.name = 'mannequin_skin_dark';

// Variant: lighter skin tone
export const skinMaterialLight = skinMaterial.clone();
skinMaterialLight.color.setHex(0xF0ECE4);
skinMaterialLight.name = 'mannequin_skin_light';

// Variant: "betrayer" faceted dark (ref §12, ref 53)
export const skinMaterialBetrayer = new THREE.MeshPhysicalMaterial({
  name: 'mannequin_skin_betrayer',
  color: 0x1a1a2e,
  metalness: 0.15,
  roughness: 0.35,
  clearcoat: 0.8,
  clearcoatRoughness: 0.1,
  specularIntensity: 0.8,
  specularColor: 0x00ffff // cyan rim
});

// ============================================================
// EYE SOCKETS (dark indentations)
// ============================================================
export const eyeSocketMaterial = new THREE.MeshPhysicalMaterial({
  name: 'eye_socket',
  color: 0x1a1a1a,
  metalness: 0.0,
  roughness: 0.9,
  clearcoat: 0.0
});

// ============================================================
// CLOTHING FABRICS (per MANNEQUIN.md §5 - roughness 0.85-0.95)
// ============================================================

// Cotton (t-shirts, shirts)
export const cottonFabric = (color = 0xcccccc) => new THREE.MeshPhysicalMaterial({
  name: `cotton_${color.toString(16)}`,
  color,
  metalness: 0.0,
  roughness: 0.92,
  clearcoat: 0.0,
  sheen: 0.3,
  sheenColor: 0xffffff,
  sheenRoughness: 0.6
});

// Denim (jeans)
export const denimFabric = (color = 0x223355) => new THREE.MeshPhysicalMaterial({
  name: `denim_${color.toString(16)}`,
  color,
  metalness: 0.0,
  roughness: 0.88,
  clearcoat: 0.05,
  clearcoatRoughness: 0.8,
  sheen: 0.4,
  sheenColor: 0x4466aa,
  sheenRoughness: 0.5,
  normalScale: new THREE.Vector2(0.5, 0.5) // Requires normal map
});

// Fleece (hoodies, sweaters)
export const fleeceFabric = (color = 0x888888) => new THREE.MeshPhysicalMaterial({
  name: `fleece_${color.toString(16)}`,
  color,
  metalness: 0.0,
  roughness: 0.95,
  clearcoat: 0.0,
  sheen: 0.5,
  sheenColor: 0xffffff,
  sheenRoughness: 0.3
});

// Wool (coats, suits)
export const woolFabric = (color = 0x333333) => new THREE.MeshPhysicalMaterial({
  name: `wool_${color.toString(16)}`,
  color,
  metalness: 0.0,
  roughness: 0.9,
  clearcoat: 0.1,
  clearcoatRoughness: 0.7,
  sheen: 0.35,
  sheenColor: 0xffffff,
  sheenRoughness: 0.4
});

// Leather (jackets, gloves)
export const leatherMaterial = (color = 0x1a1a1a) => new THREE.MeshPhysicalMaterial({
  name: `leather_${color.toString(16)}`,
  color,
  metalness: 0.0,
  roughness: 0.7,
  clearcoat: 0.4,
  clearcoatRoughness: 0.3,
  specularIntensity: 0.3
});

// Synthetic/techwear (tactical gear)
export const syntheticFabric = (color = 0x222222) => new THREE.MeshPhysicalMaterial({
  name: `synthetic_${color.toString(16)}`,
  color,
  metalness: 0.05,
  roughness: 0.65,
  clearcoat: 0.3,
  clearcoatRoughness: 0.4,
  specularIntensity: 0.2
});

// ============================================================
// PRESET OUTFIT MATERIALS
// ============================================================

export const outfits = {
  // Casual: grey cotton tee + denim jeans
  casual_grey_denim: {
    torso: cottonFabric(0x999999),
    legs: denimFabric(0x223355),
    name: 'Casual Grey Tee + Denim'
  },

  // Casual: white tee + black jeans
  casual_white_black: {
    torso: cottonFabric(0xf0f0f0),
    legs: denimFabric(0x1a1a1a),
    name: 'Casual White Tee + Black Jeans'
  },

  // Hoodie: green fleece (ref 43)
  hoodie_green: {
    torso: fleeceFabric(0x335533),
    legs: denimFabric(0x1a1a1a),
    name: 'Green Hoodie + Dark Jeans'
  },

  // Hoodie: grey fleece
  hoodie_grey: {
    torso: fleeceFabric(0x777777),
    legs: denimFabric(0x223355),
    name: 'Grey Hoodie + Denim'
  },

  // Suit: dark wool (ref 6, 47)
  suit_dark: {
    torso: woolFabric(0x1a1a2e),
    legs: woolFabric(0x1a1a2e),
    name: 'Dark Suit'
  },

  // Suit: navy wool
  suit_navy: {
    torso: woolFabric(0x1a1a3a),
    legs: woolFabric(0x1a1a3a),
    name: 'Navy Suit'
  },

  // Tactical: synthetic dark (ref 46, 54)
  tactical: {
    torso: syntheticFabric(0x1a1a1a),
    legs: syntheticFabric(0x1a1a1a),
    name: 'Tactical Gear'
  },

  // Prison: orange jumpsuit (ref 60)
  prison_orange: {
    torso: cottonFabric(0xff6600),
    legs: cottonFabric(0xff6600),
    name: 'Orange Jumpsuit'
  },

  // Medical/clean: white cotton
  medical_white: {
    torso: cottonFabric(0xffffff),
    legs: cottonFabric(0xffffff),
    name: 'Medical White'
  },

  // Red shirt (ref 23, 31) - iconic reference
  red_tee_denim: {
    torso: cottonFabric(0xcc3333),
    legs: denimFabric(0x223355),
    name: 'Red Tee + Denim'
  }
};

// ============================================================
// PROP / ENVIRONMENT MATERIALS
// ============================================================

// Wood (desks, floors, furniture)
export const woodMaterial = (color = 0x8B6B4A, roughness = 0.7) => new THREE.MeshPhysicalMaterial({
  name: `wood_${color.toString(16)}`,
  color,
  metalness: 0.0,
  roughness,
  clearcoat: 0.3,
  clearcoatRoughness: 0.4
});

// Metal (props, fixtures)
export const metalMaterial = (color = 0xaaaaaa, roughness = 0.3, metalness = 0.9) => new THREE.MeshPhysicalMaterial({
  name: `metal_${color.toString(16)}`,
  color,
  metalness,
  roughness,
  clearcoat: 0.2,
  clearcoatRoughness: 0.2
});

// Glass (windows, screens)
export const glassMaterial = new THREE.MeshPhysicalMaterial({
  name: 'glass',
  color: 0xffffff,
  metalness: 0.0,
  roughness: 0.0,
  transmission: 1.0,
  thickness: 0.01,
  ior: 1.5,
  clearcoat: 1.0,
  clearcoatRoughness: 0.0,
  side: THREE.DoubleSide
});

// Screen/Monitor (emissive)
export const screenMaterial = (emissiveColor = 0x4488ff, intensity = 1) => new THREE.MeshPhysicalMaterial({
  name: `screen_${emissiveColor.toString(16)}`,
  color: 0x000000,
  metalness: 0.0,
  roughness: 0.1,
  emissive: emissiveColor,
  emissiveIntensity: intensity,
  clearcoat: 1.0,
  clearcoatRoughness: 0.0
});

// Plastic (keyboards, mice, cases)
export const plasticMaterial = (color = 0x333333, roughness = 0.4) => new THREE.MeshPhysicalMaterial({
  name: `plastic_${color.toString(16)}`,
  color,
  metalness: 0.0,
  roughness,
  clearcoat: 0.5,
  clearcoatRoughness: 0.2
});

// Paper/Document
export const paperMaterial = new THREE.MeshPhysicalMaterial({
  name: 'paper',
  color: 0xf5f0e8,
  metalness: 0.0,
  roughness: 0.95,
  clearcoat: 0.1,
  clearcoatRoughness: 0.8
});

// Concrete (walls, floors)
export const concreteMaterial = (color = 0x888888) => new THREE.MeshPhysicalMaterial({
  name: `concrete_${color.toString(16)}`,
  color,
  metalness: 0.0,
  roughness: 0.9,
  clearcoat: 0.0
});

// Carpet
export const carpetMaterial = (color = 0x444444) => new THREE.MeshPhysicalMaterial({
  name: `carpet_${color.toString(16)}`,
  color,
  metalness: 0.0,
  roughness: 0.98,
  clearcoat: 0.0,
  sheen: 0.2,
  sheenColor: 0xffffff,
  sheenRoughness: 0.2
});

// ============================================================
// PRESET PROP MATERIALS
// ============================================================

export const props = {
  // Desk
  desk_wood: woodMaterial(0x5D4E37, 0.65),
  desk_dark: woodMaterial(0x2D2418, 0.6),

  // Chair
  chair_frame: metalMaterial(0x222222, 0.2),
  chair_seat: leatherMaterial(0x1a1a1a),
  chair_mesh: syntheticFabric(0x333333),

  // Monitor
  monitor_bezel: plasticMaterial(0x1a1a1a, 0.3),
  monitor_stand: metalMaterial(0x444444, 0.3),
  monitor_screen: screenMaterial(0x4488ff, 1.5),

  // Keyboard
  keyboard_base: plasticMaterial(0x1a1a1a, 0.35),
  keyboard_keys: plasticMaterial(0x2a2a2a, 0.4),

  // Mouse
  mouse_body: plasticMaterial(0x1a1a1a, 0.3),
  mouse_buttons: plasticMaterial(0x2a2a2a, 0.35),

  // Phone
  phone_body: metalMaterial(0x222222, 0.4),
  phone_screen: screenMaterial(0x224466, 1.0),
  phone_screen_dark: screenMaterial(0x001122, 0.3),

  // Hard drive (ref 33, 59)
  harddrive: metalMaterial(0x333333, 0.25),

  // Document
  document_paper: paperMaterial,

  // Floor
  floor_wood: woodMaterial(0x6B5B4A, 0.7),
  floor_concrete: concreteMaterial(0x777777),
  floor_carpet: carpetMaterial(0x333333),
  floor_tile: concreteMaterial(0xaaaaaa),

  // Wall
  wall_paint: concreteMaterial(0x555555),
  wall_dark: concreteMaterial(0x222222),
  wall_mural: concreteMaterial(0x443333)
};

// ============================================================
// Material Registry
// ============================================================
export const Materials = {
  // Skin
  skin: skinMaterial,
  skinDark: skinMaterialDark,
  skinLight: skinMaterialLight,
  skinBetrayer: skinMaterialBetrayer,
  eyeSocket: eyeSocketMaterial,

  // Fabric generators
  cotton: cottonFabric,
  denim: denimFabric,
  fleece: fleeceFabric,
  wool: woolFabric,
  leather: leatherMaterial,
  synthetic: syntheticFabric,

  // Outfits
  outfits,

  // Prop/Env generators
  wood: woodMaterial,
  metal: metalMaterial,
  glass: glassMaterial,
  screen: screenMaterial,
  plastic: plasticMaterial,
  paper: paperMaterial,
  concrete: concreteMaterial,
  carpet: carpetMaterial,

  // Props
  props
};

export default Materials;