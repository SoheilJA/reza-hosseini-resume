<script setup>
import { Loader } from 'lucide-vue-next'
import SectionHeading from '@/components/SectionHeading.vue'
import { useI18n } from '@/lib/i18n'

const { tr, t, content } = useI18n()
const items = content.projects

// فونت Lora و حالت کج فقط برای متن لاتین
const isLatin = (s) => /[A-Za-z]/.test(s || '')
</script>

<template>
  <section id="projects" class="py-20 lg:py-28">
    <div class="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
      <SectionHeading :eyebrow="t('projects.eyebrow')" :title="t('projects.title')" />

      <ul v-if="items.length" class="grid gap-5 md:grid-cols-2">
        <li
          v-for="proj in items"
          :key="proj.id"
          class="reveal-on-scroll relative overflow-hidden rounded-2xl border border-slate-200 bg-white p-6 transition-all duration-300 hover:shadow-lg dark:border-slate-700 dark:bg-slate-800"
        >
          <div class="absolute start-0 top-0 h-full w-1 bg-amber-400 dark:bg-amber-500" aria-hidden="true"></div>

          <div class="mb-3 flex items-start gap-3">
            <div class="flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-amber-50 dark:bg-amber-900/20">
              <Loader class="h-4 w-4 text-amber-600 dark:text-amber-400" />
            </div>
            <span
              class="inline-flex items-center rounded-full border border-amber-200 bg-amber-50 px-2 py-0.5 text-xs font-medium text-amber-700 dark:border-amber-800/40 dark:bg-amber-900/20 dark:text-amber-300"
            >{{ tr(proj.statusLabel) }}</span>
          </div>

          <h3
            dir="auto"
            class="mb-2 text-sm leading-relaxed font-semibold text-slate-800 dark:text-slate-100"
            :class="isLatin(proj.title) && 'font-lora italic'"
          >{{ proj.title }}</h3>
          <p v-if="tr(proj.description)" class="text-xs leading-relaxed text-slate-500 dark:text-slate-400">
            {{ tr(proj.description) }}
          </p>
        </li>
      </ul>
    </div>
  </section>
</template>