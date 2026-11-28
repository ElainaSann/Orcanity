<script setup lang="ts">
import * as THREE from 'three'

const containerRef = ref<HTMLElement | null>(null)

let animationFrameId: number | null = null
let renderer: THREE.WebGLRenderer | null = null
let resizeObserver: ResizeObserver | null = null

// Simplified real [lon, lat] polygons for major Indonesian islands
const islands: Array<{ name: string, coords: [number, number][] }> = [
  {
    name: 'Sumatra',
    coords: [
      [95.3, 5.5], [97.5, 4.9], [99.8, 3.3], [102.2, 1.5], [104.2, -0.2],
      [105.9, -2.2], [105.7, -5.8], [104.5, -5.9], [102.2, -3.8], [100.3, -1.0],
      [98.5, 1.5], [96.2, 4.1]
    ]
  },
  {
    name: 'Java',
    coords: [
      [105.4, -6.1], [106.9, -6.0], [108.6, -6.7], [110.5, -6.6], [112.8, -7.1],
      [114.4, -7.8], [114.3, -8.6], [111.8, -8.3], [109.0, -7.8], [106.4, -7.2],
      [105.2, -6.8]
    ]
  },
  {
    name: 'BaliNusa',
    coords: [
      [114.5, -8.1], [115.6, -8.3], [115.5, -8.8], [114.6, -8.4]
    ]
  },
  {
    name: 'LombokSumbawa',
    coords: [
      [116.0, -8.3], [117.5, -8.4], [119.0, -8.5], [118.8, -8.9], [116.2, -8.9]
    ]
  },
  {
    name: 'FloresTimor',
    coords: [
      [119.8, -8.4], [122.9, -8.2], [123.0, -8.7], [120.0, -8.9]
    ]
  },
  {
    name: 'Timor',
    coords: [
      [123.5, -10.2], [125.2, -9.0], [127.0, -8.4], [126.2, -9.2], [124.2, -10.3]
    ]
  },
  {
    name: 'Kalimantan',
    coords: [
      [108.9, 1.8], [110.2, 1.4], [112.0, 2.5], [114.2, 3.8], [116.8, 4.2],
      [118.6, 4.1], [117.8, 1.2], [117.5, -1.1], [116.2, -3.5], [114.5, -3.7],
      [111.8, -3.4], [110.0, -2.8], [109.2, -0.5]
    ]
  },
  {
    name: 'Sulawesi',
    coords: [
      [119.4, -5.5], [119.6, -3.5], [118.9, -1.2], [120.5, 0.8], [123.0, 1.0],
      [125.1, 1.6], [124.5, 0.4], [122.2, 0.3], [121.6, -1.1], [123.2, -1.5],
      [121.8, -2.5], [122.9, -4.4], [121.8, -4.8], [120.4, -3.2], [120.2, -5.5]
    ]
  },
  {
    name: 'Maluku',
    coords: [
      [127.4, 1.8], [128.6, 1.5], [128.2, -0.5], [127.3, 0.2]
    ]
  },
  {
    name: 'Seram',
    coords: [
      [128.0, -2.9], [130.6, -3.2], [130.4, -3.8], [128.1, -3.6]
    ]
  },
  {
    name: 'Papua',
    coords: [
      [130.9, -1.2], [132.5, -0.5], [134.1, -1.2], [135.5, -2.5], [137.8, -1.8],
      [140.9, -2.6], [140.9, -8.4], [138.2, -8.2], [136.5, -5.2], [134.2, -4.2],
      [132.4, -2.9], [131.0, -2.1]
    ]
  }
]

// Network hub cities [lon, lat]
const hubs: Array<{ name: string, coords: [number, number] }> = [
  { name: 'Banda Aceh', coords: [95.32, 5.55] },
  { name: 'Medan', coords: [98.67, 3.59] },
  { name: 'Palembang', coords: [104.75, -2.99] },
  { name: 'Jakarta', coords: [106.85, -6.21] },
  { name: 'Bandung', coords: [107.61, -6.91] },
  { name: 'Semarang', coords: [110.42, -6.97] },
  { name: 'Surabaya', coords: [112.75, -7.25] },
  { name: 'Denpasar', coords: [115.22, -8.65] },
  { name: 'Pontianak', coords: [109.34, -0.02] },
  { name: 'Banjarmasin', coords: [114.59, -3.32] },
  { name: 'Balikpapan', coords: [116.83, -1.24] },
  { name: 'Makassar', coords: [119.43, -5.14] },
  { name: 'Manado', coords: [124.84, 1.47] },
  { name: 'Ambon', coords: [128.18, -3.70] },
  { name: 'Sorong', coords: [131.26, -0.88] },
  { name: 'Jayapura', coords: [140.72, -2.53] }
]

const connections: Array<[number, number]> = [
  [0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7],
  [3, 8], [8, 9], [9, 10], [6, 9], [6, 11], [10, 11],
  [11, 12], [11, 13], [12, 14], [13, 14], [14, 15],
  [3, 11], [1, 8], [7, 11], [10, 12], [3, 10]
]

const CENTER_LON = 118
const CENTER_LAT = -2.2
const SCALE = 0.24

function project([lon, lat]: [number, number]): [number, number] {
  return [(lon - CENTER_LON) * SCALE, (lat - CENTER_LAT) * SCALE]
}

onMounted(() => {
  const el = containerRef.value
  if (!el) return

  const width = el.clientWidth || 560
  const height = el.clientHeight || 420

  const scene = new THREE.Scene()

  const camera = new THREE.PerspectiveCamera(42, width / height, 0.1, 100)
  camera.position.set(0, -6.4, 7.6)
  camera.lookAt(0, 0.2, 0)

  renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true })
  renderer.setSize(width, height)
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2))
  el.appendChild(renderer.domElement)

  // Lighting
  const ambientLight = new THREE.AmbientLight(0xffffff, 0.85)
  scene.add(ambientLight)

  const dirLight = new THREE.DirectionalLight(0xffffff, 1.1)
  dirLight.position.set(4, -6, 10)
  scene.add(dirLight)

  const redGlowLight = new THREE.PointLight(0xef4444, 1.4, 20)
  redGlowLight.position.set(0, 0, 4)
  scene.add(redGlowLight)

  // Root group for Indonesia map & network threads
  const mapGroup = new THREE.Group()
  mapGroup.rotation.x = -0.18
  scene.add(mapGroup)

  // Subtle base grid
  const gridHelper = new THREE.GridHelper(14, 22, 0xfecaca, 0xf4f4f5)
  gridHelper.rotation.x = Math.PI / 2
  gridHelper.position.z = -0.05
  mapGroup.add(gridHelper)

  // Extrude Indonesian islands in red
  const islandMaterial = new THREE.MeshStandardMaterial({
    color: 0xdc2626,
    emissive: 0x7f1d1d,
    emissiveIntensity: 0.35,
    roughness: 0.35,
    metalness: 0.15
  })

  const wireMaterial = new THREE.LineBasicMaterial({
    color: 0xfca5a5,
    transparent: true,
    opacity: 0.55
  })

  islands.forEach((island) => {
    const shape = new THREE.Shape()
    island.coords.forEach((coord, idx) => {
      const [x, y] = project(coord)
      if (idx === 0) shape.moveTo(x, y)
      else shape.lineTo(x, y)
    })
    shape.closePath()

    const extrudeGeo = new THREE.ExtrudeGeometry(shape, {
      depth: 0.22,
      bevelEnabled: true,
      bevelThickness: 0.04,
      bevelSize: 0.03,
      bevelSegments: 2
    })

    const mesh = new THREE.Mesh(extrudeGeo, islandMaterial)
    mapGroup.add(mesh)

    const edges = new THREE.EdgesGeometry(extrudeGeo)
    const line = new THREE.LineSegments(edges, wireMaterial)
    mapGroup.add(line)
  })

  // Hub nodes
  const hubPositions: THREE.Vector3[] = []
  const nodeGeo = new THREE.SphereGeometry(0.085, 16, 16)
  const nodeMat = new THREE.MeshBasicMaterial({ color: 0xef4444 })
  const ringGeo = new THREE.RingGeometry(0.11, 0.16, 24)
  const ringMat = new THREE.MeshBasicMaterial({
    color: 0xf87171,
    side: THREE.DoubleSide,
    transparent: true,
    opacity: 0.75
  })

  const pulseRings: THREE.Mesh[] = []

  hubs.forEach((hub) => {
    const [x, y] = project(hub.coords)
    const pos = new THREE.Vector3(x, y, 0.28)
    hubPositions.push(pos)

    const node = new THREE.Mesh(nodeGeo, nodeMat)
    node.position.copy(pos)
    mapGroup.add(node)

    const ring = new THREE.Mesh(ringGeo, ringMat)
    ring.position.set(x, y, 0.27)
    mapGroup.add(ring)
    pulseRings.push(ring)
  })

  // 3D Network Threads (Arcs + moving data pulses)
  const curves: THREE.QuadraticBezierCurve3[] = []
  const arcMaterial = new THREE.LineBasicMaterial({
    color: 0xef4444,
    transparent: true,
    opacity: 0.65
  })

  connections.forEach(([startIdx, endIdx]) => {
    const start = hubPositions[startIdx]
    const end = hubPositions[endIdx]
    if (!start || !end) return

    const mid = new THREE.Vector3().addVectors(start, end).multiplyScalar(0.5)
    const dist = start.distanceTo(end)
    mid.z = 0.28 + Math.min(dist * 0.42, 1.8)

    const curve = new THREE.QuadraticBezierCurve3(start, mid, end)
    curves.push(curve)

    const points = curve.getPoints(36)
    const lineGeo = new THREE.BufferGeometry().setFromPoints(points)
    const arcLine = new THREE.Line(lineGeo, arcMaterial)
    mapGroup.add(arcLine)
  })

  // Travelling pulse particles along network threads
  const pulseCount = curves.length
  const pulsePositions = new Float32Array(pulseCount * 3)
  const pulseGeo = new THREE.BufferGeometry()
  pulseGeo.setAttribute('position', new THREE.BufferAttribute(pulsePositions, 3))

  const pulseMat = new THREE.PointsMaterial({
    color: 0x991b1b,
    size: 0.13,
    transparent: true,
    opacity: 0.95
  })

  const pulsePoints = new THREE.Points(pulseGeo, pulseMat)
  mapGroup.add(pulsePoints)

  // Pointer drag interaction
  let isDragging = false
  let prevX = 0
  let prevY = 0
  let targetRotY = 0
  let targetRotX = -0.18

  const onPointerDown = (e: PointerEvent) => {
    isDragging = true
    prevX = e.clientX
    prevY = e.clientY
  }

  const onPointerMove = (e: PointerEvent) => {
    if (!isDragging) return
    const dx = e.clientX - prevX
    const dy = e.clientY - prevY
    prevX = e.clientX
    prevY = e.clientY
    targetRotY = THREE.MathUtils.clamp(targetRotY + dx * 0.006, -0.55, 0.55)
    targetRotX = THREE.MathUtils.clamp(targetRotX + dy * 0.006, -0.55, 0.25)
  }

  const onPointerUp = () => {
    isDragging = false
  }

  const domEl = renderer.domElement
  domEl.addEventListener('pointerdown', onPointerDown)
  window.addEventListener('pointermove', onPointerMove)
  window.addEventListener('pointerup', onPointerUp)

  // Responsive resize
  resizeObserver = new ResizeObserver((entries) => {
    for (const entry of entries) {
      const w = entry.contentRect.width
      const h = entry.contentRect.height
      if (w > 0 && h > 0 && renderer) {
        camera.aspect = w / h
        camera.updateProjectionMatrix()
        renderer.setSize(w, h)
      }
    }
  })
  resizeObserver.observe(el)

  // Animation loop
  const clock = new THREE.Clock()

  const animate = () => {
    animationFrameId = requestAnimationFrame(animate)
    const elapsed = clock.getElapsedTime()

    // Gentle idle sway when not dragging
    if (!isDragging) {
      targetRotY = Math.sin(elapsed * 0.45) * 0.14
    }

    mapGroup.rotation.y += (targetRotY - mapGroup.rotation.y) * 0.06
    mapGroup.rotation.x += (targetRotX - mapGroup.rotation.x) * 0.06

    // Pulse hub rings
    pulseRings.forEach((ring, i) => {
      const scale = 1 + Math.sin(elapsed * 2.5 + i * 0.5) * 0.25
      ring.scale.set(scale, scale, 1)
    })

    // Move pulse particles along network arcs
    const posAttr = pulseGeo.getAttribute('position') as THREE.BufferAttribute
    curves.forEach((curve, i) => {
      const t = (elapsed * 0.38 + i * 0.17) % 1
      const pt = curve.getPointAt(t)
      posAttr.setXYZ(i, pt.x, pt.y, pt.z)
    })
    posAttr.needsUpdate = true

    renderer?.render(scene, camera)
  }

  animate()

  onUnmounted(() => {
    if (animationFrameId !== null) cancelAnimationFrame(animationFrameId)
    domEl.removeEventListener('pointerdown', onPointerDown)
    window.removeEventListener('pointermove', onPointerMove)
    window.removeEventListener('pointerup', onPointerUp)
    resizeObserver?.disconnect()
    renderer?.dispose()
    if (domEl.parentNode === el) el.removeChild(domEl)
  })
})
</script>

<template>
  <div class="relative w-full aspect-[4/3] rounded-2xl border border-zinc-200 bg-gradient-to-br from-white via-red-50/30 to-zinc-50 overflow-hidden shadow-sm">
    <div
      ref="containerRef"
      class="w-full h-full cursor-grab active:cursor-grabbing"
    />
    <div class="pointer-events-none absolute bottom-3 left-4 right-4 flex items-center justify-between text-[11px] font-mono text-zinc-500">
      <span class="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-white/85 border border-zinc-200 shadow-xs">
        <span class="w-2 h-2 rounded-full bg-red-500 animate-pulse" />
        <span class="font-semibold text-zinc-700">Indonesia Creator Network</span>
      </span>
      <span class="hidden sm:inline px-2.5 py-1 rounded-full bg-white/85 border border-zinc-200">
        Drag to rotate 3D
      </span>
    </div>
  </div>
</template>
