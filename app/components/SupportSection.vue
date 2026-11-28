<script setup lang="ts">
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
import IndonesiaNetworkMap from '@/components/IndonesiaNetworkMap.vue'

if (import.meta.client) {
  gsap.registerPlugin(ScrollTrigger)
}

const sectionRef = ref<HTMLElement | null>(null)

const paymentMethods: Array<{ name: string, logo?: string }> = [
  { name: 'GoPay', logo: '/images/payments/gopay.png' },
  { name: 'OVO', logo: '/images/payments/ovo.png' },
  { name: 'ShopeePay', logo: '/images/payments/shopeepay.png' },
  { name: 'Jenius' },
  { name: 'DANA', logo: '/images/payments/dana.png' },
  { name: 'QRIS' },
  { name: 'LinkAja!' },
  { name: 'Mandiri' },
  { name: 'BCA' },
  { name: 'BRI' },
  { name: 'BNI' },
  { name: 'JCB' },
  { name: 'Permata Bank' },
  { name: 'American Express', logo: '/images/payments/amex.png' },
  { name: 'Mastercard' },
  { name: 'UOB EZ Pay' },
  { name: 'VISA' }
]

onMounted(async () => {
  await nextTick()
  if (!sectionRef.value) return

  const ctx = gsap.context(() => {
    gsap.from('.support-reveal', {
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
    id="support"
    ref="sectionRef"
    class="relative py-20 md:py-28 bg-white border-b border-zinc-200 overflow-hidden"
  >
    <UContainer>
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-10 items-center">
        <!-- Left Column: Copy, Payment Logos, CTA -->
        <div class="lg:col-span-6 space-y-6">
          <h2 class="support-reveal text-3xl sm:text-4xl md:text-5xl font-extrabold tracking-tight text-zinc-950 leading-[1.15]">
            Dukung Karya Kita Menuju Panggung Dunia
          </h2>

          <p class="support-reveal text-sm md:text-base text-zinc-600 leading-relaxed max-w-xl">
            Sobat dapat mendukung kami developer dan pengembangan karya melalui banyak metode pembayaran loh!
          </p>

          <!-- Payment Methods -->
          <div class="support-reveal flex flex-wrap items-center gap-2 pt-1">
            <template
              v-for="method in paymentMethods"
              :key="method.name"
            >
              <div
                v-if="method.logo"
                class="w-24 h-12 flex items-center justify-center rounded-lg border border-zinc-200 bg-white px-2"
              >
                <img
                  :src="method.logo"
                  :alt="method.name"
                  class="max-h-7 max-w-[76px] w-auto h-auto object-contain"
                  loading="lazy"
                >
              </div>
              <div
                v-else
                class="w-24 h-12 flex items-center justify-center rounded-lg border border-dashed border-zinc-300 bg-zinc-50 px-2 text-center text-[10px] font-semibold leading-tight text-zinc-500"
              >
                <span>{{ method.name }}</span>
              </div>
            </template>
          </div>

          <div class="support-reveal pt-2">
            <a
              href="https://wa.me/6285187153883"
              target="_blank"
              class="inline-flex items-center gap-3 px-6 py-3 rounded-full bg-zinc-950 text-sm font-bold text-white hover:bg-red-600 transition-colors active:scale-95"
            >
              <span>Dukung kami</span>
              <UIcon
                name="i-lucide-arrow-right"
                class="w-4 h-4 shrink-0"
              />
            </a>
          </div>
        </div>

        <!-- Right Column: 3D Three.js Indonesia Red Network Map -->
        <div class="lg:col-span-6 support-reveal">
          <ClientOnly>
            <IndonesiaNetworkMap />
            <template #fallback>
              <div class="w-full aspect-[4/3] rounded-2xl border border-zinc-200 bg-zinc-50 flex items-center justify-center text-xs font-mono text-zinc-400">
                Loading 3D Network Map...
              </div>
            </template>
          </ClientOnly>
        </div>
      </div>
    </UContainer>
  </section>
</template>
