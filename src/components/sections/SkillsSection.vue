<script setup>
import { FlaskConical, Globe } from 'lucide-vue-next'
import SectionHeading from '@/components/SectionHeading.vue'
import { useI18n } from '@/lib/i18n'

const { tr, t, content } = useI18n()
const techniques = content.skills.filter((s) => s.category === 'technique')
const languages = content.skills.filter((s) => s.category === 'language')
</script>

<template>
  <section id="skills" class="bg-white py-20 lg:py-28 dark:bg-slate-800/50">
    <div class="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
      <SectionHeading :eyebrow="t('skills.eyebrow')" :title="t('skills.title')" />

      <div class="reveal-on-scroll space-y-10">
        <div v-if="techniques.length">
          <div class="mb-5 flex items-center gap-3">
            <div
              class="flex h-10 w-10 items-center justify-center rounded-xl border border-lab-200 bg-lab-50 dark:border-lab-800 dark:bg-lab-900/30"
            >
              <FlaskConical class="h-5 w-5 text-lab-600 dark:text-lab-400" />
            </div>
            <h3 class="font-bold text-slate-800 dark:text-slate-100">{{ t('skills.techniques') }}</h3>
          </div>
          <ul class="flex flex-wrap gap-2">
            <li
              v-for="skill in techniques"
              :key="skill.id"
              class="rounded-lg border border-slate-200 bg-slate-100 px-3 py-1.5 text-xs font-medium text-slate-700 dark:border-slate-600 dark:bg-slate-700/50 dark:text-slate-300"
            >
              {{ tr(skill.name) }}<template v-if="tr(skill.level)"> ({{ tr(skill.level) }})</template>
            </li>
          </ul>
        </div>

        <div v-if="languages.length">
          <div class="mb-5 flex items-center gap-3">
            <div
              class="flex h-10 w-10 items-center justify-center rounded-xl border border-lab-200 bg-lab-50 dark:border-lab-800 dark:bg-lab-900/30"
            >
              <Globe class="h-5 w-5 text-lab-600 dark:text-lab-400" />
            </div>
            <h3 class="font-bold text-slate-800 dark:text-slate-100">{{ t('skills.languages') }}</h3>
          </div>
          <ul class="flex flex-wrap gap-3">
            <li
              v-for="skill in languages"
              :key="skill.id"
              class="flex items-center gap-3 rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 dark:border-slate-600 dark:bg-slate-700/30"
            >
              <span class="text-sm font-medium text-slate-700 dark:text-slate-200">{{ tr(skill.name) }}</span>
              <span v-if="tr(skill.level)" class="text-xs font-medium text-lab-700 dark:text-lab-400">{{ tr(skill.level) }}</span>
            </li>
          </ul>
        </div>
      </div>
    </div>
  </section>
</template>