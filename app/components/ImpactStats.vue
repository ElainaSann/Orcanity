<script setup lang="ts">
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'

if (process.client) {
  gsap.registerPlugin(ScrollTrigger)
}

interface StatItem {
  value: string
  label: string
}

const props = defineProps<{
  stats: StatItem[]
}>()

const statsContainer = ref(null)

onMounted(() => {
  const ctx = gsap.context(() => {
    gsap.from(".stat-card", {
      scrollTrigger: {
        trigger: statsContainer.value,
        start: "top 80%",
        toggleActions: "play none none none"
      },
      y: 50,
      opacity: 0,
      duration: 0.8,
      stagger: 0.1,
      ease: "power2.out"
    })

    props.stats.forEach((stat, i) => {
      const el = document.querySelector(`.stat-num-${i}`)
      if (!el) return

      const cleanVal = stat.value.replace(/[^0-9.]/g, '')
      const target = parseFloat(cleanVal)

      if (!isNaN(target) && target < 100000) {
        const obj = { val: 0 }
        gsap.to(obj, {
          val: target,
          duration: 2,
          scrollTrigger: {
            trigger: statsContainer.value,
            start: "top 80%"
          },
          onUpdate: () => {
            let suffix = stat.value.includes('+') ? '+' : (stat.value.includes('%') ? '%' : '')
            el.innerText = Math.floor(obj.val).toLocaleString() + suffix
          }
        })
      }
    })
  }, statsContainer.value)

  onUnmounted(() => ctx.revert())
})
</script>

<template>
  <div ref="statsContainer" class="w-full bg-white border-b border-gray-100 py-16 md:py-20">
    <div class="max-w-7xl mx-auto px-6">
      <div class="grid grid-cols-2 md:grid-cols-4 gap-12">
        <div
          v-for="(stat, i) in stats"
          :key="i"
          class="stat-card flex flex-col items-center text-center group"
        >
          <span
            :class="`stat-num-${i}`"
            class="text-4xl md:text-5xl font-black tracking-tighter text-gray-900 transition-colors duration-300 group-hover:text-primary-500"
          >
            {{ stat.value }}
          </span>
          <span class="mt-2 text-xs font-bold uppercase tracking-widest text-gray-400 group-hover:text-gray-600 transition-colors duration-300">
            {{ stat.label }}
          </span>
          <div class="mt-4 w-6 h-[2px] bg-gray-100 group-hover:w-10 group-hover:bg-primary-500 transition-all duration-500" />
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
[class^="stat-num-"] {
  font-variant-numeric: tabular-nums;
}
</style>
