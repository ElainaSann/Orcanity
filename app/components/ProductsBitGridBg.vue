<script setup lang="ts">
const containerRef = ref<HTMLElement | null>(null)
const canvasRef = ref<HTMLCanvasElement | null>(null)

let animationFrameId: number | null = null
let resizeObserver: ResizeObserver | null = null

interface BitCell {
  intensity: number
  decay: number
  hueShift: number
}

onMounted(() => {
  const container = containerRef.value
  const canvas = canvasRef.value
  if (!container || !canvas) return

  const ctx = canvas.getContext('2d')
  if (!ctx) return

  const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches

  const CELL_STEP = 20
  const GAP = 2
  const CELL_SIZE = CELL_STEP - GAP

  let cols = 0
  let rows = 0
  let cells: BitCell[] = []
  let width = 0
  let height = 0

  const initGrid = (w: number, h: number) => {
    const dpr = Math.min(window.devicePixelRatio || 1, 2)
    width = w
    height = h
    canvas.width = Math.floor(w * dpr)
    canvas.height = Math.floor(h * dpr)
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0)

    cols = Math.ceil(w / CELL_STEP) + 1
    rows = Math.ceil(h / CELL_STEP) + 1
    const total = cols * rows

    cells = Array.from({ length: total }, (_, idx) => {
      const col = idx % cols
      const row = Math.floor(idx / cols)
      // Start with a rich blue wave that fades toward black
      const wave = 0.55 + 0.45 * Math.sin(col * 0.28 + row * 0.2)
      return {
        intensity: Math.max(0.15, Math.min(1, wave * (0.75 + Math.random() * 0.25))),
        decay: 0.008 + Math.random() * 0.012,
        hueShift: Math.random()
      }
    })
  }

  initGrid(container.clientWidth || 1200, container.clientHeight || 520)

  resizeObserver = new ResizeObserver((entries) => {
    for (const entry of entries) {
      const w = entry.contentRect.width
      const h = entry.contentRect.height
      if (w > 0 && h > 0) {
        initGrid(w, h)
      }
    }
  })
  resizeObserver.observe(container)

  let lastTime = performance.now()
  let sweepX = 0

  const draw = (now: number) => {
    const dt = Math.min((now - lastTime) / 16.67, 3)
    lastTime = now

    ctx.clearRect(0, 0, width, height)

    if (!prefersReducedMotion) {
      sweepX = (sweepX + 0.14 * dt) % (cols + 12)
    }

    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const idx = r * cols + c
        const cell = cells[idx]
        if (!cell) continue

        if (!prefersReducedMotion) {
          // Cascading wave that lights up bit cells in blue before they fade to black
          const waveDist = Math.abs(c - sweepX + Math.sin(r * 0.45) * 2.5)
          if (waveDist < 1.2 && Math.random() < 0.16 * dt) {
            cell.intensity = 0.85 + Math.random() * 0.15
          } else if (Math.random() < 0.0035 * dt) {
            cell.intensity = 0.65 + Math.random() * 0.35
          } else {
            cell.intensity = Math.max(0, cell.intensity - cell.decay * dt)
          }
        }

        const x = c * CELL_STEP
        const y = r * CELL_STEP
        const v = cell.intensity

        // Subtle dark bit grid base so unlit cells read as black digital blocks
        ctx.fillStyle = 'rgba(13, 18, 30, 0.55)'
        ctx.fillRect(x, y, CELL_SIZE, CELL_SIZE)

        if (v > 0.02) {
          // Transition from bright electric blue (#60A5FA / #2563EB) down to black (#06070B)
          const rCol = Math.round(6 + v * (cell.hueShift > 0.6 ? 80 : 32))
          const gCol = Math.round(7 + v * (cell.hueShift > 0.6 ? 148 : 96))
          const bCol = Math.round(11 + v * 238)
          ctx.fillStyle = `rgba(${rCol}, ${gCol}, ${bCol}, ${0.15 + v * 0.85})`
          ctx.fillRect(x, y, CELL_SIZE, CELL_SIZE)
        }
      }
    }

    if (!prefersReducedMotion) {
      animationFrameId = requestAnimationFrame(draw)
    }
  }

  animationFrameId = requestAnimationFrame(draw)

  onUnmounted(() => {
    if (animationFrameId !== null) cancelAnimationFrame(animationFrameId)
    resizeObserver?.disconnect()
  })
})
</script>

<template>
  <div ref="containerRef" class="pointer-events-none absolute inset-0 overflow-hidden bg-[#06070B]">
    <canvas ref="canvasRef" class="block w-full h-full opacity-85" />

    <!-- Ambient blue glow layered on top of the bit grid -->
    <div class="absolute -top-24 right-[-5%] w-[520px] h-[520px] rounded-full bg-blue-600/25 blur-[120px]" />
    <div class="absolute bottom-[-80px] right-[18%] w-[340px] h-[240px] rounded-full bg-sky-500/20 blur-[95px]" />

    <!-- Readability vignette toward left/bottom -->
    <div class="absolute inset-0 bg-gradient-to-r from-[#06070B]/85 via-[#06070B]/40 to-transparent" />
    <div class="absolute inset-0 bg-gradient-to-t from-[#06070B] via-transparent to-[#06070B]/30" />
  </div>
</template>
