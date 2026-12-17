<script setup>
import { Calendar } from "lucide-vue-next";
import SectionHeading from "@/components/SectionHeading.vue";
import { useI18n } from "@/lib/i18n";

const { tr, t, content } = useI18n();
const items = content.education;
</script>

<template>
  <section id="education" class="py-20 lg:py-28">
    <div class="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
      <SectionHeading
        :eyebrow="t('education.eyebrow')"
        :title="t('education.title')"
      />

      <div v-if="items.length" class="relative ps-10">
        <div class="timeline-line" aria-hidden="true"></div>
        <ol>
          <li
            v-for="edu in items"
            :key="edu.id"
            class="reveal-on-scroll relative pb-12 last:pb-0"
          >
            <span class="timeline-dot" aria-hidden="true"></span>
            <div
              class="rounded-2xl border border-slate-200 bg-white p-6 transition-shadow duration-300 hover:shadow-lg dark:border-slate-700 dark:bg-slate-800"
            >
              <div
                class="mb-3 flex flex-wrap items-start justify-between gap-3"
              >
                <div>
                  <h3
                    class="text-lg font-bold text-slate-800 dark:text-slate-100"
                  >
                    {{ tr(edu.degreeTitle) }}
                  </h3>
                  <p
                    class="mt-1 text-sm font-medium text-lab-600 dark:text-lab-400"
                  >
                    {{ tr(edu.university) }}
                  </p>
                </div>
                <span
                  class="font-inter inline-flex items-center gap-1 rounded-full bg-lab-50 px-3 py-1 text-xs font-medium text-lab-700 dark:bg-lab-900/30 dark:text-lab-300"
                >
                  <Calendar class="h-3 w-3" />
                  {{ tr(edu.periodText) }}
                </span>
              </div>

              <p
                v-if="edu.gpa"
                class="mb-2 text-sm leading-relaxed text-slate-600 dark:text-slate-400"
              >
                <strong>{{ t("education.gpa") }}:</strong> {{ edu.gpa }}
              </p>
              <p
                v-if="tr(edu.thesisTitle)"
                class="mb-2 text-sm leading-relaxed text-slate-600 dark:text-slate-400"
              >
                <strong>{{ t("education.thesis") }}:</strong>
                {{ tr(edu.thesisTitle) }}
              </p>
              <p
                v-if="tr(edu.supervisor)"
                class="text-sm leading-relaxed text-slate-600 dark:text-slate-400"
              >
                <strong>{{ t("education.supervisor") }}:</strong>
                {{ tr(edu.supervisor) }}
              </p>
            </div>
          </li>
        </ol>
      </div>
    </div>
  </section>
</template>
