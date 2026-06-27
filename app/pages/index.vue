<script setup lang="ts">
import gsap from 'gsap'
import ImpactStats from '@/components/ImpactStats.vue'
import ProfileSection from '@/components/ProfileSection.vue'
import BlogSection from '@/components/BlogSection.vue'
import TestimonialsSection from '@/components/TestimonialsSection.vue'
import DownloadAppSection from '@/components/DownloadAppSection.vue'
import LocationSection from '@/components/LocationSection.vue'

useSeoMeta({
  title: 'KaryaSilo — Portfolio Website & Showcase Karya',
  ogTitle: 'KaryaSilo — Portfolio Website & Showcase Karya',
  description: 'KaryaSilo adalah portfolio showcase website yang menampilkan berbagai proyek website profesional — company profile, toko online, aplikasi web, dan lainnya.',
  ogDescription: 'KaryaSilo adalah portfolio showcase website yang menampilkan berbagai proyek website profesional.',
  ogUrl: 'https://karyasilo.vercel.app',
  ogType: 'website',
  twitterCard: 'summary_large_image',
  twitterTitle: 'KaryaSilo — Portfolio Website & Showcase Karya',
  twitterDescription: 'KaryaSilo: portfolio showcase website profesional.',
})

const impactStats = [
  { value: '25+', label: 'Proyek Selesai' },
  { value: '15+', label: 'Klien Puas' },
  { value: '5+', label: 'Tahun Pengalaman' },
  { value: '99%', label: 'Client Satisfaction' },
]

const projects = [
  {
    title: 'SMK Assalaam Bandung',
    desc: 'Website sekolah lengkap dengan sistem informasi akademik, PPDB online, dan manajemen guru & siswa.',
    image: 'https://images.unsplash.com/photo-1523050854058-8df90110c7f1?w=800&q=80',
    tags: ['Next.js', 'Laravel', 'MySQL'],
    link: '#'
  },
  {
    title: 'Ruang Berita ID',
    desc: 'Portal berita online dengan sistem manajemen konten, kategori berita, dan iklan terintegrasi.',
    image: 'https://images.unsplash.com/photo-1504711434969-e33886168d6c?w=800&q=80',
    tags: ['Nuxt.js', 'WordPress', 'Tailwind'],
    link: '#'
  },
  {
    title: 'Toko Online UMKM Fashion',
    desc: 'E-commerce fashion dengan fitur keranjang belanja, pembayaran online, dan manajemen stok.',
    image: 'https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?w=800&q=80',
    tags: ['Vue.js', 'Node.js', 'MongoDB'],
    link: '#'
  },
  {
    title: 'Landing Page Klinik Kecantikan',
    desc: 'Landing page profesional dengan booking online, galeri treatment, dan testimoni klien.',
    image: 'https://images.unsplash.com/photo-1631217868264-e5b90bb7e133?w=800&q=80',
    tags: ['React', 'GSAP', 'Firebase'],
    link: '#'
  },
  {
    title: 'Sistem Informasi Desa Digital',
    desc: 'Website desa dengan layanan administrasi online, pengaduan masyarakat, dan informasi desa.',
    image: 'https://images.unsplash.com/photo-1486312338219-ce68d2c6f44d?w=800&q=80',
    tags: ['PHP Native', 'Bootstrap', 'jQuery'],
    link: '#'
  },
  {
    title: 'Dashboard Analytics Bisnis',
    desc: 'Dashboard interaktif untuk monitoring penjualan, grafik real-time, dan laporan keuangan.',
    image: 'https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=800&q=80',
    tags: ['React', 'Chart.js', 'Express'],
    link: '#'
  }
]

const heroContainer = ref<HTMLElement | null>(null)
const filterTag = ref<string | null>(null)

const filteredProjects = computed(() => {
  if (!filterTag.value) return projects
  return projects.filter(p => p.tags.includes(filterTag.value!))
})

const allTags = computed(() => {
  const tags = new Set<string>()
  projects.forEach(p => p.tags.forEach(t => tags.add(t)))
  return Array.from(tags)
})

onMounted(() => {
  const ctx = gsap.context(() => {
    gsap.to('.hero-blob', {
      x: 'random(-80, 80)',
      y: 'random(-80, 80)',
      duration: 'random(8, 15)',
      repeat: -1,
      yoyo: true,
      ease: 'sine.inOut',
      stagger: 2
    })
  }, heroContainer.value || undefined)

  onUnmounted(() => ctx.revert())
})
</script>

<template>
  <main>
    <div ref="heroContainer" class="relative overflow-hidden flex flex-col justify-start pt-8 md:pt-16 bg-white selection:bg-primary-500/30">
      <div class="absolute inset-0 pointer-events-none z-0 overflow-hidden">
        <div class="hero-blob absolute top-[-5%] left-[5%] w-[45%] h-[45%] bg-primary-500/10 blur-[130px] rounded-full mix-blend-multiply opacity-60" />
        <div class="hero-blob absolute top-[0%] right-[5%] w-[35%] h-[35%] bg-blue-500/10 blur-[110px] rounded-full opacity-40" />
        <div class="hero-blob absolute bottom-[0%] left-[25%] w-[40%] h-[40%] bg-indigo-500/5 blur-[90px] rounded-full opacity-30" />
        <div class="absolute inset-0 opacity-[0.08]" style="background-image: radial-gradient(circle, #3B82F6 1px, transparent 1px); background-size: 28px 28px;" />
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
          Selamat datang di KaryaSilo &mdash; portfolio yang menampilkan berbagai proyek website profesional yang telah saya buat. Dari company profile, toko online, hingga sistem informasi terpadu.
        </p>

        <div class="flex flex-wrap justify-center gap-4">
          <a
            href="#portfolio"
            class="px-8 py-3 bg-primary-500 text-white text-sm font-bold rounded-2xl shadow-xl transition-all hover:scale-105 hover:bg-primary-600 active:scale-95"
          >
            Lihat Karya
          </a>
          <a
            href="https://wa.me/6285187153883"
            target="_blank"
            class="flex items-center gap-2 px-8 py-3 text-sm font-bold text-gray-700 border border-gray-200 rounded-2xl backdrop-blur-md transition-all hover:bg-gray-50"
          >
            <UIcon name="i-lucide-message-circle" class="w-4 h-4" />
            <span>Hubungi Saya</span>
          </a>
        </div>
      </section>
    </div>

    <ImpactStats :stats="impactStats" />

    <section id="portfolio" class="py-24 md:py-32 bg-white border-b border-gray-100">
      <div class="max-w-7xl mx-auto px-8">
        <div class="flex flex-col items-center text-center mb-16">
          <span class="text-[10px] font-bold uppercase tracking-[0.3em] text-primary-500 mb-4">Portfolio</span>
          <h2 class="text-3xl md:text-5xl font-extrabold tracking-tight text-gray-900 leading-tight mb-4">
            Proyek yang Telah <span class="text-primary-500">Dibuat</span>
          </h2>
          <p class="text-sm text-gray-500 max-w-xl leading-relaxed">
            Berikut adalah beberapa proyek website yang telah saya kerjakan untuk berbagai klien.
          </p>
        </div>

        <div class="flex flex-wrap justify-center gap-2 mb-12">
          <button
            class="px-4 py-2 text-xs font-bold rounded-xl transition-all"
            :class="filterTag === null ? 'bg-primary-500 text-white' : 'bg-gray-100 text-gray-600 hover:bg-gray-200'"
            @click="filterTag = null"
          >
            Semua
          </button>
          <button
            v-for="tag in allTags"
            :key="tag"
            class="px-4 py-2 text-xs font-bold rounded-xl transition-all"
            :class="filterTag === tag ? 'bg-primary-500 text-white' : 'bg-gray-100 text-gray-600 hover:bg-gray-200'"
            @click="filterTag = tag"
          >
            {{ tag }}
          </button>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          <div
            v-for="(project, i) in filteredProjects"
            :key="i"
            class="group relative bg-white border border-gray-100 rounded-3xl overflow-hidden shadow-sm hover:shadow-xl transition-all duration-500 hover:-translate-y-1"
          >
            <div class="relative aspect-[16/10] overflow-hidden">
              <img
                :src="project.image"
                :alt="project.title"
                class="absolute inset-0 w-full h-full object-cover transition-transform duration-700 group-hover:scale-110"
              />
              <div class="absolute inset-0 bg-gradient-to-t from-black/40 via-transparent to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500" />
              <div class="absolute bottom-4 right-4 opacity-0 group-hover:opacity-100 transition-all duration-500 translate-y-2 group-hover:translate-y-0">
                <a
                  :href="project.link"
                  class="flex items-center gap-2 px-4 py-2 bg-white/90 backdrop-blur-sm rounded-xl text-xs font-bold text-gray-900 hover:bg-white transition-colors"
                >
                  <span>Lihat Detail</span>
                  <UIcon name="i-lucide-arrow-right" class="w-3 h-3" />
                </a>
              </div>
            </div>

            <div class="p-6">
              <div class="flex flex-wrap gap-1.5 mb-3">
                <span
                  v-for="tag in project.tags"
                  :key="tag"
                  class="px-2.5 py-1 bg-primary-50 text-primary-600 text-[10px] font-bold rounded-lg"
                >
                  {{ tag }}
                </span>
              </div>
              <h3 class="text-lg font-bold text-gray-900 mb-2 group-hover:text-primary-500 transition-colors">
                {{ project.title }}
              </h3>
              <p class="text-sm text-gray-500 leading-relaxed">
                {{ project.desc }}
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <DownloadAppSection />

    <ProfileSection />

    <TestimonialsSection />

    <BlogSection />

    <LocationSection />
  </main>
</template>

<style scoped>
::selection {
  background: rgba(59, 130, 246, 0.3);
  color: inherit;
}
</style>
