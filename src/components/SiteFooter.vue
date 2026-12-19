<script setup>
import { useI18n } from '@/lib/i18n'

const { tr, content } = useI18n()
const site = content.site
const year = new Date().getFullYear()
</script>

<template>
  <footer class="border-t border-slate-200 bg-cream py-8 dark:border-slate-700 dark:bg-slate-900">
    <p class="mx-auto max-w-6xl px-4 text-center text-sm text-slate-500 dark:text-slate-400">
      {{ tr(site.footerCopyright) || `© ${year} ${tr(site.fullName)}` }}
    </p>
  </footer>
</template>
