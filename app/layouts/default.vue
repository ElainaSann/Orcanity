<template>
  <div class="min-h-screen bg-[#06070B] text-zinc-100 selection:bg-blue-500/30 flex flex-col items-center">
    <div class="w-full max-w-7xl mx-auto border-x border-white/[0.08] flex flex-col flex-grow min-h-screen relative bg-[#06070B]">
      <AppHeader />

      <UMain class="flex-grow">
        <slot />
      </UMain>

      <AppFooter class="border-t border-white/[0.08]" />
    </div>
  </div>
</template>

<style scoped>
:deep(body) {
  scroll-behavior: smooth;
}
</style>
