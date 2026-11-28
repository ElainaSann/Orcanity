<script setup lang="ts">
import * as THREE from 'three'

const hostRef = ref<HTMLElement | null>(null)

let frameId: number | null = null
let renderer: THREE.WebGLRenderer | null = null
let resizeObserver: ResizeObserver | null = null

const createPowderTexture = (): THREE.CanvasTexture | null => {
  const canvas = document.createElement('canvas')
  canvas.width = 64
  canvas.height = 64
  const ctx = canvas.getContext('2d')
  if (!ctx) return null
  const grad = ctx.createRadialGradient(32, 32, 0, 32, 32, 32)
  grad.addColorStop(0, 'rgba(255, 255, 255, 1)')
  grad.addColorStop(0.25, 'rgba(147, 197, 253, 0.85)')
  grad.addColorStop(0.6, 'rgba(37, 99, 235, 0.28)')
  grad.addColorStop(1, 'rgba(6, 7, 11, 0)')
  ctx.fillStyle = grad
  ctx.fillRect(0, 0, 64, 64)
  return new THREE.CanvasTexture(canvas)
}

onMounted(() => {
  const el = hostRef.value
  if (!el) return

  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches
  const width = el.clientWidth || window.innerWidth
  const height = el.clientHeight || 520

  const scene = new THREE.Scene()
  scene.fog = new THREE.FogExp2(0x06070b, 0.04)

  const camera = new THREE.PerspectiveCamera(48, width / height, 0.1, 100)
  camera.position.set(0, 4.2, 13.5)
  camera.lookAt(0, 0.6, -2)

  renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' })
  renderer.setSize(width, height)
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2))
  el.appendChild(renderer.domElement)

  const planeGeo = new THREE.PlaneGeometry(36, 22, 32, 20)
  planeGeo.rotateX(-Math.PI / 2.15)
  const planePos = planeGeo.attributes.position as THREE.BufferAttribute
  for (let i = 0; i < planePos.count; i++) {
    const x = planePos.getX(i)
    const z = planePos.getZ(i)
    const hill = Math.sin(x * 0.25) * 0.55 + Math.cos(z * 0.3) * 0.45
    planePos.setY(i, hill - 1.2)
  }
  planePos.needsUpdate = true

  const wireGeo = new THREE.WireframeGeometry(planeGeo)
  const wireMat = new THREE.LineBasicMaterial({
    color: 0x2563eb,
    transparent: true,
    opacity: 0.26
  })
  const wireMesh = new THREE.LineSegments(wireGeo, wireMat)
  wireMesh.position.set(0, -1.1, -2)
  scene.add(wireMesh)

  const powderCount = 1400
  const positions = new Float32Array(powderCount * 3)
  const colors = new Float32Array(powderCount * 3)
  const speeds = new Float32Array(powderCount)
  const offsets = new Float32Array(powderCount)

  const palette = [
    new THREE.Color(0x60a5fa),
    new THREE.Color(0x3b82f6),
    new THREE.Color(0x0ea5e9),
    new THREE.Color(0x1d4ed8),
    new THREE.Color(0x93c5fd)
  ]

  for (let i = 0; i < powderCount; i++) {
    const spreadX = (Math.random() - 0.5) * 28
    const spreadY = Math.random() * 5.6 - 1.6
    const spreadZ = (Math.random() - 0.5) * 18 - 2

    positions[i * 3] = spreadX
    positions[i * 3 + 1] = spreadY
    positions[i * 3 + 2] = spreadZ

    speeds[i] = 0.18 + Math.random() * 0.42
    offsets[i] = Math.random() * Math.PI * 2

    const c = palette[i % palette.length] ?? new THREE.Color(0x60a5fa)
    colors[i * 3] = c.r
    colors[i * 3 + 1] = c.g
    colors[i * 3 + 2] = c.b
  }

  const powderGeo = new THREE.BufferGeometry()
  const posAttr = new THREE.BufferAttribute(positions, 3)
  powderGeo.setAttribute('position', posAttr)
  powderGeo.setAttribute('color', new THREE.BufferAttribute(colors, 3))

  const spriteTex = createPowderTexture()
  const powderMat = new THREE.PointsMaterial({
    size: 0.18,
    map: spriteTex ?? undefined,
    vertexColors: true,
    transparent: true,
    opacity: 0.88,
    depthWrite: false,
    blending: THREE.AdditiveBlending
  })

  const powderPoints = new THREE.Points(powderGeo, powderMat)
  scene.add(powderPoints)

  let pointerX = 0
  let pointerY = 0
  const onPointerMove = (e: PointerEvent) => {
    pointerX = (e.clientX / window.innerWidth - 0.5) * 1.1
    pointerY = (e.clientY / window.innerHeight - 0.5) * 0.5
  }
  window.addEventListener('pointermove', onPointerMove, { passive: true })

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

  const clock = new THREE.Clock()
  const animate = () => {
    const t = clock.getElapsedTime()

    for (let i = 0; i < powderCount; i++) {
      const sp = speeds[i] ?? 0.25
      const ph = offsets[i] ?? 0
      let y = posAttr.getY(i) + sp * 0.012
      const x = posAttr.getX(i) + Math.sin(t * 0.65 + ph) * 0.004
      if (y > 4.2) y = -1.6
      posAttr.setXY(i, x, y)
    }
    posAttr.needsUpdate = true

    wireMesh.rotation.z = Math.sin(t * 0.15) * 0.03
    camera.position.x += (pointerX - camera.position.x) * 0.03
    camera.position.y += (4.2 - pointerY - camera.position.y) * 0.03
    camera.lookAt(0, 0.5, -2)

    renderer?.render(scene, camera)
    if (!reduceMotion) {
      frameId = requestAnimationFrame(animate)
    }
  }

  animate()

  onUnmounted(() => {
    if (frameId !== null) cancelAnimationFrame(frameId)
    window.removeEventListener('pointermove', onPointerMove)
    resizeObserver?.disconnect()
    planeGeo.dispose()
    wireGeo.dispose()
    wireMat.dispose()
    powderGeo.dispose()
    powderMat.dispose()
    spriteTex?.dispose()
    renderer?.dispose()
    if (renderer && renderer.domElement.parentNode === el) {
      el.removeChild(renderer.domElement)
    }
  })
})
</script>

<template>
  <div ref="hostRef" class="absolute inset-0 pointer-events-none" aria-hidden="true" />
</template>
