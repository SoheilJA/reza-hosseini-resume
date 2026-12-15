<script setup>
import { Microscope } from 'lucide-vue-next'
import SectionHeading from '@/components/sections/SectionHeading.vue'
import { useI18n } from '@/lib/i18n'

const { tr, t, content } = useI18n()
const site = content.site
const interests = content.researchInterests
</script>

<template>
  <section id="about" class="py-20 lg:py-28">
    <div class="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
      <SectionHeading center :eyebrow="t('about.eyebrow')" :title="t('about.title')" />

      <div class="grid items-start gap-10 lg:grid-cols-3">
        <div class="reveal-on-scroll lg:col-span-2">
          <p class="leading-loose whitespace-pre-line text-slate-600 dark:text-slate-400">{{ tr(site.bio) }}</p>
        </div>

        <div
          v-if="interests.length"
          class="reveal-on-scroll rounded-2xl border border-lab-200/60 bg-lab-50 p-6 dark:border-lab-800/40 dark:bg-lab-900/20"
        >
          <h3 class="mb-4 flex items-center gap-2 font-bold text-lab-700 dark:text-lab-400">
            <Microscope class="h-5 w-5" />
            {{ t('about.interests') }}
          </h3>
          <ul class="space-y-3">
            <li
              v-for="item in interests"
              :key="item.id"
              class="flex items-start gap-2 text-sm text-slate-700 dark:text-slate-300"
            >
              <span class="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-lab-500 dark:bg-lab-400"></span>
              {{ tr(item.title) }}
            </li>
          </ul>
        </div>
      </div>
    </div>
  </section>
</template>