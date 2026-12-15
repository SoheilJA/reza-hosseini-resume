<script setup>
import { useI18n } from '@/lib/i18n'

const { tr, t, content } = useI18n()
const ids = ['about', 'education', 'courses', 'experience', 'publications', 'projects', 'skills', 'certificates', 'contact']
</script>

<template>
  <section id="hero" class="hex-pattern grid min-h-screen place-items-center px-4 pt-16">
    <div class="text-center">
      <h1 class="text-4xl font-extrabold sm:text-6xl">{{ tr(content.site.fullName) }}</h1>
      <p class="font-lora mt-4 text-xl italic text-slate-600 dark:text-slate-300">{{ tr(content.site.degreeTitle) }}</p>
    </div>
  </section>

  <section v-for="id in ids" :id="id" :key="id" class="mx-auto min-h-[60vh] max-w-6xl px-4 py-20">
    <h2 class="text-3xl font-bold">{{ t('nav.' + id) }}</h2>
  </section>
</template>