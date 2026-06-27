<script setup lang="ts">
import gsap from 'gsap'

const columns = [
  {
    label: 'Portofolio',
    children: [
      { label: 'Semua Proyek' },
      { label: 'Website Company' },
      { label: 'Toko Online' },
      { label: 'Aplikasi Web' }
    ]
  },
  {
    label: 'Layanan',
    children: [
      { label: 'Pembuatan Website' },
      { label: 'Desain UI/UX' },
      { label: 'SEO & Optimasi' },
      { label: 'Maintenance' }
    ]
  },
  {
    label: 'Perusahaan',
    children: [
      { label: 'Tentang Saya' },
      { label: 'Portfolio' },
      { label: 'Blog' },
      { label: 'Kontak' }
    ]
  },
  {
    label: 'Info',
    children: [
      { label: 'Kebijakan Privasi' },
      { label: 'Syarat & Ketentuan' },
      { label: 'FAQ' },
      { label: 'Dukungan' }
    ]
  }
]

const socialLinks = [
  { icon: 'i-simple-icons-github', to: 'https://github.com/SiloKusuma', label: 'GitHub' },
  { icon: 'i-simple-icons-instagram', to: 'https://www.instagram.com/silokusuma', label: 'Instagram' },
  { icon: 'i-simple-icons-whatsapp', to: 'https://wa.me/6285187153883', label: 'WhatsApp' },
]

const onLinkEnter = (e: MouseEvent) => {
  const el = e.currentTarget as HTMLElement
  const underline = el.querySelector(".link-line")
  const aura = el.querySelector(".link-aura")

  gsap.to(el, {
    x: 8,
    scale: 1.05,
    color: '#3B82F6',
    duration: 0.5,
    ease: "elastic.out(1, 0.5)"
  })

  if (underline) {
    gsap.to(underline, {
      scaleX: 1,
      opacity: 1,
      duration: 0.6,
      ease: "power4.out"
    })
  }

  if (aura) {
    gsap.to(aura, {
      opacity: 0.1,
      scale: 1,
      duration: 0.4
    })
  }
}

const onLinkLeave = (e: MouseEvent) => {
  const el = e.currentTarget as HTMLElement
  const underline = el.querySelector(".link-line")
  const aura = el.querySelector(".link-aura")

  gsap.to(el, {
    x: 0,
    scale: 1,
    color: '#6B7280',
    duration: 0.8,
    ease: "elastic.out(1, 0.3)"
  })

  if (underline) {
    gsap.to(underline, {
      scaleX: 0,
      opacity: 0,
      duration: 0.4
    })
  }

  if (aura) {
    gsap.to(aura, {
      opacity: 0,
      scale: 0.5,
      duration: 0.4
    })
  }
}

const onSocialMove = (e: MouseEvent) => {
  const el = e.currentTarget as HTMLElement
  const rect = el.getBoundingClientRect()
  const mouseX = e.clientX - rect.left - rect.width / 2
  const mouseY = e.clientY - rect.top - rect.height / 2

  gsap.to(el, {
    x: mouseX * 0.4,
    y: mouseY * 0.4,
    scale: 1.2,
    color: '#3B82F6',
    duration: 0.3,
    ease: "power2.out"
  })
}

const onSocialLeave = (e: MouseEvent) => {
  gsap.to(e.currentTarget, {
    x: 0,
    y: 0,
    scale: 1,
    color: '#9CA3AF',
    duration: 0.6,
    ease: "elastic.out(1, 0.3)"
  })
}

const onGiantMove = (e: MouseEvent) => {
  const el = document.querySelector(".giant-branding")
  if (!el) return
  const xPercent = (e.clientX / window.innerWidth - 0.5) * 10
  const yPercent = (e.clientY / window.innerHeight - 0.5) * 5
  gsap.to(el, {
    xPercent,
    yPercent,
    duration: 1,
    ease: "power2.out"
  })
}
</script>

<template>
    <footer
    class="bg-white pt-24 pb-12 overflow-hidden border-t border-zinc-200/80"
    @mousemove="onGiantMove"
  >
    <UContainer>
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-16 mb-24 relative z-20">

        <div class="lg:col-span-4 space-y-8">
          <div class="flex items-center gap-2">
            <span class="text-2xl font-black tracking-tight text-gray-900">Karya<span class="text-primary-500">Silo</span></span>
          </div>

          <p class="text-[10px] md:text-[11px] font-black uppercase tracking-[0.3em] text-primary-500 leading-loose max-w-[280px] opacity-70">
            Portfolio showcase website &mdash; menampilkan karya-karya website profesional yang telah saya buat.
          </p>

          <div class="flex items-center gap-8">
            <NuxtLink
              v-for="social in socialLinks"
              :key="social.label"
              :to="social.to"
              target="_blank"
              class="text-gray-400 transition-colors relative p-2"
              @mousemove="onSocialMove"
              @mouseleave="onSocialLeave"
            >
              <UIcon :name="social.icon" class="w-6 h-6 shrink-0 z-10 relative" />
              <div class="absolute inset-0 bg-primary-500/10 rounded-full scale-0 group-hover:scale-100 transition-transform duration-300" />
            </NuxtLink>
          </div>

          <div class="flex items-center gap-8 text-[9px] font-black uppercase tracking-[0.4em] text-gray-400">
            <span>&copy; {{ new Date().getFullYear() }}</span>
            <NuxtLink to="#" class="hover:text-primary-500 transition-colors">Legal</NuxtLink>
            <NuxtLink to="#" class="hover:text-primary-500 transition-colors">Status</NuxtLink>
          </div>
        </div>

        <div class="lg:col-span-8 grid grid-cols-2 md:grid-cols-4 gap-12">
          <div v-for="col in columns" :key="col.label" class="space-y-6">
            <h3 class="text-[10px] font-black uppercase tracking-[0.4em] text-gray-900 opacity-20">{{ col.label }}</h3>
            <ul class="space-y-4">
              <li v-for="link in col.children" :key="link.label">
                <NuxtLink
                  to="#"
                  class="relative inline-flex flex-col items-start text-[13px] font-bold text-gray-500 cursor-pointer group"
                  @mouseenter="onLinkEnter"
                  @mouseleave="onLinkLeave"
                >
                  <div class="link-aura absolute inset-x-[-12px] inset-y-[-4px] bg-primary-500/20 rounded-lg blur-md opacity-0 scale-50 pointer-events-none" />
                  <span class="relative z-10">{{ link.label }}</span>
                  <div class="link-line w-full h-[1.5px] bg-primary-500 mt-1 opacity-0 scale-x-0 origin-center" />
                </NuxtLink>
              </li>
            </ul>
          </div>
        </div>

      </div>

      <div class="giant-branding relative mt-24 select-none pointer-events-none">
        <h1 class="text-[clamp(80px,25vw,400px)] font-[1000] leading-none tracking-[-0.08em] uppercase whitespace-nowrap -mb-[0.2em] transform-gpu">
          <span class="text-gray-900">Karya</span><span class="text-primary-500">Silo</span>
        </h1>
      </div>
    </UContainer>
  </footer>
</template>

<style scoped>
footer {
  font-feature-settings: "cv11", "ss01", "cv01";
}
</style>
