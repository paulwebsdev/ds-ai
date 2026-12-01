/**
 * PAUL 3D Engine — humanoid rig foundation
 * Browser-first Three.js module. No AI API or external character service.
 *
 * This is the first engine layer: a real Three.js Skeleton + SkinnedMesh torso,
 * named body bones, and reusable procedural motion helpers. It is deliberately
 * separate from the UI so the studio can grow without another monolithic page.
 *
 * Quality note: this is a rigging foundation, not a finished realistic human
 * asset. Production character quality still needs sculpted/parametric anatomy,
 * detailed face/hair/clothing meshes, skin materials and facial morph targets.
 */

export const PAUL_ENGINE_VERSION = '0.1.0';

export function createHumanoidRig(THREE, options = {}) {
  const {
    skin = '#b87958',
    shirt = '#6656a8',
    trousers = '#283650',
    scale = 1,
    height = 1,
    build = 'average',
    hairStyle = 'fringe',
  } = options;

  const root = new THREE.Group();
  root.name = 'PaulCharacterRoot';
  const buildWidth = build === 'slim' ? 0.90 : build === 'broad' ? 1.13 : 1;
  root.scale.set(scale * buildWidth, scale * height, scale);

  const bones = {};
  const makeBone = (name, position, parent) => {
    const bone = new THREE.Bone();
    bone.name = name;
    bone.position.set(...position);
    if (parent) parent.add(bone);
    bones[name] = bone;
    return bone;
  };

  const hips = makeBone('Hips', [0, 0, 0]);
  const spine = makeBone('Spine', [0, 0.42, 0], hips);
  const chest = makeBone('Chest', [0, 0.38, 0], spine);
  const neck = makeBone('Neck', [0, 0.34, 0], chest);
  const head = makeBone('Head', [0, 0.18, 0], neck);

  const leftShoulder = makeBone('LeftShoulder', [-0.28, 0.25, 0], chest);
  const leftUpperArm = makeBone('LeftUpperArm', [-0.16, -0.02, 0], leftShoulder);
  const leftLowerArm = makeBone('LeftLowerArm', [-0.34, -0.30, 0], leftUpperArm);
  const leftHand = makeBone('LeftHand', [-0.04, -0.28, 0], leftLowerArm);
  const rightShoulder = makeBone('RightShoulder', [0.28, 0.25, 0], chest);
  const rightUpperArm = makeBone('RightUpperArm', [0.16, -0.02, 0], rightShoulder);
  const rightLowerArm = makeBone('RightLowerArm', [0.34, -0.30, 0], rightUpperArm);
  const rightHand = makeBone('RightHand', [0.04, -0.28, 0], rightLowerArm);

  const leftUpperLeg = makeBone('LeftUpperLeg', [-0.17, -0.08, 0], hips);
  const leftLowerLeg = makeBone('LeftLowerLeg', [0, -0.48, 0], leftUpperLeg);
  const leftFoot = makeBone('LeftFoot', [0, -0.46, 0.02], leftLowerLeg);
  const rightUpperLeg = makeBone('RightUpperLeg', [0.17, -0.08, 0], hips);
  const rightLowerLeg = makeBone('RightLowerLeg', [0, -0.48, 0], rightUpperLeg);
  const rightFoot = makeBone('RightFoot', [0, -0.46, 0.02], rightLowerLeg);

  root.add(hips);

  // Smooth torso surface with blended vertex weights between hips, spine and chest.
  const positions = [], normals = [], uvs = [], skinIndices = [], skinWeights = [], indices = [];
  const rings = 28, around = 32;
  const profile = [
    [-0.12, 0.19 * buildWidth, 0.115], [0.02, 0.22 * buildWidth, 0.13], [0.20, 0.245 * buildWidth, 0.14],
    [0.38, 0.30 * (build === 'broad' ? 1.12 : buildWidth), 0.145], [0.52, 0.27 * buildWidth, 0.13], [0.62, 0.12, 0.09]
  ];
  const sampleProfile = (t) => {
    const p = t * (profile.length - 1), i = Math.min(profile.length - 2, Math.floor(p));
    const f = p - i;
    return [0,1,2].map(k => THREE.MathUtils.lerp(profile[i][k], profile[i+1][k], f));
  };
  for (let y = 0; y <= rings; y++) {
    const t = y / rings, [py, rx, rz] = sampleProfile(t);
    for (let x = 0; x <= around; x++) {
      const a = x / around * Math.PI * 2;
      const px = Math.cos(a) * rx, pz = Math.sin(a) * rz;
      positions.push(px, py, pz);
      uvs.push(x / around, t);
      const n = new THREE.Vector3(Math.cos(a), 0.12, Math.sin(a)).normalize();
      normals.push(n.x, n.y, n.z);
      let i0 = 0, i1 = 1, w0 = 1, w1 = 0;
      if (t > 0.38 && t < 0.78) {
        const f = (t - 0.38) / 0.40; i0 = 1; i1 = 2; w0 = 1 - f; w1 = f;
      } else if (t >= 0.78) { i0 = 2; i1 = 2; w0 = 1; w1 = 0; }
      skinIndices.push(i0, i1, 0, 0);
      skinWeights.push(w0, w1, 0, 0);
    }
  }
  for (let y = 0; y < rings; y++) for (let x = 0; x < around; x++) {
    const a = y * (around + 1) + x, b = a + around + 1;
    indices.push(a, b, a + 1, b, b + 1, a + 1);
  }
  const torsoGeometry = new THREE.BufferGeometry();
  torsoGeometry.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
  torsoGeometry.setAttribute('normal', new THREE.Float32BufferAttribute(normals, 3));
  torsoGeometry.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2));
  torsoGeometry.setAttribute('skinIndex', new THREE.Uint16BufferAttribute(skinIndices, 4));
  torsoGeometry.setAttribute('skinWeight', new THREE.Float32BufferAttribute(skinWeights, 4));
  torsoGeometry.setIndex(indices);

  const boneList = Object.values(bones);
  const torsoMaterial = new THREE.MeshStandardMaterial({
    color: shirt, roughness: 0.78, metalness: 0,
    skinning: true
  });
  const torso = new THREE.SkinnedMesh(torsoGeometry, torsoMaterial);
  torso.name = 'SkinnedTorso';
  torso.castShadow = true;
  torso.receiveShadow = true;
  const skeleton = new THREE.Skeleton(boneList);
  torso.add(hips);
  torso.bind(skeleton);
  root.add(torso);

  const skinMaterial = new THREE.MeshStandardMaterial({ color: skin, roughness: 0.68 });
  const trouserMaterial = new THREE.MeshStandardMaterial({ color: trousers, roughness: 0.82 });

  const attachCapsule = (name, bone, length, radius, material, offsetY = -length / 2) => {
    const geometry = new THREE.CapsuleGeometry(radius, Math.max(0.02, length - radius * 2), 5, 12);
    const mesh = new THREE.Mesh(geometry, material);
    mesh.name = name;
    mesh.position.y = offsetY;
    mesh.castShadow = true;
    mesh.receiveShadow = true;
    bone.add(mesh);
    return mesh;
  };

  attachCapsule('LeftUpperArmMesh', leftUpperArm, 0.37, 0.085, skinMaterial);
  attachCapsule('LeftLowerArmMesh', leftLowerArm, 0.34, 0.068, skinMaterial);
  attachCapsule('RightUpperArmMesh', rightUpperArm, 0.37, 0.085, skinMaterial);
  attachCapsule('RightLowerArmMesh', rightLowerArm, 0.34, 0.068, skinMaterial);
  attachCapsule('LeftThighMesh', leftUpperLeg, 0.49, 0.12, trouserMaterial);
  attachCapsule('LeftShinMesh', leftLowerLeg, 0.47, 0.085, trouserMaterial);
  attachCapsule('RightThighMesh', rightUpperLeg, 0.49, 0.12, trouserMaterial);
  attachCapsule('RightShinMesh', rightLowerLeg, 0.47, 0.085, trouserMaterial);
  attachCapsule('LeftHandMesh', leftHand, 0.15, 0.065, skinMaterial, -0.05);
  attachCapsule('RightHandMesh', rightHand, 0.15, 0.065, skinMaterial, -0.05);
  attachCapsule('LeftFootMesh', leftFoot, 0.23, 0.075, trouserMaterial, -0.015);
  attachCapsule('RightFootMesh', rightFoot, 0.23, 0.075, trouserMaterial, -0.015);

  const headMesh = new THREE.Mesh(
    new THREE.SphereGeometry(0.255, 32, 24),
    skinMaterial
  );
  headMesh.name = 'HeadMesh';
  headMesh.scale.set(0.88, 1.12, 0.9);
  headMesh.position.y = 0.02;
  headMesh.castShadow = true;
  head.add(headMesh);

  // First facial pass: layered features attached to the head bone so they
  // follow head movement. These are deliberately separate meshes for later
  // eye, mouth and hairstyle customisation.
  const faceMaterial = new THREE.MeshStandardMaterial({ color: '#fff1df', roughness: 0.48 });
  const irisMaterial = new THREE.MeshStandardMaterial({ color: '#56372a', roughness: 0.35 });
  const pupilMaterial = new THREE.MeshStandardMaterial({ color: '#17131a', roughness: 0.2 });
  const browMaterial = new THREE.MeshStandardMaterial({ color: '#33221f', roughness: 0.9 });
  const lipMaterial = new THREE.MeshStandardMaterial({ color: '#985b58', roughness: 0.65 });
  const hairMaterial = new THREE.MeshStandardMaterial({ color: options.hair || '#2b201e', roughness: 0.88 });
  const addFaceSphere = (name, geometry, material, position, scale3) => {
    const mesh = new THREE.Mesh(geometry, material);
    mesh.name = name;
    mesh.position.set(...position);
    mesh.scale.set(...scale3);
    mesh.castShadow = true;
    head.add(mesh);
    return mesh;
  };
  for (const side of [-1, 1]) {
    addFaceSphere('EyeWhite' + side, new THREE.SphereGeometry(0.052, 20, 16), faceMaterial, [side * 0.092, 0.065, 0.205], [1.0, 0.78, 0.55]);
    addFaceSphere('Iris' + side, new THREE.SphereGeometry(0.025, 16, 12), irisMaterial, [side * 0.092, 0.064, 0.232], [1, 1, 0.55]);
    addFaceSphere('Pupil' + side, new THREE.SphereGeometry(0.012, 12, 10), pupilMaterial, [side * 0.092, 0.064, 0.243], [1, 1, 0.5]);
    addFaceSphere('Brow' + side, new THREE.SphereGeometry(0.055, 16, 12), browMaterial, [side * 0.095, 0.137, 0.195], [1.15, 0.22, 0.3]);
    addFaceSphere('Ear' + side, new THREE.SphereGeometry(0.052, 16, 12), skinMaterial, [side * 0.225, -0.005, 0], [0.55, 1.25, 0.75]);
  }
  addFaceSphere('NoseBridge', new THREE.SphereGeometry(0.045, 16, 12), skinMaterial, [0, 0.015, 0.218], [0.62, 1.55, 0.72]);
  addFaceSphere('NoseTip', new THREE.SphereGeometry(0.043, 16, 12), skinMaterial, [0, -0.045, 0.245], [1.0, 0.72, 0.85]);
  addFaceSphere('Mouth', new THREE.SphereGeometry(0.055, 16, 12), lipMaterial, [0, -0.125, 0.205], [1.15, 0.22, 0.35]);
  addFaceSphere('HairCap', new THREE.SphereGeometry(0.258, 24, 18), hairMaterial, [0, 0.205, -0.005], [1.02, 0.56, 1.0]);
  if (hairStyle === 'fringe' || hairStyle === 'short') {
    addFaceSphere('HairFringe', new THREE.SphereGeometry(0.17, 20, 14), hairMaterial, [0, 0.145, 0.17], [1.1, 0.36, 0.45]);
  }
  if (hairStyle === 'curly') {
    for (let i = 0; i < 13; i++) {
      const a = (i / 13) * Math.PI * 2;
      addFaceSphere('Curl' + i, new THREE.SphereGeometry(0.075, 12, 10), hairMaterial,
        [Math.cos(a) * 0.19, 0.19 + Math.sin(a) * 0.055, Math.sin(a) * 0.19],
        [1, 1, 1]);
    }
  }
  if (hairStyle === 'long') {
    for (const side of [-1, 1]) {
      const lock = addFaceSphere('LongHair' + side, new THREE.SphereGeometry(0.105, 16, 12), hairMaterial,
        [side * 0.205, -0.12, -0.015], [0.9, 2.25, 0.95]);
    }
  }
  if (hairStyle === 'ponytail') {
    addFaceSphere('Ponytail', new THREE.SphereGeometry(0.105, 16, 12), hairMaterial, [0, -0.015, -0.27], [0.9, 1.8, 0.9]);
  }

  const faceParts = {};
  head.traverse(obj => { if (obj.isMesh) faceParts[obj.name] = obj; });
  let currentExpression = 'neutral';
  const setExpression = (name = 'neutral') => {
    currentExpression = name;
    const mouth = faceParts.Mouth;
    const leftBrow = faceParts.Brow-1;
    const rightBrow = faceParts.Brow1;
    if (mouth) {
      mouth.scale.y = name === 'happy' ? 0.34 : name === 'sad' ? 0.16 : name === 'surprised' ? 0.75 : 0.22;
      mouth.scale.x = name === 'happy' ? 1.45 : name === 'surprised' ? 0.7 : 1.15;
    }
    if (leftBrow && rightBrow) {
      leftBrow.rotation.z = name === 'sad' ? -0.18 : name === 'angry' ? 0.22 : 0;
      rightBrow.rotation.z = name === 'sad' ? 0.18 : name === 'angry' ? -0.22 : 0;
    }
  };

  const bindPose = () => {
    Object.values(bones).forEach(b => b.rotation.set(0, 0, 0));
  };

  const motions = {
    idle(time) {
      bindPose();
      spine.rotation.x = Math.sin(time * 1.8) * 0.018;
      head.rotation.y = Math.sin(time * 0.7) * 0.045;
    },
    walk(time) {
      bindPose();
      leftUpperArm.rotation.x = Math.sin(time * 6) * 0.48;
      rightUpperArm.rotation.x = -Math.sin(time * 6) * 0.48;
      leftUpperLeg.rotation.x = -Math.sin(time * 6) * 0.58;
      rightUpperLeg.rotation.x = Math.sin(time * 6) * 0.58;
      leftLowerLeg.rotation.x = Math.max(0, Math.sin(time * 6 + 1)) * -0.65;
      rightLowerLeg.rotation.x = Math.max(0, Math.sin(time * 6 + 1 + Math.PI)) * -0.65;
    },
    wave(time) {
      bindPose();
      rightUpperArm.rotation.z = -1.15;
      rightLowerArm.rotation.z = -0.45 + Math.sin(time * 7) * 0.45;
      head.rotation.y = -0.12;
    },
    talk(time) {
      bindPose();
      head.rotation.y = Math.sin(time * 3.4) * 0.045;
      spine.rotation.x = Math.sin(time * 4.5) * 0.012;
    },
    dance(time) {
      bindPose();
      spine.rotation.z = Math.sin(time * 3) * 0.14;
      leftUpperArm.rotation.z = Math.sin(time * 5) * 0.65;
      rightUpperArm.rotation.z = -Math.sin(time * 5) * 0.65;
      leftUpperLeg.rotation.x = Math.sin(time * 5) * 0.45;
      rightUpperLeg.rotation.x = -Math.sin(time * 5) * 0.45;
    }
  };

  root.userData.paulRig = {
    bones, skeleton, torso, headMesh, faceParts,
    setExpression,
    get expression() { return currentExpression; },
    playMotion(name, time = 0) { (motions[name] || motions.idle)(time); },
    reset: bindPose,
    motions: Object.keys(motions)
  };
  return root;
}
