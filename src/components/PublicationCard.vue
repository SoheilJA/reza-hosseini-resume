<script setup>
import { Bookmark, CircleCheck, Clock, ExternalLink } from 'lucide-vue-next'
import { useI18n } from '@/lib/i18n'

defineProps({ pub: { type: Object, required: true }, index: { type: Number, required: true } })

const { tr, t } = useI18n()

const statuses = {
  published: {
    icon: CircleCheck,
    cls: 'text-emerald-700 bg-emerald-50 border-emerald-200 dark:text-emerald-300 dark:bg-emerald-900/20 dark:border-emerald-800/40',
  },
  under_review: {
    icon: Clock,
    cls: 'text-amber-700 bg-amber-50 border-amber-200 dark:text-amber-300 dark:bg-amber-900/20 dark:border-amber-800/40',
  },
  accepted: {
    icon: Bookmark,
    cls: 'text-blue-700 bg-blue-50 border-blue-200 dark:text-blue-300 dark:bg-blue-900/20 dark:border-blue-800/40',
  },
}

// فونت Lora و حالت کج فقط برای متن لاتین (در فارسی ظاهر بدی دارد)
const isLatin = (s) => /[A-Za-z]/.test(s || '')
</script>

<template>
  <article
    class="rounded-2xl border border-slate-200 bg-cream p-5 transition-all duration-300 hover:shadow-md sm:p-6 dark:border-slate-700 dark:bg-slate-900/60"
  >
    <div class="flex gap-3 sm:gap-4">
      <span
        class="font-inter flex h-9 w-9 shrink-0 items-center justify-center rounded-xl border border-lab-200 bg-lab-50 text-xs font-bold text-lab-700 sm:h-10 sm:w-10 dark:border-lab-800 dark:bg-lab-900/30 dark:text-lab-400"
      >{{ index + 1 }}</span>

      <div class="min-w-0 flex-1">
        <h3
          dir="auto"
          class="text-sm leading-relaxed font-semibold text-slate-800 dark:text-slate-100"
          :class="isLatin(pub.title) && 'font-lora italic'"
        >{{ pub.title }}</h3>

        <p v-if="tr(pub.venue) || tr(pub.dateText)" class="mt-2 text-sm text-slate-500 dark:text-slate-400">
          <span v-if="tr(pub.venue)" class="font-medium" :class="isLatin(tr(pub.venue)) && 'font-lora italic'">{{ tr(pub.venue) }}</span>
          <template v-if="tr(pub.venue) && tr(pub.dateText)"> — </template>
          {{ tr(pub.dateText) }}
        </p>

        <div class="mt-2.5 flex flex-wrap items-center gap-2">
          <span
            v-if="statuses[pub.status]"
            class="inline-flex items-center gap-1 rounded-full border px-2 py-0.5 text-xs font-medium"
            :class="statuses[pub.status].cls"
          >
            <component :is="statuses[pub.status].icon" class="h-3 w-3" />
            {{ t('status.' + pub.status) }}
          </span>
          <span
            v-if="tr(pub.role)"
            class="rounded-full border border-lab-200 bg-lab-50 px-2 py-0.5 text-xs font-medium text-lab-700 dark:border-lab-800 dark:bg-lab-900/30 dark:text-lab-300"
          >{{ tr(pub.role) }}</span>
        </div>

        <div v-if="pub.url" class="mt-3">
          <a
            :href="pub.url"
            target="_blank"
            rel="noopener noreferrer"
            class="inline-flex items-center gap-1 text-xs font-medium text-lab-700 transition-colors hover:text-lab-800 dark:text-lab-400 dark:hover:text-lab-300"
          >
            <ExternalLink class="h-3 w-3" />
            <span>{{ tr(pub.venue) || t('publications.view') }}</span>
          </a>
        </div>
      </div>
    </div>
  </article>
</template>