<script setup lang="ts">
import OrcanityBlueOcean from '@/components/OrcanityBlueOcean.vue'
import OrcanityCommunityGrid from '@/components/OrcanityCommunityGrid.vue'
import ImpactStats from '@/components/ImpactStats.vue'
import BlogSection from '@/components/BlogSection.vue'
import DownloadAppSection from '@/components/DownloadAppSection.vue'
import SupportSection from '@/components/SupportSection.vue'
import LocationSection from '@/components/LocationSection.vue'

useSeoMeta({
  title: 'Orcanity — Portfolio Website & Showcase Karya',
  ogTitle: 'Orcanity — Portfolio Website & Showcase Karya',
  description: 'Orcanity adalah portfolio showcase website yang menampilkan berbagai proyek website profesional — company profile, toko online, aplikasi web, dan lainnya.',
  ogDescription: 'Orcanity adalah portfolio showcase website yang menampilkan berbagai proyek website profesional.',
  ogUrl: 'https://orcanity.vercel.app',
  ogType: 'website',
  twitterCard: 'summary_large_image',
  twitterTitle: 'Orcanity — Portfolio Website & Showcase Karya',
  twitterDescription: 'Orcanity: portfolio showcase website profesional.'
})

const impactStats = [
  { value: '25+', label: 'Proyek Selesai' },
  { value: '15+', label: 'Klien Puas' },
  { value: '5+', label: 'Tahun Pengalaman' },
  { value: '99%', label: 'Client Satisfaction' }
]

const projects = [
  {
    title: 'Postquily',
    desc: 'Platform media sosial karya anak bangsa (Indonesia)',
    category: 'Social',
    icon: 'i-lucide-users',
    link: '/products'
  },
  {
    title: 'Ajarin',
    desc: 'Platform edukasi & komunitas belajar online terintegrasi AI',
    category: 'Social',
    icon: 'i-lucide-users',
    link: '/products'
  },
  {
    title: 'Ruang Berita',
    desc: 'Portal berita modern dengan loading cepat dan manajemen redaksi terpadu.',
    category: 'News',
    icon: 'i-lucide-newspaper',
    link: '/blog/'
  },
  {
    title: 'Kabar Nusantara',
    desc: 'Media informasi daerah real-time dengan kategori berita lengkap dan responsif.',
    category: 'News',
    icon: 'i-lucide-newspaper',
    link: '/blog/'
  },
  {
    title: 'Komunitas Kreatif',
    desc: 'Ruang kolaborasi kreator dan forum diskusi interaktif berbasis web.',
    category: 'Social',
    icon: 'i-lucide-users',
    link: '/team/'
  },
  {
    title: 'Warta Digital',
    desc: 'Platform publikasi artikel, buletin, dan liputan teknologi terkini.',
    category: 'News',
    icon: 'i-lucide-newspaper',
    link: '/blog/'
  },
  {
    title: 'RunForMe (RFM)',
    desc: 'Bahasa pemrograman sistem dengan Dimensional Units, borrow checker, polyglot 10 bahasa dalam satu berkas, Timeline Engine, dan backend LLVM.',
    category: 'Teknologi',
    icon: 'i-lucide-cpu',
    link: '/products'
  }
]

const categories = [
  { name: 'Social', icon: 'i-lucide-users' },
  { name: 'News', icon: 'i-lucide-newspaper' },
  { name: 'Teknologi', icon: 'i-lucide-cpu' }
]

const filterCategory = ref<string | null>(null)

const filteredProjects = computed(() => {
  if (!filterCategory.value) return projects
  return projects.filter(p => p.category === filterCategory.value)
})
</script>

<template>
  <main class="bg-[#06070B] text-zinc-100">
    <div class="relative overflow-hidden border-b border-white/[0.08] bg-[#06070B] min-h-[540px] md:min-h-[620px] flex items-center">
      <ClientOnly>
        <OrcanityBlueOcean />
      </ClientOnly>
      <div class="pointer-events-none absolute inset-0 bg-gradient-to-b from-[#06070B]/70 via-[#06070B]/35 to-[#06070B]" />

      <section class="relative z-10 w-full max-w-7xl mx-auto px-5 sm:px-8 py-20 md:py-28">
        <div class="max-w-3xl">
          <h1 class="text-4xl sm:text-5xl md:text-6xl lg:text-[4.25rem] font-semibold tracking-[-0.035em] text-white leading-[1.04] mb-6">
            Karya Nyata,<br />
            Hasil Maksimal.
          </h1>

          <p class="text-sm sm:text-base md:text-lg text-zinc-300 max-w-xl mb-9 leading-relaxed">
            Orcanity merancang dan membangun website company profile, toko online, serta sistem informasi terpadu dengan arsitektur web terukur.
          </p>

          <div class="flex flex-wrap items-center gap-3">
            <a
              href="#portfolio"
              class="inline-flex items-center gap-2 px-5 py-2.5 bg-white text-zinc-950 text-sm font-semibold rounded-lg hover:bg-blue-500 hover:text-white transition-colors"
            >
              <span>Lihat Karya</span>
              <UIcon name="i-lucide-arrow-down" class="w-4 h-4" />
            </a>
            <NuxtLink
              to="/products"
              class="inline-flex items-center gap-2 px-5 py-2.5 border border-white/15 bg-[#0B0E17]/80 text-zinc-200 text-sm font-medium rounded-lg hover:bg-blue-500 hover:border-blue-500 hover:text-white transition-colors"
            >
              <span>Explore Products</span>
            </NuxtLink>
          </div>
        </div>
      </section>
    </div>

    <ImpactStats :stats="impactStats" />

    <OrcanityCommunityGrid id="community-grid" />

    <section id="portfolio" class="py-20 md:py-28 bg-[#06070B] border-b border-white/[0.08] scroll-mt-16">
      <div class="max-w-7xl mx-auto px-5 sm:px-8">
        <div class="flex flex-col md:flex-row md:items-end justify-between gap-6 mb-10 md:mb-12">
          <div>
            <h2 class="text-3xl sm:text-4xl md:text-5xl font-semibold tracking-[-0.025em] text-white leading-[1.1] mb-3">
              Apa yang telah kami<br />
              kembangkan?
            </h2>
            <p class="text-sm text-zinc-400 max-w-xl leading-relaxed">
              Perangkat lunak yang dapat Anda gunakan dan kembangkan bersama komunitas Orcanity.
            </p>
          </div>

          <button
            type="button"
            class="self-start md:self-auto px-5 py-2 rounded-lg border border-white/15 text-xs font-semibold text-white hover:bg-blue-600 hover:border-blue-600 transition-colors cursor-pointer shrink-0"
            @click="filterCategory = null"
          >
            Tampilkan Semua
          </button>
        </div>

        <div class="border border-white/[0.08] bg-[#0B0D14] rounded-none overflow-hidden">
          <div class="grid grid-cols-1 lg:grid-cols-[260px_1fr] lg:divide-x divide-white/[0.08]">
            <aside class="hidden lg:flex flex-col">
              <div class="h-12 px-5 flex items-center gap-2.5 border-b border-white/[0.08] text-[11px] font-mono font-bold uppercase tracking-widest text-zinc-300">
                <UIcon name="i-lucide-list-filter" class="w-3.5 h-3.5 text-blue-400" />
                <span>EXPLORE</span>
              </div>

              <div class="px-5 pt-7 pb-4">
                <h3 class="text-lg font-semibold tracking-tight text-white">Categories</h3>
              </div>

              <div class="flex flex-col border-t border-white/[0.08] divide-y divide-white/[0.08]">
                <button
                  type="button"
                  class="group w-full px-5 py-3.5 flex items-center gap-3 text-left text-sm font-medium transition-colors cursor-pointer"
                  :class="filterCategory === null ? 'bg-blue-600 text-white' : 'bg-[#0B0D14] text-zinc-400 hover:bg-blue-500/10 hover:text-blue-400'"
                  @click="filterCategory = null"
                >
                  <UIcon name="i-lucide-layout-grid" class="w-4 h-4 shrink-0 transition-colors" :class="filterCategory === null ? 'text-white' : 'text-zinc-500 group-hover:text-blue-400'" />
                  <span>Semua</span>
                </button>
                <button
                  v-for="cat in categories"
                  :key="cat.name"
                  type="button"
                  class="group w-full px-5 py-3.5 flex items-center gap-3 text-left text-sm font-medium transition-colors cursor-pointer"
                  :class="filterCategory === cat.name ? 'bg-blue-600 text-white' : 'bg-[#0B0D14] text-zinc-400 hover:bg-blue-500/10 hover:text-blue-400'"
                  @click="filterCategory = cat.name"
                >
                  <UIcon :name="cat.icon" class="w-4 h-4 shrink-0 transition-colors" :class="filterCategory === cat.name ? 'text-white' : 'text-zinc-500 group-hover:text-blue-400'" />
                  <span>{{ cat.name }}</span>
                </button>
              </div>
            </aside>

            <div class="flex flex-col min-w-0">
              <div class="min-h-12 px-4 sm:px-6 py-2.5 lg:py-0 flex items-center justify-between gap-4 border-b border-white/[0.08] overflow-x-auto">
                <div class="flex items-center gap-3 sm:gap-4 shrink-0">
                  <span class="hidden lg:inline text-[11px] font-mono font-bold uppercase tracking-widest text-zinc-300 shrink-0">
                    {{ filterCategory || 'Semua Proyek' }}
                  </span>

                  <div class="flex lg:hidden items-center gap-1.5">
                    <button
                      type="button"
                      class="px-3.5 py-1 rounded-full text-xs font-semibold transition-colors cursor-pointer"
                      :class="filterCategory === null ? 'bg-blue-600 text-white' : 'text-zinc-400 hover:bg-blue-500/15 hover:text-blue-400'"
                      @click="filterCategory = null"
                    >
                      Semua
                    </button>
                    <button
                      v-for="cat in categories"
                      :key="cat.name"
                      type="button"
                      class="px-3.5 py-1 rounded-full text-xs font-semibold transition-colors cursor-pointer"
                      :class="filterCategory === cat.name ? 'bg-blue-600 text-white' : 'text-zinc-400 hover:bg-blue-500/15 hover:text-blue-400'"
                      @click="filterCategory = cat.name"
                    >
                      {{ cat.name }}
                    </button>
                  </div>
                </div>

                <span class="hidden lg:inline text-xs font-mono text-zinc-500 shrink-0">{{ filteredProjects.length }} updates</span>
              </div>

              <div class="divide-y divide-white/[0.08]">
                <NuxtLink
                  v-for="(project, i) in filteredProjects"
                  :key="project.title"
                  :to="project.link"
                  class="group flex items-stretch justify-between hover:bg-blue-500/[0.05] transition-colors"
                >
                  <div class="flex items-start lg:items-center gap-4 px-4 sm:px-6 py-4 sm:py-5 flex-1 min-w-0">
                    <span class="w-7 h-7 rounded-full border border-white/15 bg-[#121622] text-zinc-200 group-hover:bg-blue-600 group-hover:text-white group-hover:border-blue-500 flex items-center justify-center text-xs font-bold shrink-0 transition-colors mt-0.5 lg:mt-0">
                      {{ i + 1 }}
                    </span>
                    <div class="min-w-0 flex-1">
                      <p class="text-sm md:text-[15px] text-zinc-300 font-medium leading-snug">
                        <span class="font-bold text-white">{{ project.title }}</span> — {{ project.desc }}
                      </p>
                      <span class="mt-1.5 inline-block lg:hidden text-[10px] font-mono font-bold uppercase tracking-wider text-blue-400">
                        {{ project.category }}
                      </span>
                    </div>
                  </div>

                  <div class="hidden lg:flex items-center gap-2.5 w-44 px-6 border-l border-white/[0.08] shrink-0">
                    <UIcon :name="project.icon" class="w-3.5 h-3.5 text-blue-400 shrink-0" />
                    <span class="text-[11px] font-mono font-bold uppercase tracking-wider text-zinc-200">
                      {{ project.category }}
                    </span>
                  </div>
                </NuxtLink>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <DownloadAppSection id="ecosystem" />

    <BlogSection />

    <SupportSection />

    <LocationSection />
  </main>
</template>

<style scoped>
::selection {
  background: rgba(59, 130, 246, 0.35);
  color: inherit;
}
</style>
