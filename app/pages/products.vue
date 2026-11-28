<script setup lang="ts">
useSeoMeta({
  title: 'Products — Orcanity',
  ogTitle: 'Products — Orcanity',
  description: 'Explore APIs, data products, AI tools, UI kits, and developer resources for building with Orcanity.',
  ogDescription: 'Explore APIs, data products, AI tools, UI kits, and developer resources for building with Orcanity.'
})

const products = [
  {
    name: 'Orcanity Web',
    category: 'Platform',
    icon: 'i-lucide-globe',
    desc: 'Platform web berkinerja tinggi, SEO-friendly, dan arsitektur siap skala.'
  },
  {
    name: 'Orcanity UI',
    category: 'Design System',
    icon: 'i-lucide-layout-grid',
    desc: 'Sistem desain antarmuka yang konsisten dan responsif di berbagai perangkat.'
  },
  {
    name: 'Orcanity Cloud',
    category: 'Infrastructure',
    icon: 'i-lucide-cloud',
    desc: 'Infrastruktur server dan deployment handal untuk menjaga stabilitas layanan digital.'
  },
  {
    name: 'Orcanity Data',
    category: 'Data',
    icon: 'i-lucide-database',
    desc: 'Pengelolaan basis data terstruktur dan real-time untuk analitik dan manajemen konten.'
  },
  {
    name: 'Orcanity API',
    category: 'Developer',
    icon: 'i-lucide-cpu',
    desc: 'Konektivitas layanan terpadu untuk integrasi antar modul dan automasi alur kerja.'
  },
  {
    name: 'Orcanity AI',
    category: 'Intelligence',
    icon: 'i-lucide-sparkles',
    desc: 'Integrasi kecerdasan buatan untuk otomasi cerdas dan personalisasi pengalaman pengguna.'
  }
]
</script>

<template>
  <main class="bg-[#06070B] text-zinc-100 min-h-screen">
    <section class="relative overflow-hidden bg-[#06070B] border-b border-white/[0.08] pt-24 pb-20 md:pt-32 md:pb-28">
      <div class="pointer-events-none absolute inset-0 overflow-hidden">
        <div class="absolute -top-24 right-[-5%] w-[520px] h-[520px] rounded-full bg-blue-600/20 blur-[120px]" />
        <div class="absolute bottom-[-80px] right-[18%] w-[300px] h-[220px] rounded-full bg-sky-500/15 blur-[90px]" />
      </div>

      <UContainer class="relative z-10">
        <div class="max-w-4xl">
          <div class="flex items-center gap-2.5 mb-6">
            <span class="w-1.5 h-1.5 rounded-full bg-blue-500" />
            <span class="text-[11px] font-mono font-bold uppercase tracking-[0.22em] text-zinc-300">
              PRODUCTS
            </span>
          </div>

          <h1 class="text-4xl sm:text-5xl md:text-6xl font-extrabold tracking-tight text-white leading-[1.08] mb-6">
            Find <span class="text-blue-400">Orcanity</span> products and tools for building
          </h1>

          <p class="text-base md:text-lg text-zinc-400 max-w-2xl leading-relaxed mb-10">
            Explore APIs, data products, AI tools, UI kits, commerce tools, and docs for building with Orcanity.
          </p>

          <div class="flex flex-wrap items-center gap-4">
            <a
              href="#products-list"
              class="group inline-flex items-center gap-3.5 pl-2 pr-6 py-2 rounded-full bg-blue-600 text-white text-sm font-semibold hover:bg-blue-500 transition-colors duration-200"
            >
              <span class="w-8 h-8 rounded-full bg-white text-blue-700 flex items-center justify-center transition-transform duration-200 group-hover:translate-x-0.5">
                <UIcon name="i-lucide-arrow-right" class="w-4 h-4" />
              </span>
              <span>Orcanity Developer Platform</span>
            </a>

            <a
              href="#products-list"
              class="inline-flex items-center gap-2 px-6 py-3 rounded-full border border-white/15 bg-[#0D1019] text-zinc-100 text-sm font-semibold hover:border-blue-500 hover:text-blue-400 transition-colors duration-200"
            >
              <span>Explore tools</span>
              <UIcon name="i-lucide-arrow-right" class="w-4 h-4" />
            </a>
          </div>
        </div>
      </UContainer>
    </section>

    <section id="products-list" class="py-20 md:py-24 bg-[#06070B]">
      <UContainer>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          <div
            v-for="product in products"
            :key="product.name"
            class="group p-7 rounded-xl border border-white/[0.08] bg-[#10131C] hover:border-blue-500/60 transition-colors duration-200"
          >
            <div class="flex items-center justify-between mb-6">
              <div class="w-11 h-11 rounded-xl bg-blue-600 text-white flex items-center justify-center">
                <UIcon :name="product.icon" class="w-5 h-5" />
              </div>
              <span class="text-[10px] font-mono font-bold uppercase tracking-widest text-zinc-500 group-hover:text-blue-400 transition-colors">
                {{ product.category }}
              </span>
            </div>

            <h2 class="text-lg font-extrabold text-white mb-2 group-hover:text-blue-400 transition-colors">
              {{ product.name }}
            </h2>
            <p class="text-sm text-zinc-400 leading-relaxed">
              {{ product.desc }}
            </p>
          </div>
        </div>
      </UContainer>
    </section>
  </main>
</template>
