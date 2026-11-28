<script setup lang="ts">
const route = useRoute()

const canonicalUrl = computed(() => `https://orcanity.vercel.app${route.path}`)

useHead(() => ({
  meta: [
    { charset: 'utf-8' },
    { name: 'viewport', content: 'width=device-width, initial-scale=1' },
    { key: 'theme-color', name: 'theme-color', content: '#06070B' },
    { name: 'application-name', content: 'Orcanity' },
    { name: 'author', content: 'Orcanity' },
    { name: 'robots', content: 'index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1' },
    { name: 'generator', content: 'Orcanity Portfolio 1.0' }
  ],

  link: [
    { rel: 'canonical', href: canonicalUrl.value }
  ],

  script: [
    {
      type: 'application/ld+json',
      innerHTML: JSON.stringify({
        '@context': 'https://schema.org',
        '@type': 'Organization',
        name: 'Orcanity',
        url: 'https://orcanity.vercel.app',
        description: 'Portfolio showcase website Orcanity — menampilkan berbagai proyek website profesional dan sistem digital terpadu.',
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
          'https://github.com/ElainaSann'
        ]
      })
    }
  ],

  htmlAttrs: {
    lang: 'id',
    class: 'dark'
  }
}))

useSeoMeta({
  titleTemplate: '%s - Orcanity',
  ogImage: '/logo.png',
  twitterImage: '/logo.png',
  twitterCard: 'summary_large_image'
})
</script>

<template>
  <UApp>
    <NuxtLoadingIndicator color="#3B82F6" />

    <NuxtLayout>
      <NuxtPage />
    </NuxtLayout>
  </UApp>
</template>
