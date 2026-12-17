<script setup>
import { nextTick, ref } from 'vue'
import SectionHeading from '@/components/SectionHeading.vue'
import PublicationCard from '@/components/PublicationCard.vue'
import { useI18n } from '@/lib/i18n'

const { t, content } = useI18n()

const tabs = [
  { id: 'journal', label: 'publications.tabJournal' },
  { id: 'conference', label: 'publications.tabConference' },
]
const lists = {
  journal: content.publications.filter((p) => p.type === 'journal'),
  conference: content.publications.filter((p) => p.type === 'conference'),
}

const active = ref('journal')
const buttons = {}

// با کلیدهای جهت‌دار هم می‌شود بین دو تب جابه‌جا شد
async function onKeydown(e) {
  if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return
  active.value = active.value === 'journal' ? 'conference' : 'journal'
  await nextTick()
  buttons[active.value]?.focus()
}
</script>

<template>
  <section id="publications" class="bg-white py-20 lg:py-28 dark:bg-slate-800/50">
    <div class="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
      <SectionHeading :eyebrow="t('publications.eyebrow')" :title="t('publications.title')" />

      <div role="tablist" class="reveal-on-scroll mb-8 flex gap-2 border-b border-slate-200 dark:border-slate-700">
        <button
          v-for="tab in tabs"
          :id="'pub-tab-' + tab.id"
          :key="tab.id"
          :ref="(el) => (buttons[tab.id] = el)"
          type="button"
          role="tab"
          :aria-selected="active === tab.id"
          :aria-controls="'pub-panel-' + tab.id"
          :tabindex="active === tab.id ? 0 : -1"
          class="cursor-pointer border-b-2 px-4 py-2.5 text-sm font-medium transition-colors"
          :class="
            active === tab.id
              ? 'border-lab-600 text-lab-700 dark:border-lab-400 dark:text-lab-400'
              : 'border-transparent text-slate-500 hover:text-lab-600 dark:text-slate-400 dark:hover:text-lab-400'
          "
          @click="active = tab.id"
          @keydown="onKeydown"
        >
          {{ t(tab.label) }}
          <span class="text-xs text-slate-500 dark:text-slate-400">({{ lists[tab.id].length }})</span>
        </button>
      </div>

      <!-- هر دو پنل در HTML هستند (برای سئو)، فقط یکی نمایش داده می‌شود -->
      <div
        v-for="tab in tabs"
        v-show="active === tab.id"
        :id="'pub-panel-' + tab.id"
        :key="tab.id"
        role="tabpanel"
        :aria-labelledby="'pub-tab-' + tab.id"
        class="space-y-4"
      >
        <PublicationCard v-for="(pub, i) in lists[tab.id]" :key="pub.id" :pub="pub" :index="i" />
        <p v-if="!lists[tab.id].length" class="text-sm text-slate-500 dark:text-slate-400">{{ t('publications.empty') }}</p>
      </div>
    </div>
  </section>
</template>