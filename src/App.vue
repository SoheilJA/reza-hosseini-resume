<script setup>
import { watchEffect } from 'vue'
import { RouterView } from 'vue-router'
import SiteHeader from '@/components/SiteHeader.vue'
import SiteFooter from '@/components/SiteFooter.vue'
import { useI18n } from '@/lib/i18n'

const { lang, dir, tr, content } = useI18n()

// موقت: بعداً با @unhead/vue جایگزین می‌شود تا برای سئو در HTML نهایی هم باشد
watchEffect(() => {
  document.documentElement.lang = lang.value
  document.documentElement.dir = dir.value
  document.title = `${tr(content.site.fullName)} — ${tr(content.site.degreeTitle)}`
})
</script>

<template>
  <SiteHeader />
  <main>
    <RouterView />
  </main>
  <SiteFooter />
</template>
