<script setup lang="ts">
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
import IndonesiaNetworkMap from '@/components/IndonesiaNetworkMap.vue'

if (import.meta.client) {
  gsap.registerPlugin(ScrollTrigger)
}

const sectionRef = ref<HTMLElement | null>(null)

const paymentMethods = [
  { name: 'GoPay', code: 'gopay' },
  { name: 'OVO', code: 'ovo' },
  { name: 'ShopeePay', code: 'shopeepay' },
  { name: 'Jenius', code: 'jenius' },
  { name: 'DANA', code: 'dana' },
  { name: 'QRIS', code: 'qris' },
  { name: 'LinkAja!', code: 'linkaja' },
  { name: 'Mandiri', code: 'mandiri' },
  { name: 'BCA', code: 'bca' },
  { name: 'BRI', code: 'bri' },
  { name: 'BNI', code: 'bni' },
  { name: 'JCB', code: 'jcb' },
  { name: 'Permata', code: 'permata' },
  { name: 'Amex', code: 'amex' },
  { name: 'Mastercard', code: 'mastercard' },
  { name: 'UOB', code: 'uob' },
  { name: 'VISA', code: 'visa' }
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
      y: 24,
      opacity: 0,
      duration: 0.7,
      stagger: 0.1,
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
    class="relative py-20 md:py-28 bg-[#06070B] border-b border-white/[0.08] overflow-hidden scroll-mt-16"
  >
    <UContainer>
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-10 items-center">
        <div class="lg:col-span-6 space-y-6">
          <h2 class="support-reveal text-3xl sm:text-4xl md:text-5xl font-semibold tracking-[-0.025em] text-white leading-[1.12]">
            Dukung Karya Kita Menuju Panggung Dunia
          </h2>

          <p class="support-reveal text-sm md:text-base text-zinc-400 leading-relaxed max-w-xl">
            Sobat dapat mendukung developer Orcanity dan pengembangan karya melalui banyak metode pembayaran.
          </p>

          <div class="support-reveal flex flex-wrap items-center gap-2 pt-1">
            <div
              v-for="method in paymentMethods"
              :key="method.code"
              :title="method.name"
              class="w-24 h-12 flex items-center justify-center rounded-lg border border-white/[0.1] bg-[#0D1018] px-2.5"
            >
              <svg v-if="method.code === 'gopay'" viewBox="0 0 96 28" class="w-full h-7" fill="none" aria-label="GoPay">
                <circle cx="14" cy="14" r="8" fill="#00AED6" />
                <circle cx="14" cy="14" r="3.5" fill="#0D1018" />
                <text x="27" y="18" fill="#F4F4F5" font-size="12" font-weight="700" font-family="Inter, sans-serif">gopay</text>
              </svg>

              <svg v-else-if="method.code === 'ovo'" viewBox="0 0 96 28" class="w-full h-7" fill="none" aria-label="OVO">
                <circle cx="16" cy="14" r="8" stroke="#8B5CF6" stroke-width="2.5" />
                <text x="30" y="18" fill="#C4B5FD" font-size="13" font-weight="800" font-family="Inter, sans-serif">OVO</text>
              </svg>

              <svg v-else-if="method.code === 'shopeepay'" viewBox="0 0 96 28" class="w-full h-7" fill="none" aria-label="ShopeePay">
                <rect x="6" y="7" width="14" height="14" rx="3" fill="#F97316" />
                <path d="M10 10c0-2 6-2 6 0" stroke="#F97316" stroke-width="1.6" />
                <text x="24" y="17.5" fill="#FDBA74" font-size="10.5" font-weight="700" font-family="Inter, sans-serif">ShopeePay</text>
              </svg>

              <svg v-else-if="method.code === 'jenius'" viewBox="0 0 96 28" class="w-full h-7" fill="none" aria-label="Jenius">
                <circle cx="14" cy="14" r="7" fill="#0EA5E9" />
                <path d="M12 10v6a2 2 0 0 1-2 2" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" />
                <text x="26" y="18" fill="#7DD3FC" font-size="12" font-weight="700" font-family="Inter, sans-serif">Jenius</text>
              </svg>

              <svg v-else-if="method.code === 'dana'" viewBox="0 0 96 28" class="w-full h-7" fill="none" aria-label="DANA">
                <rect x="7" y="7" width="14" height="14" rx="7" fill="#1D9BF0" />
                <path d="M10.5 14.5c2.2-1.8 4.8-1.8 7 0" stroke="#FFFFFF" stroke-width="1.7" stroke-linecap="round" />
                <text x="26" y="18" fill="#60A5FA" font-size="12.5" font-weight="800" font-family="Inter, sans-serif">DANA</text>
              </svg>

              <svg v-else-if="method.code === 'qris'" viewBox="0 0 96 28" class="w-full h-7" fill="none" aria-label="QRIS">
                <rect x="8" y="6" width="6" height="6" stroke="#F4F4F5" stroke-width="1.6" />
                <rect x="17" y="6" width="6" height="6" stroke="#F4F4F5" stroke-width="1.6" />
                <rect x="8" y="15" width="6" height="6" stroke="#F4F4F5" stroke-width="1.6" />
                <rect x="17" y="15" width="6" height="6" fill="#3B82F6" />
                <text x="29" y="18" fill="#F4F4F5" font-size="12.5" font-weight="800" font-family="Inter, sans-serif">QRIS</text>
              </svg>

              <svg v-else-if="method.code === 'linkaja'" viewBox="0 0 96 28" class="w-full h-7" fill="none" aria-label="LinkAja">
                <rect x="7" y="6" width="15" height="15" rx="4" fill="#EF4444" />
                <path d="M12 10v8h5" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" />
                <text x="26" y="18" fill="#FCA5A5" font-size="11.5" font-weight="700" font-family="Inter, sans-serif">LinkAja!</text>
              </svg>

              <svg v-else-if="method.code === 'mandiri'" viewBox="0 0 96 28" class="w-full h-7" fill="none" aria-label="Mandiri">
                <path d="M8 10h16l-3 3H11l-3-3Zm2 5h14l-3 3H13l-3-3Z" fill="#FACC15" />
                <text x="28" y="18" fill="#93C5FD" font-size="11.5" font-weight="700" font-family="Inter, sans-serif">mandiri</text>
              </svg>

              <svg v-else-if="method.code === 'bca'" viewBox="0 0 96 28" class="w-full h-7" fill="none" aria-label="BCA">
                <circle cx="15" cy="14" r="7" stroke="#3B82F6" stroke-width="2" />
                <path d="M11 14h8M15 10v8" stroke="#60A5FA" stroke-width="1.5" />
                <text x="28" y="18.5" fill="#60A5FA" font-size="13.5" font-weight="800" font-family="Inter, sans-serif">BCA</text>
              </svg>

              <svg v-else-if="method.code === 'bri'" viewBox="0 0 96 28" class="w-full h-7" fill="none" aria-label="BRI">
                <rect x="8" y="6" width="14" height="16" rx="2.5" fill="#2563EB" />
                <path d="M12 10h5a2 2 0 0 1 0 4h-5v-4Zm0 4h5.5a2 2 0 0 1 0 4H12v-4Z" stroke="#FFFFFF" stroke-width="1.4" />
                <text x="28" y="18.5" fill="#93C5FD" font-size="13.5" font-weight="800" font-family="Inter, sans-serif">BRI</text>
              </svg>

              <svg v-else-if="method.code === 'bni'" viewBox="0 0 96 28" class="w-full h-7" fill="none" aria-label="BNI">
                <rect x="8" y="7" width="14" height="14" rx="3" fill="#F97316" />
                <path d="M11 17l4-6 4 6" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" />
                <text x="28" y="18.5" fill="#FDBA74" font-size="13.5" font-weight="800" font-family="Inter, sans-serif">BNI</text>
              </svg>

              <svg v-else-if="method.code === 'jcb'" viewBox="0 0 96 28" class="w-full h-7" fill="none" aria-label="JCB">
                <rect x="10" y="6" width="8" height="16" rx="2" fill="#2563EB" />
                <rect x="20" y="6" width="8" height="16" rx="2" fill="#EF4444" />
                <rect x="30" y="6" width="8" height="16" rx="2" fill="#22C55E" />
                <text x="45" y="18.5" fill="#F4F4F5" font-size="12.5" font-weight="800" font-family="Inter, sans-serif">JCB</text>
              </svg>

              <svg v-else-if="method.code === 'permata'" viewBox="0 0 96 28" class="w-full h-7" fill="none" aria-label="Permata Bank">
                <polygon points="14,5 21,14 14,23 7,14" fill="#10B981" />
                <text x="26" y="18" fill="#E4E4E7" font-size="11.5" font-weight="700" font-family="Inter, sans-serif">Permata</text>
              </svg>

              <svg v-else-if="method.code === 'amex'" viewBox="0 0 96 28" class="w-full h-7" fill="none" aria-label="American Express">
                <rect x="8" y="6" width="18" height="16" rx="3" fill="#0284C7" />
                <path d="M11 18l3-8 3 8M12 15.5h4" stroke="#FFFFFF" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" />
                <text x="31" y="18" fill="#7DD3FC" font-size="12" font-weight="800" font-family="Inter, sans-serif">AMEX</text>
              </svg>

              <svg v-else-if="method.code === 'mastercard'" viewBox="0 0 96 28" class="w-full h-7" fill="none" aria-label="Mastercard">
                <circle cx="17" cy="14" r="7" fill="#EF4444" fill-opacity="0.9" />
                <circle cx="25" cy="14" r="7" fill="#F59E0B" fill-opacity="0.9" />
                <text x="37" y="17.5" fill="#E4E4E7" font-size="10.5" font-weight="700" font-family="Inter, sans-serif">Master</text>
              </svg>

              <svg v-else-if="method.code === 'uob'" viewBox="0 0 96 28" class="w-full h-7" fill="none" aria-label="UOB">
                <rect x="8" y="7" width="4" height="14" rx="1" fill="#3B82F6" />
                <rect x="14" y="7" width="4" height="14" rx="1" fill="#EF4444" />
                <rect x="20" y="7" width="4" height="14" rx="1" fill="#3B82F6" />
                <text x="31" y="18.5" fill="#F4F4F5" font-size="13" font-weight="800" font-family="Inter, sans-serif">UOB</text>
              </svg>

              <svg v-else viewBox="0 0 96 28" class="w-full h-7" fill="none" aria-label="VISA">
                <path d="M10 9l5 10 5-10" stroke="#60A5FA" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" />
                <text x="27" y="18.5" fill="#93C5FD" font-size="13.5" font-weight="800" font-style="italic" font-family="Inter, sans-serif">VISA</text>
              </svg>
            </div>
          </div>

          <div class="support-reveal pt-2">
            <a
              href="https://wa.me/6285187153883"
              target="_blank"
              class="inline-flex items-center gap-3 px-6 py-3 rounded-lg bg-blue-600 text-sm font-semibold text-white hover:bg-blue-500 transition-colors"
            >
              <span>Dukung kami</span>
              <UIcon
                name="i-lucide-arrow-right"
                class="w-4 h-4 shrink-0"
              />
            </a>
          </div>
        </div>

        <div class="lg:col-span-6 support-reveal">
          <ClientOnly>
            <IndonesiaNetworkMap />
            <template #fallback>
              <div class="w-full aspect-[4/3] rounded-2xl border border-white/[0.08] bg-[#0B0E17] flex items-center justify-center text-xs font-mono text-zinc-400">
                Loading 3D Network Map...
              </div>
            </template>
          </ClientOnly>
        </div>
      </div>
    </UContainer>
  </section>
</template>
