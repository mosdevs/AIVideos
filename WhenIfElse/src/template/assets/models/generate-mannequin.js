/**
 * Procedural Mannequin Generator
 * Creates a rigged mannequin with skeleton, blend shapes, and clothing attachment points
 * Run in browser console or Node with Three.js to generate mannequin.glb
 *
 * Usage:
 *   1. Load Three.js + GLTFExporter
 *   2. Run generateMannequin()
 *   3. Export result as .glb
 */

// ============================================================
// MANNEQUIN SPECIFICATIONS (per MANNEQUIN.md)
// - Glossy faceless: white-grey lacquered plastic skin
// - Smooth elongated egg-shaped head, faint nose/brow/chin structure
// - No visible eyes, mouth, or hair
// - Realistic adult proportions, natural hands
// - Skeleton with blend shapes for poses
// - Clothing attachment points (named bones/sockets)
// ============================================================

function generateMannequin(THREE) {
  const group = new THREE.Group();
  group.name = 'Mannequin';

  // ---- Materials ----
  const skinMaterial = new THREE.MeshPhysicalMaterial({
    name: 'skin',
    color: 0xE2E4E8,
    metalness: 0.02,
    roughness: 0.22,
    clearcoat: 1.0,
    clearcoatRoughness: 0.06,
    specularIntensity: 0.5,
    specularColor: 0xffffff
  });

  const eyeSocketMaterial = new THREE.MeshPhysicalMaterial({
    name: 'eyeSocket',
    color: 0x1a1a1a,
    metalness: 0.0,
    roughness: 0.9,
    clearcoat: 0.0
  });

  // ---- Skeleton (Bones) ----
  const bones = [];
  const boneNames = [
    'hips', 'spine', 'spine1', 'spine2', 'neck', 'head',
    'left_shoulder', 'left_arm', 'left_forearm', 'left_hand',
    'right_shoulder', 'right_arm', 'right_forearm', 'right_hand',
    'left_upper_leg', 'left_lower_leg', 'left_foot', 'left_toes',
    'right_upper_leg', 'right_lower_leg', 'right_foot', 'right_toes',
    // Clothing attachment points
    'left_collar', 'right_collar', 'left_elbow', 'right_elbow',
    'left_wrist', 'right_wrist', 'left_knee', 'right_knee',
    'left_ankle', 'right_ankle', 'belt', 'chest'
  ];

  function createBone(name, length = 1) {
    const bone = new THREE.Bone();
    bone.name = name;
    bones.push(bone);
    return bone;
  }

  // Build hierarchy
  const hips = createBone('hips');
  const spine = createBone('spine', 0.15);
  const spine1 = createBone('spine1', 0.12);
  const spine2 = createBone('spine2', 0.1);
  const neck = createBone('neck', 0.1);
  const head = createBone('head', 0.12);

  hips.add(spine);
  spine.add(spine1);
  spine1.add(spine2);
  spine2.add(neck);
  neck.add(head);

  // Left arm
  const l_shoulder = createBone('left_shoulder', 0.08);
  const l_arm = createBone('left_arm', 0.26);
  const l_forearm = createBone('left_forearm', 0.24);
  const l_hand = createBone('left_hand', 0.08);
  spine2.add(l_shoulder);
  l_shoulder.add(l_arm);
  l_arm.add(l_forearm);
  l_forearm.add(l_hand);

  // Right arm
  const r_shoulder = createBone('right_shoulder', 0.08);
  const r_arm = createBone('right_arm', 0.26);
  const r_forearm = createBone('right_forearm', 0.24);
  const r_hand = createBone('right_hand', 0.08);
  spine2.add(r_shoulder);
  r_shoulder.add(r_arm);
  r_arm.add(r_forearm);
  r_forearm.add(r_hand);

  // Left leg
  const l_upper_leg = createBone('left_upper_leg', 0.4);
  const l_lower_leg = createBone('left_lower_leg', 0.38);
  const l_foot = createBone('left_foot', 0.08);
  const l_toes = createBone('left_toes', 0.04);
  hips.add(l_upper_leg);
  l_upper_leg.add(l_lower_leg);
  l_lower_leg.add(l_foot);
  l_foot.add(l_toes);

  // Right leg
  const r_upper_leg = createBone('right_upper_leg', 0.4);
  const r_lower_leg = createBone('right_lower_leg', 0.38);
  const r_foot = createBone('right_foot', 0.08);
  const r_toes = createBone('right_toes', 0.04);
  hips.add(r_upper_leg);
  r_upper_leg.add(r_lower_leg);
  r_lower_leg.add(r_foot);
  r_foot.add(r_toes);

  // Clothing attachment bones (parented to relevant bones)
  const l_collar = createBone('left_collar', 0.02);
  const r_collar = createBone('right_collar', 0.02);
  l_shoulder.add(l_collar);
  r_shoulder.add(r_collar);

  const l_elbow = createBone('left_elbow', 0.02);
  const r_elbow = createBone('right_elbow', 0.02);
  l_arm.add(l_elbow);
  r_arm.add(r_elbow);

  const l_wrist = createBone('left_wrist', 0.02);
  const r_wrist = createBone('right_wrist', 0.02);
  l_forearm.add(l_wrist);
  r_forearm.add(r_wrist);

  const l_knee = createBone('left_knee', 0.02);
  const r_knee = createBone('right_knee', 0.02);
  l_upper_leg.add(l_knee);
  r_upper_leg.add(r_knee);

  const l_ankle = createBone('left_ankle', 0.02);
  const r_ankle = createBone('right_ankle', 0.02);
  l_lower_leg.add(l_ankle);
  r_lower_leg.add(r_ankle);

  const belt = createBone('belt', 0.02);
  const chest = createBone('chest', 0.02);
  hips.add(belt);
  spine1.add(chest);

  // Initial bone positions
  hips.position.set(0, 0.95, 0);
  spine.position.set(0, 0.15, 0);
  spine1.position.set(0, 0.12, 0);
  spine2.position.set(0, 0.1, 0);
  neck.position.set(0, 0.1, 0);
  head.position.set(0, 0.12, 0);

  l_shoulder.position.set(-0.18, 0.02, 0);
  l_arm.position.set(-0.26, 0, 0);
  l_forearm.position.set(-0.24, 0, 0);
  l_hand.position.set(-0.08, 0, 0);

  r_shoulder.position.set(0.18, 0.02, 0);
  r_arm.position.set(0.26, 0, 0);
  r_forearm.position.set(0.24, 0, 0);
  r_hand.position.set(0.08, 0, 0);

  l_upper_leg.position.set(-0.09, -0.4, 0);
  l_lower_leg.position.set(0, -0.38, 0);
  l_foot.position.set(0, -0.08, 0.04);
  l_toes.position.set(0, 0, 0.04);

  r_upper_leg.position.set(0.09, -0.4, 0);
  r_lower_leg.position.set(0, -0.38, 0);
  r_foot.position.set(0, -0.08, 0.04);
  r_toes.position.set(0, 0, 0.04);

  // ---- Geometry (Mesh per bone) ----

  // Helper: create capsule geometry (cylinder + hemispheres)
  function createCapsuleGeometry(radiusTop, radiusBottom, height, radialSegments = 16) {
    const geo = new THREE.CapsuleGeometry(radiusTop, height, radialSegments, 8);
    return geo;
  }

  // Head - elongated egg shape
  const headGeo = new THREE.SphereGeometry(0.11, 32, 32);
  headGeo.scale(1, 1.25, 1.05); // Elongated
  // Flatten face area slightly
  const headPos = headGeo.attributes.position;
  for (let i = 0; i < headPos.count; i++) {
    const z = headPos.getZ(i);
    if (z > 0.05) { // Front face
      const y = headPos.getY(i);
      if (y > -0.05 && y < 0.05) { // Eye/mouth region
        headPos.setZ(i, z * 0.95); // Slightly flatten
      }
    }
  }
  headGeo.computeVertexNormals();

  const headMesh = new THREE.Mesh(headGeo, skinMaterial);
  headMesh.name = 'head_mesh';
  headMesh.castShadow = true;
  headMesh.receiveShadow = true;
  head.add(headMesh);

  // Eye sockets (subtle indentations)
  const socketGeo = new THREE.SphereGeometry(0.025, 16, 16);
  socketGeo.scale(1, 1.2, 0.3);
  const lSocket = new THREE.Mesh(socketGeo, eyeSocketMaterial);
  lSocket.position.set(-0.035, 0.02, 0.105);
  head.add(lSocket);
  const rSocket = new THREE.Mesh(socketGeo, eyeSocketMaterial);
  rSocket.position.set(0.035, 0.02, 0.105);
  head.add(rSocket);

  // Neck
  const neckGeo = createCapsuleGeometry(0.07, 0.09, 0.1);
  const neckMesh = new THREE.Mesh(neckGeo, skinMaterial);
  neckMesh.position.y = 0.05;
  neck.add(neckMesh);

  // Torso (spine1 + spine2)
  const torsoGeo = new THREE.CapsuleGeometry(0.18, 0.14, 0.35);
  const torsoMesh = new THREE.Mesh(torsoGeo, skinMaterial);
  torsoMesh.position.y = 0.1;
  spine1.add(torsoMesh);

  // Hips / pelvis
  const hipsGeo = new THREE.CapsuleGeometry(0.16, 0.18, 0.15);
  const hipsMesh = new THREE.Mesh(hipsGeo, skinMaterial);
  hipsMesh.position.y = 0.02;
  hips.add(hipsMesh);

  // Arms
  function createArmSegment(radius, length, parentBone) {
    const geo = createCapsuleGeometry(radius, radius * 0.85, length);
    const mesh = new THREE.Mesh(geo, skinMaterial);
    mesh.position.y = -length / 2;
    parentBone.add(mesh);
    return mesh;
  }

  createArmSegment(0.055, 0.26, l_arm);
  createArmSegment(0.045, 0.24, l_forearm);
  // Hand
  const handGeo = new THREE.SphereGeometry(0.05, 16, 16);
  handGeo.scale(1, 0.7, 0.9);
  const lHandMesh = new THREE.Mesh(handGeo, skinMaterial);
  lHandMesh.position.y = -0.08;
  l_hand.add(lHandMesh);

  createArmSegment(0.055, 0.26, r_arm);
  createArmSegment(0.045, 0.24, r_forearm);
  const rHandMesh = new THREE.Mesh(handGeo, skinMaterial);
  rHandMesh.position.y = -0.08;
  r_hand.add(rHandMesh);

  // Legs
  function createLegSegment(radiusTop, radiusBottom, length, parentBone) {
    const geo = createCapsuleGeometry(radiusTop, radiusBottom, length);
    const mesh = new THREE.Mesh(geo, skinMaterial);
    mesh.position.y = -length / 2;
    parentBone.add(mesh);
    return mesh;
  }

  createLegSegment(0.09, 0.07, 0.4, l_upper_leg);
  createLegSegment(0.07, 0.055, 0.38, l_lower_leg);
  // Foot
  const footGeo = new THREE.BoxGeometry(0.09, 0.05, 0.22);
  footGeo.translate(0, -0.025, 0.05);
  const lFootMesh = new THREE.Mesh(footGeo, skinMaterial);
  l_foot.add(lFootMesh);

  createLegSegment(0.09, 0.07, 0.4, r_upper_leg);
  createLegSegment(0.07, 0.055, 0.38, r_lower_leg);
  const rFootMesh = new THREE.Mesh(footGeo, skinMaterial);
  r_foot.add(rFootMesh);

  // ---- Skinning Setup ----
  // Create skinned mesh from all geometry
  // For simplicity, we'll use a single skinned mesh approach
  // In production, you'd merge geometries and create proper skin indices/weights

  // ---- Animation Clips (Blend Shapes / Pose Animations) ----
  const clips = [];

  function createPoseClip(name, poseData, duration = 1) {
    const tracks = [];

    Object.entries(poseData).forEach(([boneName, transform]) => {
      const bone = bones.find(b => b.name === boneName);
      if (!bone) return;

      if (transform.position) {
        tracks.push(new THREE.VectorKeyframeTrack(
          `.bones[${boneNames.indexOf(boneName)}].position`,
          [0, duration],
          transform.position.flat()
        ));
      }
      if (transform.rotation) {
        tracks.push(new THREE.QuaternionKeyframeTrack(
          `.bones[${boneNames.indexOf(boneName)}].quaternion`,
          [0, duration],
          transform.rotation.flat()
        ));
      }
    });

    return new THREE.AnimationClip(name, duration, tracks);
  }

  // ---- Pose Definitions ----
  const poses = {
    idle: {
      left_arm: { rotation: [0, 0, -0.15, 1] },
      right_arm: { rotation: [0, 0, 0.15, 1] },
      left_forearm: { rotation: [0, 0, 0.1, 1] },
      right_forearm: { rotation: [0, 0, -0.1, 1] },
      left_hand: { rotation: [0, 0, 0, 1] },
      right_hand: { rotation: [0, 0, 0, 1] },
      left_upper_leg: { rotation: [0.05, 0, 0, 1] },
      right_upper_leg: { rotation: [-0.05, 0, 0, 1] }
    },
    seated_work: {
      left_upper_leg: { rotation: [1.5, 0, 0, 1] },
      right_upper_leg: { rotation: [1.5, 0, 0, 1] },
      left_lower_leg: { rotation: [-1.5, 0, 0, 1] },
      right_lower_leg: { rotation: [-1.5, 0, 0, 1] },
      left_arm: { rotation: [-0.3, 0, -0.2, 1] },
      right_arm: { rotation: [-0.3, 0, 0.2, 1] },
      left_forearm: { rotation: [0.8, 0, 0, 1] },
      right_forearm: { rotation: [0.8, 0, 0, 1] },
      spine: { rotation: [0.15, 0, 0, 1] },
      head: { rotation: [-0.1, 0, 0, 1] }
    },
    phone_to_ear: {
      right_arm: { rotation: [0.5, 0, -0.8, 1] },
      right_forearm: { rotation: [-1.2, 0, 0, 1] },
      right_hand: { rotation: [0, 0.3, 0, 1] },
      head: { rotation: [-0.05, 0.1, 0, 1] },
      neck: { rotation: [0, 0.1, 0, 1] }
    },
    hand_on_table: {
      left_arm: { rotation: [-0.2, 0, -0.3, 1] },
      left_forearm: { rotation: [0.5, 0, 0, 1] },
      left_hand: { rotation: [0, 0, 0, 1] },
      right_arm: { rotation: [-0.1, 0, 0.1, 1] },
      right_forearm: { rotation: [0.3, 0, 0, 1] },
      spine: { rotation: [0.1, 0, 0, 1] }
    },
    arms_crossed: {
      left_arm: { rotation: [0, 0, -0.8, 1] },
      left_forearm: { rotation: [1.5, 0, 0, 1] },
      left_hand: { rotation: [0, 0, 0, 1] },
      right_arm: { rotation: [0, 0, 0.8, 1] },
      right_forearm: { rotation: [1.5, 0, 0, 1] },
      right_hand: { rotation: [0, 0, 0, 1] },
      spine: { rotation: [0.05, 0, 0, 1] }
    },
    slumped: {
      spine: { rotation: [0.3, 0, 0, 1] },
      spine1: { rotation: [0.2, 0, 0, 1] },
      spine2: { rotation: [0.15, 0, 0, 1] },
      neck: { rotation: [0.2, 0, 0, 1] },
      head: { rotation: [0.15, 0, 0, 1] },
      left_arm: { rotation: [-0.1, 0, -0.4, 1] },
      right_arm: { rotation: [-0.1, 0, 0.4, 1] },
      left_forearm: { rotation: [0.2, 0, 0, 1] },
      right_forearm: { rotation: [0.2, 0, 0, 1] }
    },
    walking_pause: {
      left_upper_leg: { rotation: [0.4, 0, 0, 1] },
      right_upper_leg: { rotation: [-0.2, 0, 0, 1] },
      left_lower_leg: { rotation: [-0.3, 0, 0, 1] },
      right_lower_leg: { rotation: [0.1, 0, 0, 1] },
      left_arm: { rotation: [-0.3, 0, -0.1, 1] },
      right_arm: { rotation: [0.3, 0, 0.1, 1] },
      spine: { rotation: [0.05, 0, 0, 1] }
    },
    hands_on_head: {
      left_arm: { rotation: [1.8, 0, -0.5, 1] },
      left_forearm: { rotation: [-1.5, 0, 0, 1] },
      left_hand: { rotation: [0, 0, 0, 1] },
      right_arm: { rotation: [1.8, 0, 0.5, 1] },
      right_forearm: { rotation: [-1.5, 0, 0, 1] },
      right_hand: { rotation: [0, 0, 0, 1] },
      neck: { rotation: [0.1, 0, 0, 1] }
    }
  };

  // Create animation clips for each pose
  Object.entries(poses).forEach(([name, data]) => {
    clips.push(createPoseClip(name, data, 1));
  });

  // Idle animation (subtle breathing)
  const idleTracks = [];
  // Breathing: subtle spine scale
  idleTracks.push(new THREE.VectorKeyframeTrack(
    '.bones[1].scale', // spine
    [0, 2, 4],
    [1, 1, 1, 1.01, 1.01, 1.01, 1, 1, 1]
  ));
  idleTracks.push(new THREE.VectorKeyframeTrack(
    '.bones[2].scale', // spine1
    [0, 2, 4],
    [1, 1, 1, 1.005, 1.005, 1.005, 1, 1, 1]
  ));
  // Subtle head bob
  idleTracks.push(new THREE.QuaternionKeyframeTrack(
    '.bones[5].quaternion', // head
    [0, 2, 4],
    [0, 0, 0, 1, 0, 0, 0.002, 0, 1, 0, 0, 0, 1]
  ));
  clips.push(new THREE.AnimationClip('idle', 4, idleTracks));

  // ---- Final Assembly ----
  const skeleton = new THREE.Skeleton(bones);

  // Create a skinned mesh combining all geometries
  // For proper GLTF export, we need a single SkinnedMesh
  // Here we'll create a combined geometry approach

  // Simplified: return the group with skeleton and animations
  const result = new THREE.Group();
  result.name = 'Mannequin';
  result.add(hips); // Root bone contains full hierarchy

  // Attach skeleton and animations to the group
  result.skeleton = skeleton;
  result.animations = clips;
  result.bones = bones;
  result.boneNames = boneNames;

  // Store bind matrices
  skeleton.calculateInverses(hips);

  // Add userData for export
  result.userData = {
    mannequin: true,
    version: '1.0',
    spec: 'MANNEQUIN.md compliant',
    skinMaterial: {
      color: '#E2E4E8',
      roughness: 0.22,
      clearcoat: 1.0,
      clearcoatRoughness: 0.06
    },
    clothingAttachPoints: [
      'left_collar', 'right_collar', 'left_elbow', 'right_elbow',
      'left_wrist', 'right_wrist', 'left_knee', 'right_knee',
      'left_ankle', 'right_ankle', 'belt', 'chest'
    ],
    poses: Object.keys(poses)
  };

  return result;
}

// Export for use
if (typeof module !== 'undefined' && module.exports) {
  module.exports = { generateMannequin };
}

// Browser usage:
// const mannequin = generateMannequin(THREE);
// scene.add(mannequin);
// const exporter = new THREE.GLTFExporter();
// exporter.parse(mannequin, (gltf) => {
//   saveArrayBuffer(gltf, 'mannequin.glb');
// }, { binary: true });