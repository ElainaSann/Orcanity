<script setup lang="ts">
import { useSeoMeta } from '#imports'

useSeoMeta({
  title: 'Tentang Orcanity',
  description: 'Informasi lengkap tentang Orcanity — jasa pembuatan website, hosting, domain, game server, dan aplikasi Android di Semarang, Indonesia.',
  ogTitle: 'Tentang Orcanity — Solusi Digital Terpercaya',
  ogDescription: 'Pelajari lebih lanjut tentang Orcanity dan layanan digital yang kami tawarkan untuk bisnis Anda.',
  ogImage: '/logo.png',
  twitterCard: 'summary_large_image',
  robots: 'index, follow'
})
</script>

<template>
  <main class="relative min-h-[70vh] flex items-center justify-center overflow-hidden bg-[#06070B] text-zinc-100">
    <div class="absolute inset-0 z-0">
      <div class="absolute inset-0 bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-blue-500/15 via-transparent to-transparent" />
      <StarsBg class="absolute inset-0 opacity-20" />
    </div>

    <UContainer class="relative z-10 w-full pt-32 pb-24 text-center">
      <div class="max-w-4xl mx-auto flex flex-col items-center">
        <UBadge color="primary" variant="soft" class="mb-6 font-medium tracking-wide ring-1 ring-blue-500/30 backdrop-blur-sm px-4 py-1.5" size="md">
          <UIcon name="i-lucide-book-open" class="w-4 h-4 mr-2" />
          Katalog Akademik
        </UBadge>

        <h1 class="text-4xl md:text-6xl lg:text-7xl font-extrabold tracking-tight text-white mb-8 leading-[1.1]">
          Kurikulum Berbasis <br class="hidden sm:block" />
          <span class="text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-blue-600">Industri &amp; Karakter</span>
        </h1>

        <p class="text-lg md:text-xl text-zinc-400 mb-10 leading-relaxed max-w-2xl mx-auto font-light">
          Mempersiapkan generasi unggul yang tidak hanya kompeten di bidang teknologi,
          tetapi juga memiliki pondasi akhlak yang kuat menghadapi tantangan global.
        </p>

        <div class="flex flex-col sm:flex-row items-center gap-4">
          <UButton
            size="xl"
            color="primary"
            variant="solid"
            trailing-icon="i-lucide-arrow-right"
            class="w-full sm:w-auto font-semibold shadow-lg shadow-blue-500/25 hover:shadow-blue-500/40 transition-shadow transition-transform hover:-translate-y-0.5"
          >
            Pelajari Kompetensi
          </UButton>
          <UButton
            size="xl"
            color="neutral"
            variant="ghost"
            icon="i-lucide-download"
            class="w-full sm:w-auto font-medium hover:bg-white/10 text-zinc-300 hover:text-white"
          >
            Unduh Silabus
          </UButton>
        </div>
      </div>
    </UContainer>
  </main>
</template>
