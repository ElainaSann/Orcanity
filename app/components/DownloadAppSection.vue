<script setup lang="ts">
const ecosystemItems = [
  {
    id: 'web-app',
    name: 'Swara Web',
    icon: 'i-lucide-globe',
    desc: 'Platform web modern dengan performa tinggi, SEO-friendly, dan arsitektur yang siap berkembang untuk kebutuhan bisnis maupun komunitas.'
  },
  {
    id: 'mobile-app',
    name: 'Application Scenario',
    icon: 'i-lucide-smartphone',
    desc: 'Ekosistem aplikasi yang fleksibel untuk berbagai skenario penggunaan — mulai dari portal berita, platform sosial, hingga layanan digital terintegrasi.'
  },
  {
    id: 'design-system',
    name: 'Swara UI',
    icon: 'i-lucide-layout-grid',
    desc: 'Sistem desain antarmuka yang konsisten, bersih, dan responsif di berbagai ukuran layar untuk pengalaman pengguna yang optimal.'
  },
  {
    id: 'cloud-infra',
    name: 'Swara Cloud',
    icon: 'i-lucide-cloud',
    desc: 'Infrastruktur server dan deployment yang handal, cepat, dan aman untuk menjaga stabilitas seluruh layanan digital Anda.'
  },
  {
    id: 'data-engine',
    name: 'Swara Data',
    icon: 'i-lucide-database',
    desc: 'Pengelolaan basis data terstruktur dan real-time untuk analitik, manajemen konten, dan sinkronisasi data skala besar.'
  },
  {
    id: 'security',
    name: 'Swara Shield',
    icon: 'i-lucide-shield-check',
    desc: 'Lapisan keamanan modern untuk melindungi privasi pengguna, integritas data, dan keandalan akses sistem.'
  },
  {
    id: 'api-hub',
    name: 'Swara API',
    icon: 'i-lucide-cpu',
    desc: 'Konektivitas layanan terpadu yang memudahkan integrasi antar modul, aplikasi pihak ketiga, dan automasi alur kerja.'
  },
  {
    id: 'ai-lab',
    name: 'Swara AI',
    icon: 'i-lucide-sparkles',
    desc: 'Integrasi kecerdasan buatan untuk otomasi cerdas, pencarian pintar, dan personalisasi pengalaman pengguna.'
  },
  {
    id: 'analytics',
    name: 'Swara Scan',
    icon: 'i-lucide-box',
    desc: 'Pemantauan performa aplikasi, trafik pengunjung, dan metrik pertumbuhan secara real-time dalam satu dasbor.'
  }
]

const activeId = ref('mobile-app')

const activeItem = computed(() =>
  ecosystemItems.find(item => item.id === activeId.value) || ecosystemItems[0]
)

const columns = computed(() => [
  ecosystemItems.slice(0, 3),
  ecosystemItems.slice(3, 6),
  ecosystemItems.slice(6, 9)
])
</script>

<template>
  <section class="relative bg-[#F8F9FB] border-b border-zinc-200 overflow-hidden">
    <UContainer class="relative z-10">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-8 items-stretch">
        <!-- Left Info + Dotted Globe -->
        <div class="lg:col-span-5 relative py-16 lg:py-24 flex flex-col justify-between">
          <div class="relative z-10 space-y-10">
            <h2 class="text-3xl md:text-5xl font-extrabold tracking-tight text-zinc-950">
              Swarasa Ecosystem
            </h2>

            <div class="flex items-start gap-5">
              <div class="w-12 h-12 rounded-xl bg-red-600 text-white flex items-center justify-center shrink-0 shadow-sm">
                <UIcon :name="activeItem?.icon || 'i-lucide-box'" class="w-6 h-6" />
              </div>

              <div class="space-y-2.5 min-w-0">
                <h3 class="text-xl font-bold text-zinc-950">
                  {{ activeItem?.name }}
                </h3>
                <p class="text-sm text-zinc-600 leading-relaxed max-w-md">
                  {{ activeItem?.desc }}
                </p>
              </div>
            </div>
          </div>

          <!-- Decorative Dotted Globe Arc -->
          <div class="pointer-events-none select-none mt-12 lg:mt-16 -mb-16 lg:-mb-24 -ml-6 opacity-80">
            <svg viewBox="0 0 420 180" class="w-full max-w-[420px] h-auto" fill="none">
              <defs>
                <pattern id="globe-dots" x="0" y="0" width="10" height="10" patternUnits="userSpaceOnUse">
                  <circle cx="2" cy="2" r="1.2" fill="#DC2626" opacity="0.45" />
                </pattern>
                <radialGradient id="globe-fade" cx="50%" cy="100%" r="75%">
                  <stop offset="0%" stop-color="white" stop-opacity="1" />
                  <stop offset="70%" stop-color="white" stop-opacity="0.5" />
                  <stop offset="100%" stop-color="white" stop-opacity="0" />
                </radialGradient>
                <mask id="globe-mask">
                  <ellipse cx="210" cy="180" rx="195" ry="155" fill="url(#globe-fade)" />
                </mask>
              </defs>
              <ellipse cx="210" cy="180" rx="195" ry="155" fill="url(#globe-dots)" mask="url(#globe-mask)" />
            </svg>
          </div>
        </div>

        <!-- Right Marquee Columns -->
        <div class="lg:col-span-7 relative h-[460px] lg:h-[540px] overflow-hidden">
          <!-- Top & Bottom Fade -->
          <div class="pointer-events-none absolute inset-x-0 top-0 h-16 bg-gradient-to-b from-[#F8F9FB] to-transparent z-20" />
          <div class="pointer-events-none absolute inset-x-0 bottom-0 h-16 bg-gradient-to-t from-[#F8F9FB] to-transparent z-20" />

          <div class="w-full h-full grid grid-cols-2 sm:grid-cols-3 border-x border-zinc-200/80">
            <div
              v-for="(col, colIdx) in columns"
              :key="colIdx"
              class="relative h-full overflow-hidden border-r last:border-r-0 border-zinc-200/80"
              :class="colIdx === 2 ? 'hidden sm:block' : ''"
            >
              <div
                class="marquee-track flex flex-col divide-y divide-zinc-200/80"
                :class="colIdx === 1 ? 'marquee-down' : 'marquee-up'"
              >
                <button
                  v-for="(item, idx) in [...col, ...col]"
                  :key="`${item.id}-${idx}`"
                  type="button"
                  class="group relative flex flex-col items-center justify-center gap-3.5 px-4 py-12 text-center transition-colors duration-200 cursor-pointer shrink-0"
                  :class="activeId === item.id
                    ? 'bg-white shadow-[0_10px_30px_rgba(0,0,0,0.06)] z-10'
                    : 'bg-[#F8F9FB]/80 hover:bg-white/90'"
                  @click="activeId = item.id"
                  @mouseenter="activeId = item.id"
                >
                  <div
                    class="w-12 h-12 rounded-xl flex items-center justify-center transition-colors duration-200"
                    :class="activeId === item.id
                      ? 'bg-red-600 text-white'
                      : 'bg-red-500/90 text-white/95 group-hover:bg-red-600'"
                  >
                    <UIcon :name="item.icon" class="w-6 h-6" />
                  </div>
                  <span
                    class="text-xs sm:text-sm font-semibold transition-colors"
                    :class="activeId === item.id ? 'text-zinc-950 font-bold' : 'text-zinc-500 group-hover:text-zinc-900'"
                  >
                    {{ item.name }}
                  </span>
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </UContainer>
  </section>
</template>

<style scoped>
@keyframes scrollUp {
  0% {
    transform: translateY(0);
  }
  100% {
    transform: translateY(-50%);
  }
}

@keyframes scrollDown {
  0% {
    transform: translateY(-50%);
  }
  100% {
    transform: translateY(0);
  }
}

.marquee-up {
  animation: scrollUp 16s linear infinite;
}

.marquee-down {
  animation: scrollDown 16s linear infinite;
}

.marquee-track:hover {
  animation-play-state: paused;
}
</style>
