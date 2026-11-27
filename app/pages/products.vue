<script setup lang="ts">
useSeoMeta({
  title: 'Products — Swarasa',
  ogTitle: 'Products — Swarasa',
  description: 'Explore APIs, data products, AI tools, UI kits, and developer resources for building with Swarasa.',
  ogDescription: 'Explore APIs, data products, AI tools, UI kits, and developer resources for building with Swarasa.'
})

const products = [
  {
    name: 'Swara Web',
    category: 'Platform',
    icon: 'i-lucide-globe',
    desc: 'Platform web modern dengan performa tinggi, SEO-friendly, dan arsitektur siap skala.'
  },
  {
    name: 'Swara UI',
    category: 'Design System',
    icon: 'i-lucide-layout-grid',
    desc: 'Sistem desain antarmuka yang konsisten, bersih, dan responsif di berbagai perangkat.'
  },
  {
    name: 'Swara Cloud',
    category: 'Infrastructure',
    icon: 'i-lucide-cloud',
    desc: 'Infrastruktur server dan deployment handal untuk menjaga stabilitas layanan digital.'
  },
  {
    name: 'Swara Data',
    category: 'Data',
    icon: 'i-lucide-database',
    desc: 'Pengelolaan basis data terstruktur dan real-time untuk analitik dan manajemen konten.'
  },
  {
    name: 'Swara API',
    category: 'Developer',
    icon: 'i-lucide-cpu',
    desc: 'Konektivitas layanan terpadu untuk integrasi antar modul dan automasi alur kerja.'
  },
  {
    name: 'Swara AI',
    category: 'Intelligence',
    icon: 'i-lucide-sparkles',
    desc: 'Integrasi kecerdasan buatan untuk otomasi cerdas dan personalisasi pengalaman pengguna.'
  }
]
</script>

<template>
  <main class="bg-white text-zinc-950 min-h-screen">
    <!-- Hero Section -->
    <section class="relative overflow-hidden bg-white border-b border-zinc-200 pt-24 pb-20 md:pt-32 md:pb-28">
      <!-- Subtle Red Ambient Glows on the right (Light theme equivalent) -->
      <div class="pointer-events-none absolute inset-0 overflow-hidden">
        <div class="absolute -top-24 right-[-5%] w-[520px] h-[520px] rounded-full bg-red-500/10 blur-[120px]" />
        <div class="absolute bottom-[-80px] right-[18%] w-[300px] h-[220px] rounded-full bg-red-600/15 blur-[90px]" />
      </div>

      <UContainer class="relative z-10">
        <div class="max-w-4xl">
          <!-- Eyebrow -->
          <div class="flex items-center gap-2.5 mb-6">
            <span class="w-1.5 h-1.5 rounded-full bg-red-600" />
            <span class="text-[11px] font-mono font-bold uppercase tracking-[0.22em] text-zinc-900">
              PRODUCTS
            </span>
          </div>

          <!-- Heading -->
          <h1 class="text-4xl sm:text-5xl md:text-6xl font-extrabold tracking-tight text-zinc-950 leading-[1.08] mb-6">
            Find <span class="text-red-600">Swarasa</span> products and tools for building
          </h1>

          <!-- Subtitle -->
          <p class="text-base md:text-lg text-zinc-600 max-w-2xl leading-relaxed mb-10">
            Explore APIs, data products, AI tools, UI kits, commerce tools, and docs for building with Swarasa.
          </p>

          <!-- CTA Buttons -->
          <div class="flex flex-wrap items-center gap-4">
            <a
              href="#products-list"
              class="group inline-flex items-center gap-3.5 pl-2 pr-6 py-2 rounded-full bg-zinc-950 text-white text-sm font-semibold hover:bg-red-600 transition-colors duration-200"
            >
              <span class="w-8 h-8 rounded-full bg-white text-zinc-950 flex items-center justify-center transition-transform duration-200 group-hover:translate-x-0.5">
                <UIcon name="i-lucide-arrow-right" class="w-4 h-4" />
              </span>
              <span>Swarasa Developer Platform</span>
            </a>

            <a
              href="#products-list"
              class="inline-flex items-center gap-2 px-6 py-3 rounded-full border border-zinc-300 bg-white text-zinc-950 text-sm font-semibold hover:border-red-600 hover:text-red-600 transition-colors duration-200"
            >
              <span>Explore tools</span>
              <UIcon name="i-lucide-arrow-right" class="w-4 h-4" />
            </a>
          </div>
        </div>
      </UContainer>
    </section>

    <!-- Products List -->
    <section id="products-list" class="py-20 md:py-24 bg-white">
      <UContainer>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          <div
            v-for="product in products"
            :key="product.name"
            class="group p-7 border border-zinc-200 bg-white hover:border-red-600 transition-colors duration-200"
          >
            <div class="flex items-center justify-between mb-6">
              <div class="w-11 h-11 rounded-xl bg-red-600 text-white flex items-center justify-center">
                <UIcon :name="product.icon" class="w-5 h-5" />
              </div>
              <span class="text-[10px] font-mono font-bold uppercase tracking-widest text-zinc-500 group-hover:text-red-600 transition-colors">
                {{ product.category }}
              </span>
            </div>

            <h2 class="text-lg font-extrabold text-zinc-950 mb-2 group-hover:text-red-600 transition-colors">
              {{ product.name }}
            </h2>
            <p class="text-sm text-zinc-600 leading-relaxed">
              {{ product.desc }}
            </p>
          </div>
        </div>
      </UContainer>
    </section>
  </main>
</template>
