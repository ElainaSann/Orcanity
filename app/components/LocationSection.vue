<script setup lang="ts">
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'

if (import.meta.client) {
  gsap.registerPlugin(ScrollTrigger)
}

const sectionRef = ref<HTMLElement | null>(null)

const communities = [
  {
    name: 's/swarasa',
    desc: 'All things Swarasa',
    members: '+12.5K members',
    banner: 'https://images.unsplash.com/photo-1522071820081-009f0129c71c?w=800&q=80',
    icon: 'i-lucide-sparkles',
    badgeClass: 'bg-zinc-100 text-zinc-950 border-zinc-200',
    link: '#'
  },
  {
    name: 's/swarasacommunity',
    desc: 'Diskusi produk & kolaborasi',
    members: '+8.4K members',
    banner: 'https://images.unsplash.com/photo-1515187029135-18ee286d815b?w=800&q=80',
    icon: 'i-lucide-users',
    badgeClass: 'bg-zinc-950 text-red-500 border-zinc-950',
    link: '#'
  },
  {
    name: 's/swarasadev',
    desc: 'Focused on Swarasa development',
    members: '+4.2K members',
    banner: 'https://images.unsplash.com/photo-1531482615713-2afd69097998?w=800&q=80',
    icon: 'i-lucide-code-2',
    badgeClass: 'bg-red-600 text-white border-red-600',
    link: '#'
  }
]

onMounted(async () => {
  await nextTick()
  if (!sectionRef.value) return

  const ctx = gsap.context(() => {
    gsap.from('.community-reveal', {
      scrollTrigger: {
        trigger: sectionRef.value,
        start: 'top 85%',
        toggleActions: 'play none none reverse'
      },
      y: 30,
      opacity: 0,
      duration: 1,
      stagger: 0.15,
      ease: 'power2.out'
    })
  }, sectionRef.value)

  onUnmounted(() => ctx.revert())
})
</script>

<template>
  <section
    id="community"
    ref="sectionRef"
    class="relative py-20 md:py-28 bg-white border-b border-zinc-200 overflow-hidden"
  >
    <UContainer>
      <!-- Header -->
      <div class="community-reveal text-center max-w-2xl mx-auto mb-14 space-y-3">
        <h2 class="text-3xl md:text-5xl font-extrabold tracking-tight text-zinc-950">
          Join an online community
        </h2>
        <p class="text-sm md:text-base text-zinc-600 leading-relaxed">
          Temukan komunitas Anda dan berpartisipasi bersama developer, kreator, serta penggiat teknologi di ekosistem Swarasa.
        </p>
      </div>

      <!-- 3-Column Community Grid -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
        <a
          v-for="item in communities"
          :key="item.name"
          :href="item.link"
          class="community-reveal group block"
        >
          <div class="relative aspect-[16/9] rounded-xl overflow-hidden bg-zinc-100 border border-zinc-200">
            <img
              :src="item.banner"
              :alt="item.name"
              class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
              loading="lazy"
            />
          </div>

          <div class="flex items-start gap-4 mt-5">
            <div
              class="w-14 h-14 rounded-xl border flex items-center justify-center shrink-0 transition-transform duration-300 group-hover:-translate-y-0.5"
              :class="item.badgeClass"
            >
              <UIcon :name="item.icon" class="w-7 h-7" />
            </div>

            <div class="min-w-0">
              <h3 class="text-lg font-extrabold text-zinc-950 group-hover:text-red-600 transition-colors truncate">
                {{ item.name }}
              </h3>
              <p class="text-xs sm:text-sm text-zinc-600 mt-0.5">
                {{ item.desc }}
              </p>
              <p class="text-xs font-medium text-zinc-500 mt-1">
                {{ item.members }}
              </p>
            </div>
          </div>
        </a>
      </div>

      <!-- CTA Button -->
      <div class="community-reveal mt-12 flex justify-center">
        <a
          href="https://wa.me/6285187153883"
          target="_blank"
          class="inline-flex items-center justify-center px-7 py-3.5 rounded-lg bg-red-600 hover:bg-red-700 text-white text-sm font-bold shadow-sm transition-all active:scale-95"
        >
          See all communities
        </a>
      </div>
    </UContainer>
  </section>
</template>
