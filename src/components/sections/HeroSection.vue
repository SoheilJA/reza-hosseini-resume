<script setup>
import { Download, Mail } from 'lucide-vue-next'
import { useI18n } from '@/lib/i18n'

const { tr, t, content } = useI18n()
const site = content.site
</script>

<template>
  <section id="hero" class="hex-pattern relative flex min-h-screen items-center overflow-hidden">
    <div class="hero-glow pointer-events-none absolute inset-0" aria-hidden="true"></div>

    <div class="relative mx-auto w-full max-w-6xl px-4 py-24 sm:px-6 lg:px-8 lg:py-32">
      <div class="grid items-center gap-12 lg:grid-cols-5 lg:gap-16">
        <div class="space-y-6 lg:col-span-3">
          <span
            class="rise inline-flex items-center gap-2 rounded-full border border-lab-200 bg-lab-50 px-3 py-1 text-xs font-medium text-lab-700 dark:border-lab-800 dark:bg-lab-900/30 dark:text-lab-300"
            style="--i: 0"
          >
            <span class="h-1.5 w-1.5 animate-pulse rounded-full bg-lab-500 dark:bg-lab-400"></span>
            {{ t('hero.badge') }}
          </span>

          <h1 class="rise text-4xl leading-tight font-extrabold tracking-tight sm:text-5xl lg:text-6xl" style="--i: 1">
            {{ tr(site.fullName) }}
          </h1>

          <p class="rise font-lora text-xl font-medium text-slate-600 italic sm:text-2xl dark:text-slate-300" style="--i: 2">
            {{ tr(site.degreeTitle) }}
          </p>

          <p class="rise max-w-xl text-base leading-relaxed text-slate-600 sm:text-lg dark:text-slate-400" style="--i: 3">
            {{ tr(site.tagline) }}
          </p>

          <div class="rise flex flex-wrap gap-3 pt-2" style="--i: 4">
            <a
              v-if="site.cvFile"
              :href="site.cvFile"
              download
              class="inline-flex items-center gap-2 rounded-xl bg-lab-600 px-6 py-3 text-sm font-semibold text-white shadow-lg shadow-lab-600/25 transition-all hover:bg-lab-700 hover:shadow-xl dark:bg-lab-400 dark:text-slate-900 dark:shadow-lab-400/20 dark:hover:bg-lab-300"
            >
              <Download class="h-4 w-4" />
              {{ t('hero.download') }}
            </a>
            <a
              href="#contact"
              class="inline-flex items-center gap-2 rounded-xl border border-lab-200 bg-lab-50 px-6 py-3 text-sm font-semibold text-lab-700 transition-all hover:bg-lab-100 dark:border-lab-800 dark:bg-lab-900/30 dark:text-lab-300 dark:hover:bg-lab-900/50"
            >
              <Mail class="h-4 w-4" />
              {{ t('hero.contact') }}
            </a>
          </div>
        </div>

        <div class="rise flex justify-center lg:col-span-2" style="--i: 3">
          <div class="relative">
            <div
              class="absolute -inset-3 rounded-[2rem] border border-lab-300/70 ltr:translate-x-3 ltr:translate-y-3 rtl:-translate-x-3 rtl:translate-y-3 dark:border-lab-700/60"
              aria-hidden="true"
            ></div>
            <div class="relative h-72 w-64 overflow-hidden rounded-3xl bg-lab-50 sm:h-80 sm:w-72 lg:h-96 lg:w-80 dark:bg-lab-900/30">
              <img
                v-if="site.profileImage"
                :src="site.profileImage"
                :alt="tr(site.fullName)"
                width="320"
                height="384"
                fetchpriority="high"
                decoding="async"
                class="h-full w-full object-contain object-bottom"
              />
              <svg v-else class="h-full w-full text-lab-500 dark:text-lab-400" viewBox="0 0 320 400" aria-hidden="true">
                <circle cx="160" cy="135" r="58" fill="currentColor" opacity="0.2" />
                <path d="M40 400c0-78 54-128 120-128s120 50 120 128z" fill="currentColor" opacity="0.2" />
              </svg>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>