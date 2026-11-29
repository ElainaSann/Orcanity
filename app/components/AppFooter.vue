<script setup lang="ts">
const columns = [
  {
    label: 'Portofolio',
    children: [
      { label: 'Semua Proyek', to: '/#portfolio' },
      { label: 'Ekosistem', to: '/#ecosystem' },
      { label: 'Products', to: '/products' },
      { label: 'Community', to: '/community' }
    ]
  },
  {
    label: 'Layanan',
    children: [
      { label: 'Arsitektur Web', to: '/#community-grid' },
      { label: 'Solusi Digital', to: '/akademik/jurusan' },
      { label: 'Kompetensi', to: '/akademik/kurikulum' },
      { label: 'Dukungan', to: '/#support' }
    ]
  },
  {
    label: 'Perusahaan',
    children: [
      { label: 'Tim Kami', to: '/team/' },
      { label: 'Blog', to: '/blog/' },
      { label: 'Komunitas', to: '/#community' },
      { label: 'Changelog', to: '/changelog' }
    ]
  },
  {
    label: 'Info',
    children: [
      { label: 'Beranda', to: '/' },
      { label: 'Dokumentasi', to: '/docs' },
      { label: 'WhatsApp', to: 'https://wa.me/6285187153883' },
      { label: 'GitHub', to: 'https://github.com/ElainaSann' }
    ]
  }
]

const socialLinks = [
  { icon: 'i-simple-icons-github', to: 'https://github.com/ElainaSann', label: 'GitHub' },
  { icon: 'i-simple-icons-instagram', to: 'https://www.instagram.com/silokusuma', label: 'Instagram' },
  { icon: 'i-simple-icons-whatsapp', to: 'https://wa.me/6285187153883', label: 'WhatsApp' }
]
</script>

<template>
  <footer class="bg-[#06070B] pt-20 pb-12 overflow-hidden border-t border-white/[0.08]">
    <UContainer>
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-14 mb-20 relative z-20">
        <div class="lg:col-span-4 space-y-6">
          <div class="flex items-center gap-2">
            <span class="text-2xl font-black tracking-tight text-white">Orca<span class="text-blue-500">nity</span></span>
          </div>

          <p class="text-xs font-medium uppercase tracking-[0.18em] text-zinc-400 leading-relaxed max-w-[300px]">
            Portfolio &amp; engineering studio &mdash; pengembangan website, antarmuka, dan sistem digital.
          </p>

          <div class="flex items-center gap-5">
            <NuxtLink
              v-for="social in socialLinks"
              :key="social.label"
              :to="social.to"
              target="_blank"
              :aria-label="social.label"
              class="text-zinc-500 hover:text-blue-400 transition-colors p-1.5"
            >
              <UIcon :name="social.icon" class="w-5 h-5 shrink-0" />
            </NuxtLink>
          </div>

          <div class="flex items-center gap-6 text-[10px] font-mono uppercase tracking-[0.25em] text-zinc-500">
            <span>&copy; {{ new Date().getFullYear() }} Orcanity</span>
          </div>
        </div>

        <div class="lg:col-span-8 grid grid-cols-2 md:grid-cols-4 gap-10">
          <div v-for="col in columns" :key="col.label" class="space-y-4">
            <h3 class="text-[11px] font-mono font-semibold uppercase tracking-[0.22em] text-zinc-500">{{ col.label }}</h3>
            <ul class="space-y-3">
              <li v-for="link in col.children" :key="link.label">
                <NuxtLink
                  :to="link.to"
                  :target="link.to.startsWith('http') ? '_blank' : undefined"
                  class="text-[13px] font-medium text-zinc-400 hover:text-white transition-colors"
                >
                  {{ link.label }}
                </NuxtLink>
              </li>
            </ul>
          </div>
        </div>
      </div>

      <div class="relative mt-16 select-none pointer-events-none">
        <h2 class="text-[clamp(64px,21vw,340px)] font-[1000] leading-none tracking-[-0.08em] uppercase whitespace-nowrap -mb-[0.2em]">
          <span class="text-white">Orca</span><span class="text-blue-500">nity</span>
        </h2>
      </div>
    </UContainer>
  </footer>
</template>
