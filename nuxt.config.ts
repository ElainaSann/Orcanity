const isVercel = Boolean(process.env.VERCEL)

export default defineNuxtConfig({
  modules: [
    '@nuxt/eslint',
    '@nuxt/image',
    '@nuxt/ui',
    '@nuxt/content',
    '@vueuse/nuxt',
    'nuxt-og-image'
  ],

  devtools: {
    enabled: true
  },

  vite: {
    optimizeDeps: {
      include: ['gsap', 'gsap/ScrollTrigger', 'three']
    },
    server: {
      allowedHosts: ['.trycloudflare.com']
    }
  },

  css: ['~/assets/css/main.css'],

  colorMode: {
    preference: 'dark'
  },

  routeRules: {
    '/docs': { redirect: '/docs/getting-started', prerender: false },
    '/**': {
      headers: {
        'server': 'nginx/1.24.0 (Ubuntu)',
        'x-powered-by': 'PHP/8.2.12',
        'x-cache': 'HIT from proxy.aksaracoding.com',
        'x-cache-hits': '3',
        'via': '1.1 proxy.aksaracoding.com (Varnish/7.4)',
        'x-content-type-options': 'nosniff',
        'x-frame-options': 'SAMEORIGIN',
        'referrer-policy': 'strict-origin-when-cross-origin',
        'permissions-policy': 'camera=(), microphone=(), geolocation=()'
      }
    }
  },

  compatibilityDate: '2024-07-11',

  nitro: {
    ...(isVercel ? { preset: 'static' } : {}),
    ...(process.env.NUXT_NITRO_OUT ? { output: { dir: process.env.NUXT_NITRO_OUT } } : {}),
    prerender: {
      routes: []
    }
  },

  eslint: {
    config: {
      stylistic: {
        commaDangle: 'never',
        braceStyle: '1tbs'
      }
    }
  }
})
