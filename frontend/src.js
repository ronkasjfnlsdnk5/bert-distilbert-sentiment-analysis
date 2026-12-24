import './style.css';
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { Client } from '@gradio/client';

const sceneRoot = document.querySelector('#scene');
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(45, sceneRoot.clientWidth / sceneRoot.clientHeight, 0.1, 100);
camera.position.set(0, 2.8, 8);
const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.setSize(sceneRoot.clientWidth, sceneRoot.clientHeight);
sceneRoot.appendChild(renderer.domElement);
const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
controls.autoRotate = true;
controls.autoRotateSpeed = 0.5;
scene.add(new THREE.AmbientLight(0xffffff, 1.2));
const light = new THREE.PointLight(0x8bdfff, 35, 30); light.position.set(2, 5, 5); scene.add(light);

function makeModel(color, x, radius) {
  const group = new THREE.Group();
  const core = new THREE.Mesh(new THREE.IcosahedronGeometry(radius, 2),
    new THREE.MeshStandardMaterial({color, metalness:.35, roughness:.25, wireframe:false}));
  group.add(core);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(radius*1.45, .018, 8, 100),
    new THREE.MeshBasicMaterial({color, transparent:true, opacity:.8}));
  ring.rotation.x = Math.PI/2.5; group.add(ring);
  const points = new THREE.Points(new THREE.BufferGeometry().setFromPoints(
    Array.from({length:90},()=>new THREE.Vector3((Math.random()-.5)*3,(Math.random()-.5)*3,(Math.random()-.5)*3))),
    new THREE.PointsMaterial({color, size:.025}));
  group.add(points); group.position.x=x; group.userData.ring=ring; return group;
}
const bert = makeModel(0x70d9ff,-1.8,.85);
const distil = makeModel(0xbd91ff,1.8,.68);
scene.add(bert,distil);
const floor = new THREE.GridHelper(12,24,0x274665,0x172c45); floor.position.y=-1.5; scene.add(floor);

function animate(){
  requestAnimationFrame(animate);
  bert.rotation.y += .003; distil.rotation.y -= .004;
  bert.userData.ring.rotation.z += .004; distil.userData.ring.rotation.z -= .005;
  controls.update(); renderer.render(scene,camera);
}
animate();
new ResizeObserver(()=>{
  const w=sceneRoot.clientWidth,h=sceneRoot.clientHeight;
  camera.aspect=w/h; camera.updateProjectionMatrix(); renderer.setSize(w,h);
}).observe(sceneRoot);

const button=document.querySelector('#analyze');
const status=document.querySelector('#status');
const spaceId=import.meta.env.VITE_SPACE_ID;

button.addEventListener('click', async()=>{
  const text=document.querySelector('#sentence').value.trim();
  if(!text){status.textContent='Please enter a sentence first.';return;}
  if(!spaceId){status.textContent='Set VITE_SPACE_ID in frontend/.env and restart the dev server.';return;}
  button.disabled=true; status.textContent='Calling both models…';
  try{
    const client=await Client.connect(spaceId);
    const response=await client.predict('/predict',[text]);
    const data=response.data?.[0] ?? response.data;
    const result=typeof data==='string'?JSON.parse(data):data;
    show('bert',result.BERT);
    show('distil',result.DistilBERT);
    status.textContent='Live response received from your Hugging Face Space.';
  }catch(error){
    console.error(error);
    status.textContent='API request failed. Check the Space is public, running, and exposes /predict.';
  }finally{button.disabled=false;}
});
function show(prefix,result){
  if(!result)return;
  document.querySelector(`#${prefix}-label`).textContent=result.label;
  document.querySelector(`#${prefix}-meta`).textContent=
    `Confidence: ${(result.confidence*100).toFixed(1)}% · Inference: ${result.latency_ms} ms`;
}
