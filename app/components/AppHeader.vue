<script setup lang="ts">
const route = useRoute()
const router = useRouter()

const mobileOpen = ref(false)

const navItems = [
  { label: 'Projects', to: '/#portfolio', hash: '#portfolio' },
  { label: 'Products', to: '/products', match: '/products' },
  { label: 'Team', to: '/team/', match: '/team' },
  { label: 'Blog', to: '/blog/', match: '/blog' },
  { label: 'Pricing', to: '/pricing', match: '/pricing' },
  { label: 'Support', to: '/#support', hash: '#support' }
]

const isActive = (item: { to: string, match?: string }) => {
  if (!item.match) return false
  return route.path.startsWith(item.match)
}

const handleNavClick = async (e: MouseEvent, item: { to: string, hash?: string }) => {
  mobileOpen.value = false
  if (item.hash && route.path === '/') {
    e.preventDefault()
    const target = document.querySelector(item.hash)
    if (target) {
      const top = target.getBoundingClientRect().top + window.scrollY - 72
      window.scrollTo({ top, behavior: 'smooth' })
    }
    return
  }
  if (item.hash) {
    e.preventDefault()
    await router.push(item.to)
  }
}

watch(mobileOpen, (open) => {
  if (import.meta.client) {
    document.body.style.overflow = open ? 'hidden' : ''
  }
})

onUnmounted(() => {
  if (import.meta.client) {
    document.body.style.overflow = ''
  }
})
</script>

<template>
  <header class="sticky top-3 sm:top-4 z-50 w-full px-3 sm:px-5 pt-3 sm:pt-4 pointer-events-none">
    <div class="max-w-7xl mx-auto pointer-events-auto border border-white/[0.12] bg-[#06070B]/95 backdrop-blur-md shadow-2xl shadow-black/60">
      <div class="flex items-center justify-between h-14 sm:h-16 px-5 sm:px-6">
        <NuxtLink to="/" class="shrink-0 flex items-center gap-3">
          <AppLogo class="h-8 w-auto" />
        </NuxtLink>

        <nav aria-label="Primary" class="hidden lg:flex items-center gap-1">
          <NuxtLink
            v-for="item in navItems"
            :key="item.label"
            :to="item.to"
            class="relative text-[13px] font-medium px-4 h-14 sm:h-16 flex items-center transition-colors duration-150"
            :class="isActive(item) ? 'text-white' : 'text-zinc-400 hover:text-white'"
            @click="handleNavClick($event, item)"
          >
            {{ item.label }}
          </NuxtLink>
        </nav>

        <div class="flex items-center gap-2">
          <NuxtLink
            to="/#support"
            class="hidden lg:inline-flex items-center px-3.5 py-1.5 border border-white/15 bg-[#0D111A] text-xs font-medium text-zinc-200 hover:border-blue-500/60 hover:text-white transition-colors"
            @click="handleNavClick($event, { to: '/#support', hash: '#support' })"
          >
            Hubungi Kami
          </NuxtLink>

          <button
            type="button"
            class="lg:hidden p-2 text-zinc-200 hover:bg-white/10 transition-colors cursor-pointer"
            aria-label="Menu"
            :aria-expanded="mobileOpen"
            @click="mobileOpen = true"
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
        class="absolute inset-0 bg-black/75 backdrop-blur-sm"
        @click="mobileOpen = false"
      />
      <div
        class="absolute top-0 right-0 bottom-0 w-[85vw] max-w-[360px] bg-[#0B0D14] border-l border-white/[0.08] shadow-2xl flex flex-col"
      >
        <div class="flex items-center justify-between px-5 h-16 border-b border-white/[0.08]">
          <AppLogo />
          <button
            type="button"
            class="p-2 rounded-lg text-zinc-300 hover:bg-white/10 transition-colors cursor-pointer"
            aria-label="Close"
            @click="mobileOpen = false"
          >
            <UIcon name="i-lucide-x" class="w-5 h-5" />
          </button>
        </div>

        <nav aria-label="Mobile" class="flex-1 overflow-y-auto px-5 py-3">
          <NuxtLink
            v-for="item in navItems"
            :key="item.label"
            :to="item.to"
            class="block py-3.5 text-sm font-medium border-b border-white/[0.08] transition-colors"
            :class="isActive(item) ? 'text-blue-400' : 'text-zinc-200 hover:text-white'"
            @click="handleNavClick($event, item)"
          >
            {{ item.label }}
          </NuxtLink>
        </nav>

        <div class="px-5 py-4 border-t border-white/[0.08] flex items-center justify-between">
          <span class="text-xs text-zinc-500">&copy; Orcanity 2026</span>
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
  background: #3B82F6;
  border-radius: 1px;
  transform: translateX(-50%);
  transition: width 0.2s ease;
}

nav a:hover::after {
  width: 60%;
}
</style>
