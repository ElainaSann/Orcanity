<script setup lang="ts">
const route = useRoute()

const canonicalUrl = computed(() => `https://karyasilo.vercel.app${route.path}`)

useHead(() => ({
  meta: [
    { charset: 'utf-8' },
    { name: 'viewport', content: 'width=device-width, initial-scale=1' },
    { key: 'theme-color', name: 'theme-color', content: 'white' },
    { name: 'application-name', content: 'KaryaSilo' },
    { name: 'author', content: 'KaryaSilo' },
    { name: 'robots', content: 'index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1' },
    { name: 'generator', content: 'KaryaSilo Portfolio 1.0' },
  ],

  link: [
    { rel: 'canonical', href: canonicalUrl.value },
  ],

  script: [
    {
      type: 'application/ld+json',
      innerHTML: JSON.stringify({
        '@context': 'https://schema.org',
        '@type': 'Organization',
        name: 'KaryaSilo',
        url: 'https://karyasilo.vercel.app',
        description: 'Portfolio showcase website karya Silo Kusuma — menampilkan berbagai proyek website profesional.',
        address: {
          '@type': 'PostalAddress',
          addressLocality: 'Semarang',
          addressRegion: 'Jawa Tengah',
          addressCountry: 'ID'
        },
        contactPoint: {
          '@type': 'ContactPoint',
          telephone: '+62-851-8715-3883',
          contactType: 'customer service',
          availableLanguage: 'Indonesian'
        },
        sameAs: [
          'https://github.com/SiloKusuma'
        ]
      })
    },
  ],

  htmlAttrs: {
    lang: 'id',
  }
}))

useSeoMeta({
  titleTemplate: '%s - KaryaSilo',
  ogImage: '/logo.png',
  twitterImage: '/logo.png',
  twitterCard: 'summary_large_image'
})

const links = [{
  label: 'Portofolio',
  icon: 'i-lucide-folder',
  to: '/'
}, {
  label: 'Blog',
  icon: 'i-lucide-pencil',
  to: '/blog'
}]
</script>

<template>
  <UApp>
    <NuxtLoadingIndicator />

    <NuxtLayout>
      <NuxtPage />
    </NuxtLayout>

  </UApp>
</template>
