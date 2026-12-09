import * as T from './three.module.js';

const host = document.querySelector('[data-landscape]');
if (host) {
  try { createLandscape(); } catch (error) {
    console.warn('Landscape preview:', error);
    host.dataset.render = 'fallback';
    document.querySelectorAll('[data-scene-mode], [data-turn]').forEach(button => { button.disabled = true; });
  }
}

function createLandscape() {
  const renderer = new T.WebGLRenderer({ alpha: true, antialias: true, powerPreference: 'low-power' });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 1.6));
  renderer.setSize(host.clientWidth, host.clientHeight, false);
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = T.PCFSoftShadowMap;
  renderer.toneMapping = T.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.35;
  const scene = new T.Scene();
  const camera = new T.OrthographicCamera(-10, 10, 8, -8, .1, 100);
  camera.position.set(15, 15, 19);
  camera.lookAt(0, .7, 0);
  const model = new T.Group();
  scene.add(model);
  scene.add(new T.HemisphereLight(0xfffdf2, 0x595c78, 2.5));
  const sun = new T.DirectionalLight(0xfff0cf, 3);
  sun.position.set(-7, 13, 8);
  sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, { left: -12, right: 12, top: 12, bottom: -12 });
  sun.shadow.normalBias = .03;
  scene.add(sun);
  const fill = new T.DirectionalLight(0xc6d6ff, 1.6);
  fill.position.set(8, 5, -4);
  scene.add(fill);
  const materials = {
    asphalt: new T.MeshStandardMaterial({ color: 0x5a6070, roughness: .95 }),
    marking: new T.MeshStandardMaterial({ color: 0xf4eddc }),
    conduit: new T.MeshStandardMaterial({ color: 0xf0aa32, metalness: .15, roughness: .5 }),
    pipe: new T.MeshStandardMaterial({ color: 0x4389ab, roughness: .6 }),
    foundation: new T.MeshStandardMaterial({ color: 0xe1dfd6, roughness: .86 }),
    edge: new T.MeshStandardMaterial({ color: 0xb6b3a9, roughness: .9 }),
    grass: new T.MeshStandardMaterial({ color: 0x71925c, roughness: .95 }),
    hedge: new T.MeshStandardMaterial({ color: 0x345c3d, roughness: .95 }),
    leaf: new T.MeshStandardMaterial({ color: 0x597e49, roughness: .95 }),
    lightLeaf: new T.MeshStandardMaterial({ color: 0x82a264, roughness: .95 }),
    bark: new T.MeshStandardMaterial({ color: 0x74604d }),
    path: new T.MeshStandardMaterial({ color: 0xf0e7d4, roughness: .9 }),
    navy: new T.MeshStandardMaterial({ color: 0x332559, roughness: .65 }),
    glass: new T.MeshStandardMaterial({ color: 0x88b5b3, metalness: .2, roughness: .2 }),
    gold: new T.MeshStandardMaterial({ color: 0xe2a338, roughness: .4 }),
    flowers: new T.MeshStandardMaterial({ color: 0xb87964 }),
  };
  const groups = Object.fromEntries(['landscape', 'civil', 'electrical'].map(key => {
    const group = new T.Group();
    model.add(group);
    return [key, group];
  }));
  function mesh(geometry, material, x, y, z, group = groups.civil) {
    const object = new T.Mesh(geometry, material);
    object.position.set(x, y, z);
    object.castShadow = true;
    object.receiveShadow = true;
    group.add(object);
    object.material = material.clone();
    object.userData.originalColor = object.material.color.clone();
    return object;
  }
  function box(width, height, depth, material, x, y, z, group) {
    return mesh(new T.BoxGeometry(width, height, depth), material, x, y, z, group);
  }
  box(16.2, .55, 12.1, materials.foundation, .5, -.42, .8, model);
  box(16.22, .09, 12.12, materials.edge, .5, -.16, .8, model);
  box(12.65, .12, 8.65, materials.grass, 0, -.05, 0, groups.landscape);
  box(1.05, .1, 8.7, materials.path, -.6, .03, 0);
  box(12.8, .1, .9, materials.path, 0, .035, 1.55);
  for (let x = -5.7; x < 5.8; x += .48) box(.025, .015, .87, materials.edge, x, .09, 1.55);
  for (let z = -3.9; z < 4; z += .47) box(1.02, .015, .02, materials.edge, -.6, .09, z);
  // A perimeter road and driveway connect the pavilion to the wider site.
  box(15.7, .1, 1.55, materials.asphalt, .5, -.045, 5.25);
  box(1.55, .1, 9.45, materials.asphalt, 7.2, -.045, -.25);
  box(1.25, .09, 3.25, materials.path, 3.5, .015, 2.85);
  for (let x = -6.6; x < 8; x += 1.1) box(.53, .012, .045, materials.marking, x, .013, 5.25);
  for (let z = -4.5; z < 4.8; z += 1.1) box(.045, .012, .53, materials.marking, 7.2, .013, z);
  box(15.7, .13, .18, materials.path, .5, .005, 4.4);
  box(.18, .13, 9.6, materials.path, 6.35, .005, -.25);
  // A service trench reveals utility routes only in their selected discipline.
  const utilities = new T.Group();
  model.add(utilities);
  box(14.3, .24, .6, materials.navy, .3, -.27, 6.28, utilities);
  function route(points, material, group, radius = .055) {
    const path = new T.CurvePath();
    for (let i = 1; i < points.length; i++) {
      path.add(new T.LineCurve3(new T.Vector3(...points[i-1]),new T.Vector3(...points[i])));
    }
    return mesh(new T.TubeGeometry(path,64,radius,8,false),material,0,0,0,group);
  }
  const waterRoute = new T.Group();
  const cableRoute = new T.Group();
  utilities.add(waterRoute,cableRoute);
  route([[-6.5,-.1,6.17],[5.5,-.1,6.17],[5.5,-.1,3.9]],materials.pipe,waterRoute,.075);
  route([[-6.5,-.1,6.42],[6.7,-.1,6.42],[6.7,-.1,-3.3]],materials.conduit,cableRoute,.055);
  for (const x of [-4.3,0,4.3]) {
    route([[x,-.1,6.42],[x,.02,4.1]],materials.conduit,cableRoute,.035);
  }
  for (const x of [-4.3,0,4.3]) box(.35,.045,.35,materials.edge,x,.09,4.02);
  // A pavilion, foundations and paved approach demonstrate the civil capability.
  box(3.7, .22, 2.9, materials.foundation, 2.7, .12, -1.8);
  box(3.2, 1.5, 2.3, materials.foundation, 2.7, .95, -1.8);
  box(3.22, .95, .035, materials.glass, 2.7, 1, -.63);
  for (const x of [1.35, 2.25, 3.15, 4.05]) box(.05, 1.03, .06, materials.navy, x, 1, -.6);
  box(3.9, .16, 3, materials.navy, 2.7, 1.81, -1.6);
  for (const x of [1.1, 4.3]) box(.1, 1.55, .1, materials.navy, x, .95, -.28);
  // Solar modules make the small electrical layer legible at a glance.
  for (let i = 0; i < 3; i++) {
    box(.8, .045, 1.3, materials.navy, 1.65 + i * .95, 1.93, -1.8, groups.electrical);
    for (let j = 0; j < 4; j++) box(.75, .012, .014, materials.glass, 1.65 + i * .95, 1.963, -2.25 + j * .3, groups.electrical);
  }
  // Tree crowns use several overlapping volumes instead of repeated identical cones.
  function tree(x, z, height, variant) {
    mesh(new T.CylinderGeometry(.08, .12, height * .7, 9), materials.bark, x, height * .35, z, groups.landscape);
    const crown = mesh(new T.IcosahedronGeometry(.65, 2), materials.leaf, x, height * .68, z, groups.landscape);
    crown.scale.set(.95, 1.2 + variant * .12, .9);
    mesh(new T.IcosahedronGeometry(.49, 2), materials.lightLeaf, x - .3, height * .87, z + .1, groups.landscape);
    mesh(new T.IcosahedronGeometry(.48, 2), materials.hedge, x + .28, height * .64, z - .1, groups.landscape);
  }
  [[-5,-3,2.7],[-3.5,-2.5,2.1],[-5.2,.1,2.4],[-4.5,3.1,2.3],[5.2,2.9,2.4],[4.1,3.4,1.9],[.3,-3.4,2.4]].forEach(([x,z,h],i) => tree(x,z,h,i%3));
  for (let x = -5.5; x <= -.9; x += .4) {
    const hedge = mesh(new T.SphereGeometry(.25, 12, 8), materials.hedge, x, .25, -3.9, groups.landscape);
    hedge.scale.y = 1.3;
  }
  for (let i = 0; i < 23; i++) mesh(new T.IcosahedronGeometry(.09, 1), i%2 ? materials.flowers : materials.gold, -5.55 + i*.19, .17, 2.27, groups.landscape);
  // Water and seating form a compact garden courtyard.
  box(2.3, .16, 1.35, materials.path, 2.55, .1, 2.95);
  box(2.08, .035, 1.13, materials.glass, 2.55, .195, 2.95, groups.landscape);
  for (const [x,z] of [[-3, .5], [.9, 3.1]]) {
    box(1.3, .1, .4, materials.bark, x, .42, z);
    for (const dx of [-.48,.48]) box(.07, .4, .3, materials.navy, x+dx, .2, z);
  }
  // Timber pergola, deliberately open so the planting remains visible.
  for (const x of [-3.7,-2]) for (const z of [-1.9,-.6]) box(.08, 1.8, .08, materials.bark, x, .9, z);
  for (let i=0;i<7;i++) box(.07,.1,1.7,materials.bark,-3.8+i*.32,1.8,-1.25);
  const lamps = [];
  const lightBeams = new T.Group();
  model.add(lightBeams);
  for (const [x,z] of [[-1.5,-2.4],[-1.5,.9],[-1.5,3.4],[4.9,.9]]) {
    box(.055,1.2,.055,materials.navy,x,.6,z,groups.electrical);
    const bulb = new T.MeshStandardMaterial({color:0xffe0a0,emissive:0xe5a541,emissiveIntensity:.3});
    box(.22,.09,.18,bulb,x,1.22,z,groups.electrical);
    lamps.push(groups.electrical.children.at(-1).material);
  }
  // Streetlights make the electrical scope visible along the road, not just in the garden.
  for (const [x,z] of [[-4.3,4.1],[0,4.1],[4.3,4.1],[6.1,-3.3],[6.1,.2]]) {
    box(.075,2.2,.075,materials.navy,x,1.1,z,groups.electrical);
    box(.075,.07,.65,materials.navy,x,2.15,z+.28,groups.electrical);
    const material = new T.MeshStandardMaterial({color:0xffdf91,emissive:0xffb74c,emissiveIntensity:.15});
    box(.32,.08,.3,material,x,2.12,z+.52,groups.electrical);
    lamps.push(groups.electrical.children.at(-1).material);
    const beam = new T.Mesh(new T.ConeGeometry(.5,1.85,24,1,true),
      new T.MeshBasicMaterial({color:0xffd078,transparent:true,opacity:.13,depthWrite:false,side:T.DoubleSide}));
    beam.position.set(x,1.1,z+.52);
    lightBeams.add(beam);
    const glow = new T.PointLight(0xffc05c,0,2.2,2);
    glow.position.set(x,1.85,z+.52);
    lightBeams.add(glow);
  }
  // A low planting bed adds depth and makes the landscape highlight easy to follow.
  box(3.7,.16,.75,materials.bark,-3.35,.07,3.25,groups.landscape);
  for (let i=0;i<16;i++) {
    const shrub=mesh(new T.IcosahedronGeometry(.22,1),i%2?materials.lightLeaf:materials.hedge,-5+i*.22,.32,3.25,groups.landscape);
    shrub.scale.set(.85,1.2,.9);
    mesh(new T.IcosahedronGeometry(.075,1),i%3?materials.gold:materials.flowers,-5+i*.22,.57,3.25,groups.landscape);
  }
  const landscapeRings = new T.Group();
  model.add(landscapeRings);
  for (const [x,z] of [[-5,-3],[-3.5,-2.5],[-5.2,.1],[-4.5,3.1],[5.2,2.9],[4.1,3.4],[.3,-3.4]]) {
    const ring = new T.Mesh(new T.RingGeometry(.66,.72,32),new T.MeshBasicMaterial({color:0x76b756,side:T.DoubleSide}));
    ring.rotation.x=-Math.PI/2;
    ring.position.set(x,.035,z);
    landscapeRings.add(ring);
  }
  const civilOutline = new T.LineSegments(new T.EdgesGeometry(new T.BoxGeometry(4,1.9,3.15)),
    new T.LineBasicMaterial({color:0x8570c7}));
  civilOutline.position.set(2.7,.95,-1.65);
  model.add(civilOutline);

  const floor = new T.Mesh(new T.PlaneGeometry(200,200), new T.ShadowMaterial({opacity:.1}));
  floor.rotation.x = -Math.PI/2;
  floor.position.y = -.72;
  floor.receiveShadow = true;
  scene.add(floor);
  const canvas = renderer.domElement;
  canvas.tabIndex = 0;
  canvas.setAttribute('role','img');
  canvas.setAttribute('aria-label','Concept landscape model. Drag horizontally or use the arrow keys to rotate. Press zero to reset.');
  canvas.style.touchAction = 'pan-y';
  host.append(canvas);
  host.dataset.render = '3d';
  let angle = -.12;
  let mode = 'overview';
  let pointer = null;
  let previousX = 0;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  function render() {
    const width = host.clientWidth, height = host.clientHeight;
    if (!width || !height || document.hidden) return;
    const aspect = width / height;
    const vertical = Math.max(7.6, 10/aspect);
    camera.left = -vertical*aspect; camera.right = vertical*aspect;
    camera.top = vertical; camera.bottom = -vertical;
    camera.updateProjectionMatrix();
    model.rotation.y = angle;
    renderer.setSize(width,height,false);
    renderer.render(scene,camera);
  }
  const copy = {
    overview: 'Explore the site by discipline. This model illustrates our service capabilities.',
    landscape: 'Highlighted: trees, hedges, planting beds, lawn and garden water feature.',
    civil: 'Highlighted: the pavilion, foundations, access roads, paving and water pipeline.',
    electrical: 'Highlighted: streetlights, garden lighting, rooftop modules and underground cable conduits.',
  };
  function highlight(selected) {
    mode=selected;
    host.dataset.highlight=selected;
    for (const [key,group] of Object.entries(groups)) {
      group.position.y=0;
      group.traverse(object=>{
        if (!object.isMesh) return;
        const material=object.material;
        material.color.copy(object.userData.originalColor);
        const active=key===selected;
        if (selected!=='overview' && !active) {
          material.color.lerp(new T.Color(0xc9cbd0),.78);
          material.emissive.set(0x000000);
          material.emissiveIntensity=0;
        } else {
          if(active) material.color.lerp(new T.Color(key==='landscape'?0x3d8c32:key==='civil'?0x675099:0xf1a31f),key==='electrical'?.65:.24);
          material.emissive.set(active ? (key==='landscape'?0x4a8738:key==='civil'?0x55418b:0xe8a332) : 0x000000);
          material.emissiveIntensity=active?.08:0;
        }
      });
    }
    utilities.visible=selected==='civil'||selected==='electrical';
    waterRoute.visible=selected==='civil';
    cableRoute.visible=selected==='electrical';
    landscapeRings.visible=selected==='landscape';
    civilOutline.visible=selected==='civil';
    lightBeams.visible=selected==='electrical';
    lightBeams.children.forEach(object=>{if(object.isPointLight)object.intensity=selected==='electrical'?.8:0;});
    lamps.forEach(material=>{
      material.emissive.set(selected==='electrical'?0xffc65c:0x000000);
      material.emissiveIntensity=selected==='electrical'?2:0;
    });
    document.querySelectorAll('[data-scene-mode]').forEach(button=>button.setAttribute('aria-pressed',String(button.dataset.sceneMode===selected)));
    document.querySelector('#scene-description').textContent=copy[selected];
    render();
  }
  document.querySelectorAll('[data-scene-mode]').forEach(button=>button.addEventListener('click',()=>highlight(button.dataset.sceneMode)));
  canvas.addEventListener('pointerdown', event => {
    if (!event.isPrimary || event.button!==0) return;
    pointer = event.pointerId; previousX = event.clientX;
    canvas.setPointerCapture(pointer);
  });
  canvas.addEventListener('pointermove', event => {
    if (event.pointerId!==pointer) return;
    angle += (event.clientX-previousX)*.008; previousX = event.clientX;
    render();
  });
  canvas.addEventListener('lostpointercapture', () => { pointer = null; });
  canvas.addEventListener('keydown', event => {
    if (!['ArrowLeft','ArrowRight','0'].includes(event.key)) return;
    event.preventDefault();
    angle = event.key==='0' ? -.12 : angle+(event.key==='ArrowLeft' ? -.2 : .2);
    render();
  });
  document.querySelectorAll('[data-turn]').forEach(button => button.addEventListener('click', () => {
    angle = button.dataset.turn==='reset' ? -.12 : angle + (button.dataset.turn==='left' ? -.2 : .2);
    if(button.dataset.turn==='reset') highlight('overview');
    render();
  }));
  new ResizeObserver(render).observe(host);
  document.addEventListener('visibilitychange',render);
  canvas.addEventListener('webglcontextlost', event => {
    event.preventDefault(); host.dataset.render='fallback'; canvas.remove();
    document.querySelectorAll('[data-scene-mode],[data-turn]').forEach(button=>{button.disabled=true;});
  });
  // A single entrance turn, suppressed when reduced motion is requested.
  if (!reduced.matches) {
    const start = performance.now();
    function enter(now) {
      const progress = Math.min(1,(now-start)/1000);
      if (pointer===null) angle = -.3 + .18*(1-Math.pow(1-progress,3));
      render();
      if (progress<1 && pointer===null && !document.hidden) requestAnimationFrame(enter);
    }
    requestAnimationFrame(enter);
  }
  highlight('overview');
}
