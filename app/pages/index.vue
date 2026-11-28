<script setup lang="ts">
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
import ImpactStats from '@/components/ImpactStats.vue'
import BlogSection from '@/components/BlogSection.vue'
import DownloadAppSection from '@/components/DownloadAppSection.vue'
import SupportSection from '@/components/SupportSection.vue'
import LocationSection from '@/components/LocationSection.vue'

if (import.meta.client) {
  gsap.registerPlugin(ScrollTrigger)
}

useSeoMeta({
  title: 'Swarasa — Portfolio Website & Showcase Karya',
  ogTitle: 'Swarasa — Portfolio Website & Showcase Karya',
  description: 'Swarasa adalah portfolio showcase website yang menampilkan berbagai proyek website profesional — company profile, toko online, aplikasi web, dan lainnya.',
  ogDescription: 'Swarasa adalah portfolio showcase website yang menampilkan berbagai proyek website profesional.',
  ogUrl: 'https://karyasilo.vercel.app',
  ogType: 'website',
  twitterCard: 'summary_large_image',
  twitterTitle: 'Swarasa — Portfolio Website & Showcase Karya',
  twitterDescription: 'Swarasa: portfolio showcase website profesional.',
})

const impactStats = [
  { value: '25+', label: 'Proyek Selesai' },
  { value: '15+', label: 'Klien Puas' },
  { value: '5+', label: 'Tahun Pengalaman' },
  { value: '99%', label: 'Client Satisfaction' },
]

const projects = [
  {
    title: 'Postquily',
    desc: 'Platform media sosial karya anak bangsa (Indonesia)',
    category: 'Social',
    icon: 'i-lucide-users',
    link: '#'
  },
  {
    title: 'Ajarin',
    desc: 'Platform edukasi & komunitas belajar online terintegrasi AI',
    category: 'Social',
    icon: 'i-lucide-users',
    link: '#'
  },
  {
    title: 'Ruang Berita',
    desc: 'Portal berita modern dengan loading cepat dan manajemen redaksi terpadu.',
    category: 'News',
    icon: 'i-lucide-newspaper',
    link: '#'
  },
  {
    title: 'Kabar Nusantara',
    desc: 'Media informasi daerah real-time dengan kategori berita lengkap dan responsif.',
    category: 'News',
    icon: 'i-lucide-newspaper',
    link: '#'
  },
  {
    title: 'Komunitas Kreatif',
    desc: 'Ruang kolaborasi kreator dan forum diskusi interaktif berbasis web.',
    category: 'Social',
    icon: 'i-lucide-users',
    link: '#'
  },
  {
    title: 'Warta Digital',
    desc: 'Platform publikasi artikel, buletin, dan liputan teknologi terkini.',
    category: 'News',
    icon: 'i-lucide-newspaper',
    link: '#'
  }
]

const categories = [
  { name: 'Social', icon: 'i-lucide-users' },
  { name: 'News', icon: 'i-lucide-newspaper' }
]

const heroContainer = ref<HTMLElement | null>(null)
const portfolioSection = ref<HTMLElement | null>(null)
const filterCategory = ref<string | null>(null)

const filteredProjects = computed(() => {
  if (!filterCategory.value) return projects
  return projects.filter(p => p.category === filterCategory.value)
})

onMounted(async () => {
  await nextTick()

  const ctx = gsap.context(() => {
    if (heroContainer.value) {
      gsap.to('.hero-blob', {
        x: 'random(-80, 80)',
        y: 'random(-80, 80)',
        duration: 'random(8, 15)',
        repeat: -1,
        yoyo: true,
        ease: 'sine.inOut',
        stagger: 2
      })
    }

    if (portfolioSection.value) {
      gsap.from('.portfolio-reveal', {
        scrollTrigger: {
          trigger: portfolioSection.value,
          start: 'top 85%',
          toggleActions: 'play none none reverse'
        },
        y: 30,
        opacity: 0,
        duration: 1,
        stagger: 0.15,
        ease: 'power2.out'
      })
    }
  })

  onUnmounted(() => ctx.revert())
})
</script>

<template>
  <main>
    <div ref="heroContainer" class="relative overflow-hidden flex flex-col justify-start pt-8 md:pt-16 bg-white selection:bg-primary-500/30">
      <div class="absolute inset-0 pointer-events-none z-0 overflow-hidden">
        <div class="hero-blob absolute top-[-5%] left-[5%] w-[45%] h-[45%] bg-primary-500/10 blur-[130px] rounded-full mix-blend-multiply opacity-60" />
        <div class="hero-blob absolute top-[0%] right-[5%] w-[35%] h-[35%] bg-red-500/10 blur-[110px] rounded-full opacity-40" />
        <div class="hero-blob absolute bottom-[0%] left-[25%] w-[40%] h-[40%] bg-indigo-500/5 blur-[90px] rounded-full opacity-30" />
        <div class="absolute inset-0 opacity-[0.08]" style="background-image: radial-gradient(circle, #EF4444 1px, transparent 1px); background-size: 28px 28px;" />
      </div>

      <section class="relative z-10 px-8 sm:px-16 py-12 md:py-24 flex flex-col items-center text-center max-w-5xl mx-auto">
        <div class="flex items-center gap-3 px-4 py-2 rounded-2xl bg-white/60 border border-gray-100 shadow-sm backdrop-blur-2xl mb-8">
          <div class="flex items-center justify-center w-5 h-5 rounded-full bg-primary-500 text-white">
            <UIcon name="i-lucide-sparkles" class="w-3 h-3" />
          </div>
          <span class="text-[10px] md:text-xs font-semibold tracking-tight text-gray-900 uppercase">
            Portfolio Showcase
          </span>
        </div>

        <h1 class="text-4xl md:text-6xl lg:text-7xl font-extrabold tracking-tight text-primary-500 leading-[1.05] mb-6 font-sans">
          Karya Nyata,<br />
          <span class="text-gray-900">Hasil Maksimal.</span>
        </h1>

        <p class="text-sm md:text-base lg:text-lg text-gray-600 max-w-2xl mx-auto mb-10 leading-relaxed font-medium">
          Selamat datang di Swarasa &mdash; portfolio yang menampilkan berbagai proyek website profesional yang telah saya buat. Dari company profile, toko online, hingga sistem informasi terpadu.
        </p>

        <div class="flex flex-wrap justify-center gap-4">
          <a
            href="#portfolio"
            class="px-8 py-3 bg-primary-500 text-white text-sm font-bold rounded-2xl shadow-xl transition-all hover:scale-105 hover:bg-primary-600 active:scale-95"
          >
            Lihat Karya
          </a>
        </div>
      </section>
    </div>

    <ImpactStats :stats="impactStats" />

    <section id="portfolio" ref="portfolioSection" class="py-20 md:py-28 bg-white border-b border-zinc-200">
      <div class="max-w-7xl mx-auto px-5 sm:px-8">
        <!-- Header -->
        <div class="flex flex-col md:flex-row md:items-end justify-between gap-6 mb-10 md:mb-12">
          <div class="portfolio-reveal">
            <h2 class="text-4xl md:text-5xl font-extrabold tracking-tight text-zinc-950 leading-[1.08] mb-3">
              Apa yang telah kami<br />
              kembangkan?
            </h2>
            <p class="text-sm text-zinc-600 max-w-xl leading-relaxed">
              perangkat lunak yang dapat Anda gunakan dan kembangkan bersama komunitas kami secara bebas dan gratis..
            </p>
          </div>

          <button
            class="portfolio-reveal self-start md:self-auto px-6 py-2.5 rounded-full border border-zinc-300 text-xs font-bold text-zinc-950 hover:bg-zinc-950 hover:text-white hover:border-zinc-950 transition-colors cursor-pointer shrink-0"
            @click="filterCategory = null"
          >
            Tampilkan Semua
          </button>
        </div>

        <!-- Terminal / Explorer Grid (Light Black & White) -->
        <div class="portfolio-reveal border border-zinc-200 bg-white">
          <div class="grid grid-cols-1 lg:grid-cols-[260px_1fr] lg:divide-x divide-zinc-200">
            <!-- Left Sidebar (Desktop only) -->
            <aside class="hidden lg:flex flex-col">
              <div class="h-12 px-5 flex items-center gap-2.5 border-b border-zinc-200 text-[11px] font-mono font-bold uppercase tracking-widest text-zinc-700">
                <UIcon name="i-lucide-list-filter" class="w-3.5 h-3.5 text-zinc-950" />
                <span>EXPLORE</span>
              </div>

              <div class="px-5 pt-8 pb-4">
                <h3 class="text-xl font-bold tracking-tight text-zinc-950">Categories</h3>
              </div>

              <div class="flex flex-col border-t border-zinc-200 divide-y divide-zinc-200">
                <button
                  class="group w-full px-5 py-3.5 flex items-center gap-3 text-left text-sm font-semibold transition-colors cursor-pointer"
                  :class="filterCategory === null ? 'bg-red-500 text-white' : 'bg-white text-zinc-700 hover:bg-red-50 hover:text-red-600'"
                  @click="filterCategory = null"
                >
                  <UIcon name="i-lucide-layout-grid" class="w-4 h-4 shrink-0 transition-colors" :class="filterCategory === null ? 'text-white' : 'text-zinc-500 group-hover:text-red-500'" />
                  <span>Semua</span>
                </button>
                <button
                  v-for="cat in categories"
                  :key="cat.name"
                  class="group w-full px-5 py-3.5 flex items-center gap-3 text-left text-sm font-semibold transition-colors cursor-pointer"
                  :class="filterCategory === cat.name ? 'bg-red-500 text-white' : 'bg-white text-zinc-700 hover:bg-red-50 hover:text-red-600'"
                  @click="filterCategory = cat.name"
                >
                  <UIcon :name="cat.icon" class="w-4 h-4 shrink-0 transition-colors" :class="filterCategory === cat.name ? 'text-white' : 'text-zinc-500 group-hover:text-red-500'" />
                  <span>{{ cat.name }}</span>
                </button>
              </div>
            </aside>

            <!-- Right List -->
            <div class="flex flex-col min-w-0">
              <!-- Top Bar (Desktop & Mobile) -->
              <div class="min-h-12 px-4 sm:px-6 py-2.5 lg:py-0 flex items-center justify-between gap-4 border-b border-zinc-200 overflow-x-auto">
                <div class="flex items-center gap-3 sm:gap-4 shrink-0">
                  <div class="flex items-center gap-2 text-[11px] font-mono font-bold uppercase tracking-widest text-zinc-950 shrink-0">
                    <UIcon name="i-lucide-list-filter" class="w-3.5 h-3.5 text-zinc-950" />
                    <span>TERMINAL</span>
                  </div>

                  <!-- Mobile Category Pills -->
                  <div class="flex lg:hidden items-center gap-1.5">
                    <button
                      class="px-3.5 py-1 rounded-full text-xs font-semibold transition-colors cursor-pointer"
                      :class="filterCategory === null ? 'bg-red-500 text-white' : 'text-zinc-600 hover:bg-red-50 hover:text-red-600'"
                      @click="filterCategory = null"
                    >
                      Semua
                    </button>
                    <button
                      v-for="cat in categories"
                      :key="cat.name"
                      class="px-3.5 py-1 rounded-full text-xs font-semibold transition-colors cursor-pointer"
                      :class="filterCategory === cat.name ? 'bg-red-500 text-white' : 'text-zinc-600 hover:bg-red-50 hover:text-red-600'"
                      @click="filterCategory = cat.name"
                    >
                      {{ cat.name }}
                    </button>
                  </div>
                </div>

                <span class="hidden lg:inline text-xs font-mono text-zinc-500 shrink-0">{{ filteredProjects.length }} updates</span>
              </div>

              <!-- Project Rows -->
              <div class="divide-y divide-zinc-200">
                <a
                  v-for="(project, i) in filteredProjects"
                  :key="project.title"
                  :href="project.link"
                  class="group flex items-stretch justify-between hover:bg-zinc-50 transition-colors"
                >
                  <div class="flex items-start lg:items-center gap-4 px-4 sm:px-6 py-4 sm:py-5 flex-1 min-w-0">
                    <span class="w-7 h-7 rounded-full border border-zinc-200 bg-zinc-100 text-zinc-900 group-hover:bg-zinc-950 group-hover:text-white group-hover:border-zinc-950 flex items-center justify-center text-xs font-bold shrink-0 transition-colors mt-0.5 lg:mt-0">
                      {{ i + 1 }}
                    </span>
                    <div class="min-w-0 flex-1">
                      <p class="text-sm md:text-[15px] text-zinc-900 font-medium leading-snug">
                        <span class="font-bold text-zinc-950">{{ project.title }}</span> — {{ project.desc }}
                      </p>
                      <!-- Mobile Category Label -->
                      <span class="mt-1.5 inline-block lg:hidden text-[10px] font-mono font-bold uppercase tracking-wider text-zinc-500">
                        {{ project.category }}
                      </span>
                    </div>
                  </div>

                  <!-- Desktop Category Column -->
                  <div class="hidden lg:flex items-center gap-2.5 w-44 px-6 border-l border-zinc-200 shrink-0">
                    <UIcon :name="project.icon" class="w-3.5 h-3.5 text-zinc-950 shrink-0" />
                    <span class="text-[11px] font-mono font-bold uppercase tracking-wider text-zinc-950">
                      {{ project.category }}
                    </span>
                  </div>
                </a>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <DownloadAppSection />

    <BlogSection />

    <SupportSection />

    <LocationSection />
  </main>
</template>

<style scoped>
::selection {
  background: rgba(239, 68, 68, 0.3);
  color: inherit;
}
</style>
