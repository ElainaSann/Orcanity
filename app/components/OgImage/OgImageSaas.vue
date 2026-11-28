<script setup lang="ts">
defineOptions({
  inheritAttrs: false
})

defineProps({
  title: {
    type: String,
    required: true
  },
  description: {
    type: String,
    required: true
  }
})

const logoUrl = 'https://orcanity.vercel.app/logo.png'
</script>

<template>
  <div class="w-full h-full flex flex-col justify-center text-center bg-[#06070B] p-8">
    <div class="relative flex flex-col items-center">
      <img :src="logoUrl" width="128" height="128" style="border-radius:12px;margin-bottom:32px;" alt="Orcanity">
      <h1 class="text-8xl mb-4 text-white">
        {{ title }}
      </h1>
      <p class="text-5xl text-blue-200 leading-tight">
        {{ description }}
      </p>
    </div>
  </div>
</template>
