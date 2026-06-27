<script setup lang="ts">
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'

if (process.client) {
  gsap.registerPlugin(ScrollTrigger)
}

const sectionRef = ref<HTMLElement | null>(null)

const features = [
  {
    title: 'Website Company Profile',
    desc: 'Website profesional untuk bisnis, organisasi, atau personal branding — modern, responsif, dan SEO-friendly.',
    icon: 'i-lucide-globe'
  },
  {
    title: 'Toko Online & E-Commerce',
    desc: 'Toko online dengan sistem pembayaran terintegrasi, manajemen produk, dan dashboard penjualan.',
    icon: 'i-lucide-shopping-cart'
  },
  {
    title: 'Aplikasi Web & Dashboard',
    desc: 'Aplikasi web custom, sistem informasi, dashboard analytics, dan tools bisnis sesuai kebutuhan.',
    icon: 'i-lucide-layout-dashboard'
  }
]

const socials = [
  { icon: 'i-simple-icons-whatsapp', link: 'https://wa.me/6285187153883' },
  { icon: 'i-simple-icons-github', link: 'https://github.com/SiloKusuma' }
]

onMounted(async () => {
  await nextTick()
  if (!sectionRef.value) return

  const ctx = gsap.context(() => {
    const reveals = gsap.utils.toArray(".reveal")
    reveals.forEach((el: any) => {
      gsap.from(el, {
        scrollTrigger: {
          trigger: el,
          start: "top 90%",
          toggleActions: "play none none reverse"
        },
        y: 20,
        opacity: 0,
        duration: 0.8,
        ease: "power2.out"
      })
    })

    gsap.from(".divider", {
      scrollTrigger: {
        trigger: sectionRef.value,
        start: "top 85%",
      },
      scaleX: 0,
      duration: 1.5,
      transformOrigin: "left",
      ease: "expo.out"
    })
  }, sectionRef.value)

  onUnmounted(() => ctx.revert())
})
</script>

<template>
  <section
    ref="sectionRef"
    class="py-24 md:py-32 border-b border-gray-100 bg-gray-50/30 overflow-hidden"
  >
    <div class="max-w-7xl mx-auto px-8">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-16 lg:gap-24 items-start">

        <div class="lg:col-span-5 space-y-8">
          <div class="reveal flex flex-col space-y-4">
            <span class="text-[10px] font-bold uppercase tracking-[0.3em] text-primary-500">Layanan</span>
            <h2 class="text-3xl font-extrabold tracking-tight text-gray-900 leading-tight">
              Apa yang <br class="hidden md:block"/> Saya <span class="text-primary-500">Tawarkan?</span>
            </h2>
          </div>

          <div class="reveal divider h-[1px] w-full bg-gray-200" />

          <div class="reveal space-y-6">
            <p class="text-base text-gray-500 leading-relaxed font-medium">
              Saya membantu Anda mewujudkan website impian — dari konsep hingga jadi. Dengan pengalaman di berbagai teknologi modern, saya siap mengerjakan proyek Anda dengan hasil terbaik.
            </p>

            <div class="pt-4 flex items-center justify-between">
              <a href="https://wa.me/6285187153883" target="_blank" class="group flex items-center gap-3 text-sm font-bold text-gray-900 transition-all hover:text-primary-500">
                <span>Diskusikan Proyek</span>
                <div class="w-8 h-8 rounded-full border border-gray-100 flex items-center justify-center transition-all group-hover:border-primary-500 group-hover:bg-primary-500 group-hover:text-white">
                  <UIcon name="i-lucide-arrow-right" class="w-3.5 h-3.5" />
                </div>
              </a>

              <div class="flex items-center gap-5">
                <NuxtLink v-for="social in socials" :key="social.icon" :to="social.link" class="text-gray-400 hover:text-gray-900 transition-colors duration-300">
                  <UIcon :name="social.icon" class="w-4 h-4" />
                </NuxtLink>
              </div>
            </div>
          </div>
        </div>

        <div class="lg:col-span-7 grid grid-cols-1 md:grid-cols-2 gap-x-12 gap-y-16">
          <div v-for="item in features" :key="item.title" class="reveal group flex flex-col">
            <div class="mb-6">
              <UIcon :name="item.icon" class="w-5 h-5 text-gray-400 group-hover:text-primary-500 transition-colors duration-500" />
            </div>
            <h4 class="text-sm font-bold text-gray-900 uppercase tracking-wider mb-4 border-l-2 border-transparent group-hover:border-primary-500 pl-0 group-hover:pl-4 transition-all duration-500">
              {{ item.title }}
            </h4>
            <p class="text-sm text-gray-500 leading-relaxed font-normal opacity-80">
              {{ item.desc }}
            </p>
          </div>

          <div class="reveal group p-8 bg-white border border-gray-100 rounded-sm flex flex-col justify-between hover:bg-white transition-all duration-700">
            <h4 class="text-xs font-bold text-gray-400 uppercase tracking-widest mb-4">Mau Buat Website Juga?</h4>
            <div class="flex items-center justify-between">
              <p class="text-sm font-bold text-gray-900">Hubungi Saya &rarr;</p>
              <UIcon name="i-lucide-external-link" class="w-4 h-4 text-primary-500 opacity-0 group-hover:opacity-100 transition-all transform translate-y-2 group-hover:translate-y-0" />
            </div>
          </div>
        </div>

      </div>
    </div>
  </section>
</template>

<style scoped>
section {
  font-feature-settings: "cv11", "ss01", "cv01";
}
</style>
