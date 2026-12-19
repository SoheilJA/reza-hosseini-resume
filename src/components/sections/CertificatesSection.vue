<script setup>
import { Award, ExternalLink } from 'lucide-vue-next'
import SectionHeading from '@/components/SectionHeading.vue'
import { useI18n } from '@/lib/i18n'

const { tr, t, content } = useI18n()
const items = content.certificates

// بخش‌های خط توضیحات، فقط آن‌هایی که مقدار دارند؛ جداکننده‌ی «—» بین‌شان گذاشته می‌شود
function metaParts(cert) {
  const parts = []
  if (tr(cert.issuer)) parts.push({ key: 'issuer', text: tr(cert.issuer) })
  if (cert.serialNumber) parts.push({ key: 'serial', text: cert.serialNumber })
  if (tr(cert.dateText)) parts.push({ key: 'date', text: tr(cert.dateText) })
  if (cert.noExpiry) parts.push({ key: 'noExpiry', text: t('certificates.noExpiry') })
  return parts
}
</script>

<template>
  <section id="certificates" class="py-20 lg:py-28">
    <div class="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
      <SectionHeading :eyebrow="t('certificates.eyebrow')" :title="t('certificates.title')" />

      <ul v-if="items.length" class="space-y-3">
        <li
          v-for="cert in items"
          :key="cert.id"
          class="reveal-on-scroll flex items-start gap-3 rounded-xl border border-slate-200 bg-white p-4 transition-all duration-300 hover:shadow-md sm:p-5 dark:border-slate-700 dark:bg-slate-800"
        >
          <div class="mt-0.5 flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-amber-50 dark:bg-amber-900/20">
            <Award class="h-4 w-4 text-amber-600 dark:text-amber-400" />
          </div>

          <div class="min-w-0 flex-1">
            <h3 class="text-sm font-semibold text-slate-800 dark:text-slate-100">{{ tr(cert.title) }}</h3>

            <p v-if="metaParts(cert).length" class="mt-1 text-xs text-slate-500 dark:text-slate-400">
              <template v-for="(part, i) in metaParts(cert)" :key="part.key">
                <template v-if="i > 0"> — </template>
                <span v-if="part.key === 'issuer'" class="font-medium">{{ part.text }}</span>
                <template v-else-if="part.key === 'serial'">
                  {{ t('certificates.serial') }}: <span class="font-mono">{{ part.text }}</span>
                </template>
                <span v-else-if="part.key === 'noExpiry'" class="font-medium text-emerald-700 dark:text-emerald-400">{{ part.text }}</span>
                <template v-else>{{ part.text }}</template>
              </template>
            </p>

            <a
              v-if="cert.verifyUrl"
              :href="cert.verifyUrl"
              target="_blank"
              rel="noopener noreferrer"
              class="mt-1.5 inline-flex items-center gap-1 text-xs font-medium text-lab-700 transition-colors hover:text-lab-800 dark:text-lab-400 dark:hover:text-lab-300"
            >
              <ExternalLink class="h-3 w-3" />
              {{ t('certificates.verify') }}
            </a>
          </div>
        </li>
      </ul>
    </div>
  </section>
</template>