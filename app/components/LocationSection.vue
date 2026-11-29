<script setup lang="ts">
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
    link: '/team/'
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
</script>

<template>
  <section
    id="community"
    class="relative py-20 md:py-28 bg-[#06070B] border-b border-white/[0.08] overflow-hidden scroll-mt-16"
  >
    <UContainer>
      <div class="text-center max-w-2xl mx-auto mb-14 space-y-3">
        <h2 class="text-3xl md:text-5xl font-semibold tracking-[-0.025em] text-white">
          Join an online community
        </h2>
        <p class="text-sm md:text-base text-zinc-400 leading-relaxed">
          Temukan komunitas Anda dan berpartisipasi bersama developer, kreator, serta penggiat teknologi di ekosistem Orcanity.
        </p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
        <NuxtLink
          v-for="item in communities"
          :key="item.name"
          :to="item.link"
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

      <div class="mt-12 flex justify-center">
        <a
          href="https://wa.me/6285187153883"
          target="_blank"
          class="inline-flex items-center justify-center px-6 py-3 rounded-lg bg-blue-600 hover:bg-blue-500 text-white text-sm font-semibold transition-colors"
        >
          Hubungi Komunitas
        </a>
      </div>
    </UContainer>
  </section>
</template>
