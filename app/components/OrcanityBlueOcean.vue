<script setup lang="ts">
import * as THREE from 'three'

const hostRef = ref<HTMLElement | null>(null)

let frameId: number | null = null
let renderer: THREE.WebGLRenderer | null = null
let resizeObserver: ResizeObserver | null = null

const createGlowSprite = (): THREE.CanvasTexture | null => {
  const canvas = document.createElement('canvas')
  canvas.width = 64
  canvas.height = 64
  const ctx = canvas.getContext('2d')
  if (!ctx) return null
  const grad = ctx.createRadialGradient(32, 32, 0, 32, 32, 32)
  grad.addColorStop(0, 'rgba(255, 255, 255, 1)')
  grad.addColorStop(0.32, 'rgba(96, 165, 250, 0.85)')
  grad.addColorStop(0.7, 'rgba(29, 78, 216, 0.25)')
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
  const height = el.clientHeight || 560

  const scene = new THREE.Scene()
  scene.fog = new THREE.FogExp2(0x06070b, 0.036)

  const camera = new THREE.PerspectiveCamera(46, width / height, 0.1, 120)
  camera.position.set(0, 4.6, 15.5)
  camera.lookAt(0, -0.4, -3)

  renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' })
  renderer.setSize(width, height)
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2))
  el.appendChild(renderer.domElement)

  const cols = 92
  const rows = 56
  const total = cols * rows
  const spacingX = 0.54
  const spacingZ = 0.52

  const positions = new Float32Array(total * 3)
  const colors = new Float32Array(total * 3)
  const baseX = new Float32Array(total)
  const baseZ = new Float32Array(total)

  const abyssBlue = new THREE.Color(0x0a1c4d)
  const oceanBlue = new THREE.Color(0x1d4ed8)
  const crestBlue = new THREE.Color(0x38bdf8)
  const tempColor = new THREE.Color()

  let ptr = 0
  for (let iz = 0; iz < rows; iz++) {
    for (let ix = 0; ix < cols; ix++) {
      const x = (ix - cols / 2) * spacingX
      const z = (iz - rows / 2) * spacingZ - 2
      baseX[ptr] = x
      baseZ[ptr] = z
      positions[ptr * 3] = x
      positions[ptr * 3 + 1] = -1.2
      positions[ptr * 3 + 2] = z

      tempColor.copy(abyssBlue)
      colors[ptr * 3] = tempColor.r
      colors[ptr * 3 + 1] = tempColor.g
      colors[ptr * 3 + 2] = tempColor.b
      ptr++
    }
  }

  const oceanGeo = new THREE.BufferGeometry()
  const posAttr = new THREE.BufferAttribute(positions, 3)
  const colAttr = new THREE.BufferAttribute(colors, 3)
  oceanGeo.setAttribute('position', posAttr)
  oceanGeo.setAttribute('color', colAttr)

  const spriteTex = createGlowSprite()
  const oceanMat = new THREE.PointsMaterial({
    size: 0.24,
    map: spriteTex ?? undefined,
    vertexColors: true,
    transparent: true,
    opacity: 0.9,
    depthWrite: false,
    blending: THREE.AdditiveBlending
  })

  const oceanPoints = new THREE.Points(oceanGeo, oceanMat)
  scene.add(oceanPoints)

  const wirePositions = new Float32Array(rows * (cols - 1) * 6)
  const wireGeo = new THREE.BufferGeometry()
  const wirePosAttr = new THREE.BufferAttribute(wirePositions, 3)
  wireGeo.setAttribute('position', wirePosAttr)
  const wireMat = new THREE.LineBasicMaterial({
    color: 0x2563eb,
    transparent: true,
    opacity: 0.24
  })
  const oceanLines = new THREE.LineSegments(wireGeo, wireMat)
  scene.add(oceanLines)

  let pointerX = 0
  let pointerY = 0
  const onPointerMove = (e: PointerEvent) => {
    pointerX = (e.clientX / window.innerWidth - 0.5) * 1.1
    pointerY = (e.clientY / window.innerHeight - 0.5) * 0.45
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

  const updateWave = (t: number) => {
    for (let i = 0; i < total; i++) {
      const x = baseX[i] ?? 0
      const z = baseZ[i] ?? 0
      const swellA = Math.sin(x * 0.26 + t * 1.05) * 0.9
      const swellB = Math.cos(z * 0.32 - t * 0.85) * 0.65
      const ripple = Math.sin((x - z) * 0.42 + t * 1.45) * 0.24
      const y = swellA + swellB + ripple - 1.1

      posAttr.setY(i, y)

      const norm = THREE.MathUtils.clamp((y + 2.8) / 3.4, 0, 1)
      if (norm < 0.58) {
        tempColor.lerpColors(abyssBlue, oceanBlue, norm / 0.58)
      } else {
        tempColor.lerpColors(oceanBlue, crestBlue, (norm - 0.58) / 0.42)
      }
      colAttr.setXYZ(i, tempColor.r, tempColor.g, tempColor.b)
    }
    posAttr.needsUpdate = true
    colAttr.needsUpdate = true

    let wIdx = 0
    for (let iz = 0; iz < rows; iz++) {
      for (let ix = 0; ix < cols - 1; ix++) {
        const a = iz * cols + ix
        const b = a + 1
        wirePosAttr.setXYZ(wIdx++, posAttr.getX(a), posAttr.getY(a), posAttr.getZ(a))
        wirePosAttr.setXYZ(wIdx++, posAttr.getX(b), posAttr.getY(b), posAttr.getZ(b))
      }
    }
    wirePosAttr.needsUpdate = true
  }

  const clock = new THREE.Clock()
  const animate = () => {
    const elapsed = clock.getElapsedTime()
    updateWave(elapsed)

    camera.position.x += (pointerX - camera.position.x) * 0.03
    camera.position.y += (4.6 - pointerY - camera.position.y) * 0.03
    camera.lookAt(0, -0.4, -3)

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
    oceanGeo.dispose()
    oceanMat.dispose()
    wireGeo.dispose()
    wireMat.dispose()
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
