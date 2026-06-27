<script setup lang="ts">
import gsap from 'gsap'

const mobileOpen = ref(false)
const expandedMobile = ref<string | null>(null)

const headerEl = ref<HTMLElement>()
const mobileOverlay = ref<HTMLElement>()
const mobilePanel = ref<HTMLElement>()

let ctx: gsap.Context | null = null

const openMobile = () => {
  mobileOpen.value = true
  document.body.style.overflow = 'hidden'
  nextTick(() => {
    if (mobileOverlay.value) {
      gsap.fromTo(mobileOverlay.value, { opacity: 0 }, { opacity: 1, duration: 0.3 })
    }
    if (mobilePanel.value) {
      gsap.fromTo(mobilePanel.value, { x: '100%' }, { x: '0%', duration: 0.4, ease: 'power3.out' })
      gsap.fromTo(mobilePanel.value.querySelectorAll('.mob-item'),
        { opacity: 0, x: 20 },
        { opacity: 1, x: 0, stagger: 0.04, duration: 0.3, ease: 'power2.out', delay: 0.15 }
      )
    }
  })
}

const closeMobile = () => {
  if (mobilePanel.value) {
    gsap.to(mobilePanel.value, { x: '100%', duration: 0.3, ease: 'power3.in' })
  }
  if (mobileOverlay.value) {
    gsap.to(mobileOverlay.value, {
      opacity: 0, duration: 0.25, delay: 0.05,
      onComplete: () => {
        mobileOpen.value = false
        document.body.style.overflow = ''
      }
    })
  }
}

onMounted(() => {
  ctx = gsap.context(() => {
    gsap.from('.nav-enter', {
      opacity: 0, y: -8, stagger: 0.04, duration: 0.5, ease: 'power2.out', delay: 0.1
    })
  }, headerEl.value!)
})

onUnmounted(() => {
  ctx?.revert()
  document.body.style.overflow = ''
})
</script>

<template>
  <header
    ref="headerEl"
    class="sticky top-0 z-50 w-full border-b border-zinc-200 bg-white/95 backdrop-blur-md"
  >
    <div class="max-w-7xl mx-auto border-x border-zinc-200/80">
      <div class="flex items-center justify-between h-16 px-5 sm:px-6">
        <NuxtLink to="/" class="nav-enter shrink-0 flex items-center gap-3">
          <AppLogo class="h-8 w-auto" />
        </NuxtLink>

        <nav class="hidden lg:flex items-center gap-1">
          <NuxtLink
            to="/"
            class="nav-enter relative text-[13px] font-medium px-4 h-16 flex items-center transition-colors duration-200 text-foreground"
          >
            Portfolio
          </NuxtLink>
          <NuxtLink
            to="/blog"
            class="nav-enter relative text-[13px] font-medium px-4 h-16 flex items-center text-muted-foreground hover:text-foreground transition-colors duration-200"
          >
            Blog
          </NuxtLink>
          <a
            href="https://wa.me/6285187153883"
            target="_blank"
            class="nav-enter ml-4 px-5 py-2 bg-primary-500 text-white text-xs font-bold rounded-xl hover:bg-primary-600 transition-all active:scale-95"
          >
            Hubungi Saya
          </a>
        </nav>

        <div class="flex items-center gap-2 nav-enter">
          <button
            class="lg:hidden p-2 rounded-lg hover:bg-muted/50 transition-colors"
            @click="openMobile"
          >
            <UIcon name="i-lucide-menu" class="w-5 h-5" />
          </button>
        </div>
      </div>
    </div>
  </header>

  <Teleport to="body">
    <div v-if="mobileOpen" class="fixed inset-0 z-[100] lg:hidden">
      <div
        ref="mobileOverlay"
        class="absolute inset-0 bg-black/50 backdrop-blur-sm"
        @click="closeMobile"
      />
      <div
        ref="mobilePanel"
        class="absolute top-0 right-0 bottom-0 w-[85vw] max-w-[380px] bg-white shadow-2xl flex flex-col"
      >
        <div class="mob-item flex items-center justify-between px-5 h-14 border-b border-border/40">
          <span class="text-sm font-bold text-foreground">Menu</span>
          <button class="p-2 rounded-lg hover:bg-muted/50 transition-colors" @click="closeMobile">
            <UIcon name="i-lucide-x" class="w-5 h-5" />
          </button>
        </div>

        <div class="flex-1 overflow-y-auto px-5 py-3">
          <NuxtLink to="/" class="mob-item block py-3.5 text-sm font-semibold text-foreground border-b border-border/30" @click="closeMobile">
            Portfolio
          </NuxtLink>
          <NuxtLink to="/blog" class="mob-item block py-3.5 text-sm font-semibold text-foreground border-b border-border/30" @click="closeMobile">
            Blog
          </NuxtLink>
          <a href="https://wa.me/6285187153883" target="_blank" class="mob-item block py-3.5 text-sm font-semibold text-primary border-b border-border/30" @click="closeMobile">
            Hubungi Saya →
          </a>
        </div>

        <div class="mob-item px-5 py-4 border-t border-border/40 flex items-center justify-between">
          <span class="text-xs text-muted-foreground">&copy; KaryaSilo 2026</span>
        </div>
      </div>
    </div>
  </Teleport>
</template>

<style scoped>
nav a::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 50%;
  width: 0;
  height: 2px;
  background: var(--ui-color-primary);
  border-radius: 1px;
  transform: translateX(-50%);
  transition: width 0.25s ease;
}

nav a:hover::after {
  width: 60%;
}
</style>
