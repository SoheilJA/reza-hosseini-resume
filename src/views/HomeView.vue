<script setup>
import HeroSection from '@/components/sections/HeroSection.vue'
import AboutSection from '@/components/sections/AboutSection.vue'
import { useI18n } from '@/lib/i18n'

const { t } = useI18n()
// موقت: تا وقتی بخش‌ها ساخته نشده‌اند
const pending = ['education', 'courses', 'experience', 'publications', 'projects', 'skills', 'certificates', 'contact']
</script>

<template>
  <HeroSection />
  <AboutSection />

  <section v-for="id in pending" :id="id" :key="id" class="mx-auto min-h-[40vh] max-w-6xl px-4 py-20">
    <h2 class="text-3xl font-bold">{{ t('nav.' + id) }}</h2>
  </section>
</template>