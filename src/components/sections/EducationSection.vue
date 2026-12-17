<script setup>
import { GraduationCap } from 'lucide-vue-next'
import SectionHeading from '@/components/SectionHeading.vue'
import { useI18n } from '@/lib/i18n'

const { tr, t, content } = useI18n()
const items = content.courses

// مهارت‌ها با کاما (انگلیسی , یا فارسی ،) جدا می‌شوند
const splitTags = (v) =>
  tr(v)
    .split(/[,،]/)
    .map((s) => s.trim())
    .filter(Boolean)
</script>

<template>
  <section id="courses" class="bg-white py-20 lg:py-28 dark:bg-slate-800/50">
    <div class="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
      <SectionHeading :eyebrow="t('courses.eyebrow')" :title="t('courses.title')" />

      <ul v-if="items.length" class="space-y-6">
        <li
          v-for="course in items"
          :key="course.id"
          class="reveal-on-scroll rounded-2xl border border-slate-200 bg-cream p-6 transition-all duration-300 hover:shadow-lg dark:border-slate-700 dark:bg-slate-900/60"
        >
          <div class="flex items-start gap-4">
            <div
              class="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl border border-lab-200 bg-lab-50 dark:border-lab-800 dark:bg-lab-900/30"
            >
              <GraduationCap class="h-5 w-5 text-lab-600 dark:text-lab-400" />
            </div>

            <div class="min-w-0 flex-1">
              <div class="mb-2 flex flex-wrap items-start justify-between gap-2">
                <div>
                  <h3 class="text-sm font-bold text-slate-800 dark:text-slate-100">{{ tr(course.title) }}</h3>
                  <p v-if="tr(course.organization)" class="mt-0.5 text-xs text-slate-500 dark:text-slate-400">
                    {{ tr(course.organization) }}
                  </p>
                </div>
                <span
                  v-if="tr(course.periodText)"
                  class="font-inter rounded-full bg-lab-50 px-2.5 py-0.5 text-xs font-medium text-lab-700 dark:bg-lab-900/30 dark:text-lab-300"
                >{{ tr(course.periodText) }}</span>
              </div>

              <p v-if="tr(course.description)" class="mb-3 text-sm leading-relaxed text-slate-600 dark:text-slate-400">
                {{ tr(course.description) }}
              </p>

              <ul v-if="splitTags(course.tags).length" class="flex flex-wrap gap-1.5">
                <li
                  v-for="tag in splitTags(course.tags)"
                  :key="tag"
                  class="rounded-md bg-slate-100 px-2 py-1 text-xs text-slate-600 dark:bg-slate-700/50 dark:text-slate-300"
                >{{ tag }}</li>
              </ul>
            </div>
          </div>
        </li>
      </ul>
    </div>
  </section>
</template>