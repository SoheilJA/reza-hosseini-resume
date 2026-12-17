<script setup>
import { useI18n } from '@/lib/i18n'

defineProps({ eyebrow: String, title: String, center: Boolean })
const { lang } = useI18n()
</script>

<template>
  <div class="reveal-on-scroll mb-14" :class="center && 'text-center'">
    <!-- فاصله‌ی بین حروف فقط برای انگلیسی؛ در فارسی حروف را از هم جدا می‌کند -->
    <span
      v-if="eyebrow"
      class="font-inter mb-2 inline-block text-xs font-semibold text-lab-600 dark:text-lab-400"
      :class="lang === 'en' && 'tracking-widest uppercase'"
    >{{ eyebrow }}</span>
    <h2 class="text-3xl font-bold sm:text-4xl">{{ title }}</h2>
  </div>
</template>