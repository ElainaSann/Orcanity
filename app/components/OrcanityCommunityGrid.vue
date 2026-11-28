<script setup lang="ts">
import OrcanityPowderFloor from '@/components/OrcanityPowderFloor.vue'

const pillars = [
  {
    icon: 'i-lucide-network',
    title: 'Arsitektur Web',
    desc: 'Bangun aplikasi web berkinerja tinggi dengan fondasi Nuxt, TypeScript, dan struktur komponen terukur.'
  },
  {
    icon: 'i-lucide-shield-check',
    title: 'Keamanan Sistem',
    desc: 'Lindungi integritas layanan, header keamanan, dan akses sistem untuk menjaga keandalan operasional.'
  },
  {
    icon: 'i-lucide-app-window',
    title: 'Bangun Aplikasi',
    desc: 'Luncurkan company profile, toko online, hingga sistem informasi terpadu sesuai kebutuhan bisnis Anda.'
  },
  {
    icon: 'i-lucide-code-2',
    title: 'Berkontribusi dengan Kode',
    desc: 'Kembangkan modul antarmuka dan komponen terbuka yang siap dipakai ulang di seluruh ekosistem Orcanity.'
  },
  {
    icon: 'i-lucide-layers',
    title: 'Ekosistem Terpadu',
    desc: 'Satukan analitik, manajemen konten, dan layanan digital dalam satu antarmuka yang konsisten.'
  }
]
</script>

<template>
  <section class="relative overflow-hidden bg-[#06070B] border-b border-white/[0.08] py-20 md:py-28">
    <div class="pointer-events-none absolute inset-x-0 bottom-0 h-[420px] md:h-[460px] z-0">
      <ClientOnly>
        <OrcanityPowderFloor />
      </ClientOnly>
      <div class="absolute inset-x-0 top-0 h-32 bg-gradient-to-b from-[#06070B] to-transparent" />
    </div>

    <UContainer class="relative z-10">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 lg:gap-10 items-start mb-12 md:mb-14">
        <div class="lg:col-span-7">
          <h2 class="text-3xl sm:text-4xl md:text-[2.75rem] font-medium tracking-[-0.025em] leading-[1.12] text-white">
            Bangun bersama<br />
            ekosistem digital kami.
          </h2>
        </div>

        <div class="lg:col-span-5 lg:pt-1">
          <p class="border-l border-blue-500/60 pl-5 text-sm sm:text-base text-zinc-300 leading-relaxed max-w-md">
            Baik Anda seorang pengembang, kreator, desainer, maupun pemilik bisnis, ada ruang kolaborasi di Orcanity untuk berkarya.
          </p>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <article
          v-for="item in pillars"
          :key="item.title"
          class="group rounded-xl border border-white/[0.08] bg-[#141722]/70 backdrop-blur-md p-6 md:p-7 min-h-[205px] flex flex-col justify-between transition-colors duration-200 hover:border-blue-500/45 hover:bg-[#171C2B]/80"
        >
          <div class="mb-10">
            <UIcon :name="item.icon" class="w-6 h-6 text-white" />
          </div>

          <div>
            <h3 class="text-base md:text-lg font-semibold text-white mb-2 tracking-tight">
              {{ item.title }}
            </h3>
            <p class="text-xs md:text-sm text-zinc-400 leading-relaxed">
              {{ item.desc }}
            </p>
          </div>
        </article>
      </div>
    </UContainer>
  </section>
</template>
