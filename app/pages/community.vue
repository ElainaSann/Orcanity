<script setup lang="ts">
import ProductsBitGridBg from '@/components/ProductsBitGridBg.vue'

useSeoMeta({
  title: 'Community — Orcanity',
  ogTitle: 'Community — Orcanity',
  description: 'Bergabung bersama komunitas developer, kreator, dan builder di ekosistem Orcanity.',
  ogDescription: 'Bergabung bersama komunitas developer, kreator, dan builder di ekosistem Orcanity.'
})

const communities: Array<{
  name: string
  desc: string
  members: string
  banner: string
  icon?: string
  iconImage?: string
  badgeClass: string
  link: string
}> = [
  {
    name: 'Orcanity Community',
    desc: 'All things Orcanity',
    members: '+12.5K members',
    banner: '/blog/nuxt.png',
    iconImage: '/icon-wa.jpg',
    badgeClass: 'bg-white/10 text-white border-white/15',
    link: 'https://wa.me/6285187153883'
  },
  {
    name: 'Republic Orcanity',
    desc: 'Diskusi produk & kolaborasi',
    members: '+8.4K members',
    banner: '/blog/stack.png',
    iconImage: '/icon-discord.jpg',
    badgeClass: 'bg-[#0E1320] text-blue-400 border-blue-500/30',
    link: '/products'
  },
  {
    name: 'o/orcanitydev',
    desc: 'Focused on Orcanity development',
    members: '+4.2K members',
    banner: '/blog/ts.png',
    icon: 'i-lucide-code-2',
    badgeClass: 'bg-blue-600 text-white border-blue-500',
    link: '/blog/'
  }
]

const activities = [
  {
    icon: 'i-lucide-message-square-code',
    title: 'Diskusi Teknis & Review Kode',
    desc: 'Bahas arsitektur web modern, Nuxt, TypeScript, dan optimasi performa bersama sesama engineer.'
  },
  {
    icon: 'i-lucide-git-pull-request',
    title: 'Kolaborasi Open Source',
    desc: 'Ikut berkontribusi membangun komponen antarmuka, modul utilitas, dan produk digital ekosistem Orcanity.'
  },
  {
    icon: 'i-lucide-rocket',
    title: 'Showcase Karya Anggota',
    desc: 'Bagikan proyek, eksperimen produk, dan dapatkan masukan konstruktif dari developer dan desainer lain.'
  }
]
</script>

<template>
  <main class="bg-[#06070B] text-zinc-100 min-h-screen">
    <section class="relative overflow-hidden bg-[#06070B] border-b border-white/[0.08] pt-24 pb-20 md:pt-32 md:pb-28">
      <ProductsBitGridBg />

      <UContainer class="relative z-10">
        <div class="max-w-4xl">
          <h1 class="text-4xl sm:text-5xl md:text-6xl lg:text-[4.25rem] font-semibold tracking-[-0.035em] text-white leading-[1.04] mb-6">
            Join the <span class="text-blue-400">Orcanity</span> community and build together
          </h1>

          <p class="text-base md:text-lg text-zinc-400 max-w-2xl leading-relaxed mb-10">
            Temukan komunitas Anda dan berpartisipasi bersama developer, kreator, serta penggiat teknologi di ekosistem Orcanity.
          </p>

          <div class="flex flex-wrap items-center gap-4">
            <a
              href="https://wa.me/6285187153883"
              target="_blank"
              class="group inline-flex items-center gap-3.5 pl-2 pr-6 py-2 rounded-full bg-blue-600 text-white text-sm font-semibold hover:bg-blue-500 transition-colors duration-200"
            >
              <span class="w-8 h-8 rounded-full bg-white text-blue-700 flex items-center justify-center transition-transform duration-200 group-hover:translate-x-0.5">
                <UIcon name="i-lucide-arrow-right" class="w-4 h-4" />
              </span>
              <span>Gabung Komunitas</span>
            </a>

            <NuxtLink
              to="/team/"
              class="inline-flex items-center gap-2 px-6 py-3 rounded-full border border-white/15 bg-[#0D1019] text-zinc-100 text-sm font-semibold hover:border-blue-500 hover:text-blue-400 transition-colors duration-200"
            >
              <span>Kenali Tim</span>
              <UIcon name="i-lucide-arrow-right" class="w-4 h-4" />
            </NuxtLink>
          </div>
        </div>
      </UContainer>
    </section>

    <section class="py-20 md:py-24 bg-[#06070B] border-b border-white/[0.08]">
      <UContainer>
        <div class="max-w-2xl mb-14 space-y-3">
          <h2 class="text-3xl md:text-5xl font-semibold tracking-[-0.025em] text-white">
            Ruang Komunitas
          </h2>
          <p class="text-sm md:text-base text-zinc-400 leading-relaxed">
            Pilih kanal diskusi dan kolaborasi yang paling sesuai dengan minat pengembangan Anda.
          </p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
          <NuxtLink
            v-for="item in communities"
            :key="item.name"
            :to="item.link"
            :target="item.link.startsWith('http') ? '_blank' : undefined"
            class="group block"
          >
            <div class="relative aspect-[16/9] rounded-xl overflow-hidden bg-[#10131C] border border-white/[0.08]">
              <img
                :src="item.banner"
                :alt="item.name"
                class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
                loading="lazy"
              />
            </div>

            <div class="flex items-start gap-4 mt-5">
              <div
                class="w-14 h-14 rounded-xl border flex items-center justify-center shrink-0 overflow-hidden transition-transform duration-300 group-hover:-translate-y-0.5"
                :class="item.badgeClass"
              >
                <img
                  v-if="item.iconImage"
                  :src="item.iconImage"
                  :alt="item.name"
                  class="w-full h-full object-cover"
                  loading="lazy"
                />
                <UIcon v-else-if="item.icon" :name="item.icon" class="w-7 h-7" />
              </div>

              <div class="min-w-0">
                <h3 class="text-lg font-bold text-white group-hover:text-blue-400 transition-colors truncate">
                  {{ item.name }}
                </h3>
                <p class="text-xs sm:text-sm text-zinc-400 mt-0.5">
                  {{ item.desc }}
                </p>
                <p class="text-xs font-medium text-zinc-500 mt-1">
                  {{ item.members }}
                </p>
              </div>
            </div>
          </NuxtLink>
        </div>
      </UContainer>
    </section>

    <section class="py-20 md:py-24 bg-[#06070B]">
      <UContainer>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div
            v-for="activity in activities"
            :key="activity.title"
            class="p-7 rounded-xl border border-white/[0.08] bg-[#10131C] hover:border-blue-500/60 transition-colors duration-200"
          >
            <div class="w-11 h-11 rounded-xl bg-blue-600 text-white flex items-center justify-center mb-6">
              <UIcon :name="activity.icon" class="w-5 h-5" />
            </div>
            <h3 class="text-lg font-extrabold text-white mb-2">
              {{ activity.title }}
            </h3>
            <p class="text-sm text-zinc-400 leading-relaxed">
              {{ activity.desc }}
            </p>
          </div>
        </div>
      </UContainer>
    </section>
  </main>
</template>
