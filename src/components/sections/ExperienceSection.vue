<script setup>
import { Briefcase, Calendar } from 'lucide-vue-next'
import SectionHeading from '@/components/SectionHeading.vue'
import { useI18n } from '@/lib/i18n'

const { tr, t, content } = useI18n()
const items = content.experience
</script>

<template>
  <section id="experience" class="py-20 lg:py-28">
    <div class="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
      <SectionHeading :eyebrow="t('experience.eyebrow')" :title="t('experience.title')" />

      <ul v-if="items.length" class="space-y-6">
        <li
          v-for="exp in items"
          :key="exp.id"
          class="group reveal-on-scroll rounded-2xl border border-slate-200 bg-white p-6 transition-all duration-300 hover:shadow-lg sm:p-8 dark:border-slate-700 dark:bg-slate-800"
        >
          <div class="flex items-start gap-4">
            <div
              class="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl border border-lab-200 bg-lab-50 transition-colors group-hover:border-lab-600 group-hover:bg-lab-600 dark:border-lab-800 dark:bg-lab-900/30 dark:group-hover:border-lab-400 dark:group-hover:bg-lab-400"
            >
              <Briefcase
                class="h-5 w-5 text-lab-600 transition-colors group-hover:text-white dark:text-lab-400 dark:group-hover:text-slate-900"
              />
            </div>

            <div class="min-w-0 flex-1">
              <div class="mb-2 flex flex-wrap items-start justify-between gap-2">
                <h3 class="text-lg font-bold text-slate-800 dark:text-slate-100">{{ tr(exp.title) }}</h3>
                <span
                  v-if="tr(exp.periodText)"
                  class="font-inter inline-flex items-center gap-1 rounded-full bg-lab-50 px-3 py-1 text-xs font-medium text-lab-700 dark:bg-lab-900/30 dark:text-lab-300"
                >
                  <Calendar class="h-3 w-3" />
                  {{ tr(exp.periodText) }}
                </span>
              </div>
              <p class="mb-3 text-sm font-medium text-lab-600 dark:text-lab-400">{{ tr(exp.organization) }}</p>
              <p v-if="tr(exp.description)" class="text-sm leading-relaxed text-slate-600 dark:text-slate-300">
                {{ tr(exp.description) }}
              </p>
            </div>
          </div>
        </li>
      </ul>
    </div>
  </section>
</template>