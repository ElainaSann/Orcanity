<script setup lang="ts">
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'

if (import.meta.client) {
  gsap.registerPlugin(ScrollTrigger)
}

const sectionRef = ref<HTMLElement | null>(null)

const testimonials = [
  {
    name: 'Ihsan, Owner Ruang Berita',
    role: '',
    content: 'Orcanity mengerjakan website portal berita kami dengan sangat profesional. Hasilnya mantap, loading cepat dan tampilan rapi.',
    avatar: 'https://api.dicebear.com/7.x/avataaars/svg?seed=Ihsan',
    isDark: true,
    logo: 'i-lucide-globe'
  },
  {
    name: 'Rina Wulandari',
    role: 'Pemilik UMKM Fashion, Semarang',
    content: 'Saya order toko online dari Orcanity, hasilnya memuaskan! Sekarang omzet naik karena pelanggan bisa order online 24 jam. Terima kasih Orcanity!',
    avatar: 'https://api.dicebear.com/7.x/avataaars/svg?seed=Rina',
    isDark: false
  },
  {
    name: 'Dewi Rahayu',
    role: 'Manajer PT Maju Bersama',
    content: 'Company profile kami dikerjakan profesional dan sesuai brief. Website jadi lebih elegan dan mewakili brand perusahaan kami. Highly recommended!',
    avatar: 'https://api.dicebear.com/7.x/avataaars/svg?seed=Dewi',
    isDark: false
  },
  {
    name: 'Sari Indah',
    role: 'Pemilik Klinik Kecantikan',
    content: 'Landing page klinik saya dibuat menarik dan konversinya tinggi. Banyak pelanggan baru yang datang dari website. Thank you Orcanity!',
    avatar: 'https://api.dicebear.com/7.x/avataaars/svg?seed=Sari',
    isDark: false
  },
  {
    name: 'Hendra Kurniawan',
    role: 'Developer Semarang',
    content: 'Saya minta bantuan buatin dashboard analytics untuk bisnis saya. Dikerjakan cepat, fiturnya lengkap, dan UI/UX-nya keren banget!',
    avatar: 'https://api.dicebear.com/7.x/avataaars/svg?seed=Hendra',
    isDark: false
  },
  {
    name: 'Agus Prasetyo',
    role: 'Kepala Sekolah SMK',
    content: 'Website sekolah kami dikerjakan dengan sangat baik. Sistem PPDB online-nya sangat membantu. Orang tua siswa jadi mudah mendaftarkan anaknya.',
    avatar: 'https://api.dicebear.com/7.x/avataaars/svg?seed=Agus',
    isDark: true,
    logo: 'i-lucide-school'
  }
]

const onMouseMove = (e: MouseEvent, el: HTMLElement) => {
  const rect = el.getBoundingClientRect()
  const mouseX = e.clientX - rect.left
  const mouseY = e.clientY - rect.top
  const centerX = rect.width / 2
  const centerY = rect.height / 2

  const rotateX = ((mouseY - centerY) / centerY) * -6
  const rotateY = ((mouseX - centerX) / centerX) * 6

  const inner = el.querySelector('.testi-inner')
  const glow = el.querySelector('.testi-glow') as HTMLElement | null
  const borderSpotlight = el.querySelector('.testi-border-spotlight') as HTMLElement | null

  gsap.to(el, {
    rotateX,
    rotateY,
    transformPerspective: 1200,
    duration: 0.5,
    ease: 'power2.out'
  })

  gsap.to(inner, {
    x: rotateY * 1.2,
    y: rotateX * -1.2,
    duration: 0.5,
    ease: 'power2.out'
  })

  if (glow) {
    gsap.to(glow, {
      opacity: 1,
      x: mouseX - glow.offsetWidth / 2,
      y: mouseY - glow.offsetHeight / 2,
      duration: 0.3,
      ease: 'power2.out'
    })
  }

  if (borderSpotlight) {
    gsap.to(borderSpotlight, {
      opacity: 1,
      x: mouseX - borderSpotlight.offsetWidth / 2,
      y: mouseY - borderSpotlight.offsetHeight / 2,
      duration: 0.3,
      ease: 'power2.out'
    })
  }
}

const onMouseLeave = (el: HTMLElement) => {
  const inner = el.querySelector('.testi-inner')
  const glow = el.querySelector('.testi-glow') as HTMLElement | null
  const borderSpotlight = el.querySelector('.testi-border-spotlight') as HTMLElement | null

  gsap.to([el, inner], {
    rotateX: 0,
    rotateY: 0,
    x: 0,
    y: 0,
    duration: 1,
    ease: 'elastic.out(1, 0.4)'
  })

  if (glow) gsap.to(glow, { opacity: 0, duration: 0.6 })
  if (borderSpotlight) gsap.to(borderSpotlight, { opacity: 0, duration: 0.6 })
}

onMounted(async () => {
  await nextTick()
  if (!sectionRef.value) return

  const ctx = gsap.context(() => {
    const columns = gsap.utils.toArray('.testi-col')
    columns.forEach((col: any, i) => {
      gsap.from(col, {
        scrollTrigger: {
          trigger: col,
          start: 'top 85%'
        },
        y: 40,
        opacity: 0,
        delay: i * 0.15,
        duration: 1.2,
        ease: 'power2.out'
      })
    })
  }, sectionRef.value)

  onUnmounted(() => ctx.revert())
})
</script>

<template>
  <section
    ref="sectionRef"
    class="relative py-24 md:py-32 bg-[#06070B] border-b border-white/[0.08] overflow-hidden"
  >
    <UContainer class="relative z-10">
      <div class="flex flex-col items-center text-center mb-16">
        <span class="text-[10px] font-bold uppercase tracking-[0.3em] text-blue-400 mb-4">Testimonial</span>
        <h2 class="text-3xl md:text-5xl font-extrabold tracking-tight text-white leading-tight">
          Apa Kata <span class="text-blue-400">Klien?</span>
        </h2>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 lg:gap-8 items-start perspective-2000">
        <div class="testi-col flex flex-col gap-6 lg:gap-8">
          <div
            class="testi-card group p-[1.5px] bg-white/10 rounded-[25px] relative overflow-hidden preserve-3d transition-shadow duration-500 hover:shadow-[0_40px_80px_-20px_rgba(37,99,235,0.35)] shadow-2xl"
            @mousemove="onMouseMove($event, $el)"
            @mouseleave="onMouseLeave($el)"
          >
            <div class="testi-border-spotlight absolute inset-0 w-80 h-80 bg-blue-400 blur-[40px] opacity-0 pointer-events-none rounded-full" />

            <div class="relative w-full h-full bg-[#0C0F18] rounded-[24px] p-10 md:p-12 text-white flex flex-col justify-between min-h-[400px] overflow-hidden preserve-3d">
              <div class="testi-glow absolute inset-0 w-[400px] h-[400px] bg-blue-500/25 blur-[120px] pointer-events-none opacity-0" />
              <div class="testi-inner space-y-8 flex-1 flex flex-col justify-between preserve-3d">
                <div class="space-y-8">
                  <div class="flex items-center gap-3 opacity-80">
                    <UIcon :name="testimonials[0]?.logo || ''" class="w-6 h-6 text-blue-400" />
                    <span class="text-sm font-bold uppercase tracking-widest">Partner</span>
                  </div>
                  <p class="text-xl md:text-2xl font-medium leading-[1.3] tracking-tight">
                    "{{ testimonials[0]?.content }}"
                  </p>
                </div>
                <div class="flex items-center justify-between mt-12">
                  <div class="space-y-1">
                    <div class="text-sm font-black uppercase tracking-wider">{{ testimonials[0]?.name }}</div>
                    <div class="text-[10px] uppercase font-bold text-zinc-500">{{ testimonials[0]?.role }}</div>
                  </div>
                  <img :src="testimonials[0]?.avatar" class="w-10 h-10 rounded-lg object-cover bg-white/10 p-0.5 border border-white/20" />
                </div>
              </div>
            </div>
          </div>

          <div
            class="testi-card group p-[1.5px] bg-white/10 rounded-[25px] relative overflow-hidden preserve-3d transition-shadow duration-500"
            @mousemove="onMouseMove($event, $el)"
            @mouseleave="onMouseLeave($el)"
          >
            <div class="testi-border-spotlight absolute inset-0 w-64 h-64 bg-blue-400 blur-[30px] opacity-0 pointer-events-none rounded-full" />

            <div class="relative w-full h-full bg-[#111521] rounded-[24px] p-8 md:p-10 flex flex-col justify-between overflow-hidden preserve-3d">
              <div class="testi-glow absolute inset-0 w-80 h-80 bg-blue-500/15 blur-[80px] pointer-events-none opacity-0" />
              <div class="testi-inner preserve-3d">
                <p class="text-lg text-zinc-200 leading-[1.5] mb-10">
                  "{{ testimonials[4]?.content }}"
                </p>
                <div class="flex items-center justify-between">
                  <div class="space-y-0.5">
                    <div class="text-xs font-black uppercase text-white">{{ testimonials[4]?.name }}</div>
                    <div class="text-[9px] uppercase font-bold text-zinc-400">{{ testimonials[4]?.role }}</div>
                  </div>
                  <img :src="testimonials[4]?.avatar" class="w-8 h-8 rounded-lg border border-white/15" />
                </div>
              </div>
            </div>
          </div>
        </div>

        <div class="testi-col flex flex-col gap-6 lg:gap-8">
          <div
            v-for="idx in [1, 3, 5]"
            :key="idx"
            class="testi-card group p-[1.5px] bg-white/10 rounded-[25px] relative overflow-hidden preserve-3d transition-shadow duration-500"
            @mousemove="onMouseMove($event, $el)"
            @mouseleave="onMouseLeave($el)"
          >
            <div class="testi-border-spotlight absolute inset-0 w-64 h-64 bg-blue-400 blur-[30px] opacity-0 pointer-events-none rounded-full" />
            <div class="relative w-full h-full bg-[#111521] rounded-[24px] p-8 md:p-10 flex flex-col justify-between overflow-hidden preserve-3d">
              <div class="testi-glow absolute inset-0 w-80 h-80 bg-blue-500/15 blur-[80px] pointer-events-none opacity-0" />
              <div class="testi-inner preserve-3d">
                <p class="text-lg text-zinc-200 leading-[1.5] mb-12">
                  "{{ testimonials[idx - 1]?.content }}"
                </p>
                <div class="flex items-center justify-between">
                  <div class="space-y-0.5">
                    <div class="text-xs font-black uppercase text-white">{{ testimonials[idx - 1]?.name }}</div>
                    <div class="text-[9px] uppercase font-bold text-zinc-400">{{ testimonials[idx - 1]?.role }}</div>
                  </div>
                  <img :src="testimonials[idx - 1]?.avatar" class="w-8 h-8 rounded-lg border border-white/15" />
                </div>
              </div>
            </div>
          </div>
        </div>

        <div class="testi-col flex flex-col gap-6 lg:gap-8">
          <div
            class="testi-card group p-[1.5px] bg-white/10 rounded-[25px] relative overflow-hidden preserve-3d transition-shadow duration-500"
            @mousemove="onMouseMove($event, $el)"
            @mouseleave="onMouseLeave($el)"
          >
            <div class="testi-border-spotlight absolute inset-0 w-64 h-64 bg-blue-400 blur-[30px] opacity-0 pointer-events-none rounded-full" />
            <div class="relative w-full h-full bg-[#111521] rounded-[24px] p-8 md:p-10 flex flex-col justify-between overflow-hidden preserve-3d">
              <div class="testi-glow absolute inset-0 w-80 h-80 bg-blue-500/15 blur-[80px] pointer-events-none opacity-0" />
              <div class="testi-inner preserve-3d">
                <p class="text-lg text-zinc-200 leading-[1.5] mb-10">
                  "{{ testimonials[2]?.content }}"
                </p>
                <div class="flex items-center justify-between">
                  <div class="space-y-0.5">
                    <div class="text-xs font-black uppercase text-white">{{ testimonials[2]?.name }}</div>
                    <div class="text-[9px] uppercase font-bold text-zinc-400">{{ testimonials[2]?.role }}</div>
                  </div>
                  <img :src="testimonials[2]?.avatar" class="w-8 h-8 rounded-lg border border-white/15" />
                </div>
              </div>
            </div>
          </div>

          <div
            class="testi-card group p-[1.5px] bg-white/10 rounded-[25px] relative overflow-hidden preserve-3d transition-shadow duration-500 hover:shadow-[0_40px_80px_-20px_rgba(37,99,235,0.35)] shadow-2xl"
            @mousemove="onMouseMove($event, $el)"
            @mouseleave="onMouseLeave($el)"
          >
            <div class="testi-border-spotlight absolute inset-0 w-80 h-80 bg-blue-400 blur-[40px] opacity-0 pointer-events-none rounded-full" />
            <div class="relative w-full h-full bg-[#0C0F18] rounded-[24px] p-10 md:p-12 text-white flex flex-col justify-between min-h-[420px] overflow-hidden preserve-3d">
              <div class="testi-glow absolute inset-0 w-[400px] h-[400px] bg-blue-500/25 blur-[120px] pointer-events-none opacity-0" />
              <div class="testi-inner flex-1 flex flex-col justify-between preserve-3d">
                <div class="space-y-8">
                  <div class="flex items-center gap-3 opacity-80">
                    <UIcon :name="testimonials[5]?.logo || ''" class="w-6 h-6 text-blue-400" />
                    <span class="text-sm font-bold uppercase tracking-widest">Education</span>
                  </div>
                  <p class="text-xl md:text-2xl font-medium leading-[1.3] tracking-tight">
                    "{{ testimonials[5]?.content }}"
                  </p>
                </div>
                <div class="flex items-center justify-between mt-12">
                  <div class="space-y-1">
                    <div class="text-sm font-black uppercase tracking-wider">{{ testimonials[5]?.name }}</div>
                    <div class="text-[10px] uppercase font-bold text-zinc-500">{{ testimonials[5]?.role }}</div>
                  </div>
                  <img :src="testimonials[5]?.avatar" class="w-10 h-10 rounded-lg object-cover bg-white/10 p-0.5 border border-white/20" />
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </UContainer>
  </section>
</template>

<style scoped>
section {
  font-feature-settings: "cv11", "ss01", "cv01";
}

.perspective-2000 {
  perspective: 2000px;
}

.preserve-3d {
  transform-style: preserve-3d;
}

.testi-card {
  will-change: transform;
}

.testi-inner {
  will-change: transform;
}
</style>
