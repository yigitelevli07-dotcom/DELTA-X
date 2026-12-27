import * as THREE from 'three';
let loaderPromise;
async function getLoader() {
  if (!loaderPromise) loaderPromise = import('https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/loaders/GLTFLoader.js')
    .then(({ GLTFLoader }) => new GLTFLoader());
  return loaderPromise;
}

/**
 * Loads a Blender-exported GLB and normalizes it around its ground-level center.
 * fitSize is the desired size of the model's longest dimension, in game units.
 */
export async function loadBlenderModel(url, { fitSize = 1, position = [0, 0, 0], rotation = [0, 0, 0] } = {}) {
  try {
    const loader = await getLoader();
    const gltf = await loader.loadAsync(url);
    const model = gltf.scene;
    model.updateMatrixWorld(true);

    const bounds = new THREE.Box3().setFromObject(model);
    const size = bounds.getSize(new THREE.Vector3());
    const center = bounds.getCenter(new THREE.Vector3());
    const largestDimension = Math.max(size.x, size.y, size.z);
    const factor = largestDimension > 0 ? fitSize / largestDimension : 1;

    model.scale.multiplyScalar(factor);
    model.position.x -= center.x * factor;
    model.position.y -= bounds.min.y * factor;
    model.position.z -= center.z * factor;

    model.traverse((object) => {
      if (!object.isMesh) return;
      object.castShadow = true;
      object.receiveShadow = true;
      if (object.material) {
        const materials = Array.isArray(object.material) ? object.material : [object.material];
        materials.forEach((material) => {
          if ('envMapIntensity' in material) material.envMapIntensity = 1;
        });
      }
    });

    const root = new THREE.Group();
    root.add(model);
    root.position.set(...position);
    root.rotation.set(...rotation);
    return root;
  } catch (error) {
    console.info('[SANAYİ SİMULATOR] GLB model yüklenemedi; mevcut 3D model kullanılacak:', url, error);
    return null;
  }
}
