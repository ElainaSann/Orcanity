<script setup lang="ts">
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'

if (process.client) {
  gsap.registerPlugin(ScrollTrigger)
}

const sectionRef = ref<HTMLElement | null>(null)

const techStack = [
  { name: 'Vue.js / Nuxt.js', desc: 'Frontend framework modern & powerfull' },
  { name: 'React / Next.js', desc: 'SPA & SSR dengan performa tinggi' },
  { name: 'Laravel / PHP', desc: 'Backend handal & API development' },
  { name: 'Tailwind / Bootstrap', desc: 'Styling cepat & responsif' },
  { name: 'MySQL / MongoDB', desc: 'Database relasional & NoSQL' },
  { name: 'GSAP / Framer Motion', desc: 'Animasi web yang halus & engaging' }
]

onMounted(async () => {
  await nextTick()
  if (!sectionRef.value) return

  const ctx = gsap.context(() => {
    gsap.from(".text-split", {
      scrollTrigger: {
        trigger: sectionRef.value,
        start: "top 85%",
      },
      y: 30,
      opacity: 0,
      duration: 1.5,
      stagger: 0.1,
      ease: "power4.out"
    })
  }, sectionRef.value)

  onUnmounted(() => ctx.revert())
})
</script>

<template>
  <section
    ref="sectionRef"
    class="relative py-24 md:py-32 bg-white border-b border-gray-100 overflow-hidden"
  >
    <div class="absolute inset-0 pointer-events-none overflow-hidden">
      <svg class="absolute w-full h-full opacity-[0.03]" viewBox="0 0 1000 1000" preserveAspectRatio="none">
        <defs>
          <pattern id="grid-pattern" width="40" height="40" patternUnits="userSpaceOnUse">
            <path d="M 40 0 L 0 0 0 40" fill="none" stroke="currentColor" stroke-width="0.5" />
          </pattern>
        </defs>
        <rect width="100%" height="100%" fill="url(#grid-pattern)" />
      </svg>
      <div class="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[800px] h-[800px] bg-primary-500/5 blur-[150px] rounded-full pointer-events-none" />
    </div>

    <UContainer class="relative z-10">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-16 items-center">

        <div class="lg:col-span-6 space-y-8">
          <div class="space-y-6">
            <div class="text-split flex items-center gap-4">
              <span class="w-12 h-[1px] bg-primary-500" />
              <span class="text-[10px] font-black uppercase tracking-[0.4em] text-primary-500">Teknologi</span>
            </div>

            <h2 class="text-split text-3xl md:text-5xl font-extrabold tracking-tight text-gray-900 leading-tight">
              Teknologi Modern,<br />
              <span class="text-primary-500">Hasil Maksimal.</span>
            </h2>

            <p class="text-split text-base md:text-lg text-gray-500 max-w-lg leading-relaxed font-medium">
              Saya menggunakan teknologi terkini untuk memastikan website yang dibangun cepat, aman, dan mudah dikembangkan.
            </p>
          </div>

          <div class="text-split pt-4">
            <a
              href="https://wa.me/6285187153883"
              target="_blank"
              class="group relative inline-flex items-center gap-5 px-8 py-4 bg-gray-950 text-white rounded-[20px] transition-all active:scale-95 overflow-hidden"
            >
              <div class="absolute inset-0 bg-primary-500/10 -translate-x-full group-hover:translate-x-0 transition-transform duration-500" />
              <UIcon name="i-lucide-message-circle" class="w-5 h-5 relative z-10" />
              <div class="flex flex-col relative z-10">
                <span class="text-[9px] font-black uppercase tracking-widest opacity-50">Konsultasi via</span>
                <span class="text-base font-black leading-none">WhatsApp Sekarang</span>
              </div>
            </a>
          </div>
        </div>

        <div class="lg:col-span-6">
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-6">
            <div
              v-for="(tech, idx) in techStack"
              :key="idx"
              class="text-split group p-6 bg-gray-50/50 border border-gray-100 rounded-2xl hover:bg-white hover:border-primary-500/20 hover:shadow-sm transition-all duration-500"
            >
              <div class="w-8 h-8 rounded-lg bg-primary-100 flex items-center justify-center mb-4 group-hover:bg-primary-500 transition-colors duration-500">
                <UIcon name="i-lucide-check" class="w-4 h-4 text-primary-500 group-hover:text-white transition-colors" />
              </div>
              <h4 class="text-sm font-bold text-gray-900 mb-1">{{ tech.name }}</h4>
              <p class="text-xs text-gray-500">{{ tech.desc }}</p>
            </div>
          </div>
        </div>

      </div>
    </UContainer>
  </section>
</template>

<style scoped>
section {
  font-feature-settings: "cv11", "ss01", "cv01";
}
</style>
