<script setup>
import { ref } from 'vue'
import { RouterLink, useRoute } from 'vue-router'
import { Download, Menu, Moon, Sun } from 'lucide-vue-next'
import { Sheet, SheetContent, SheetDescription, SheetTitle, SheetTrigger } from '@/components/ui/sheet'
import { useI18n } from '@/lib/i18n'

const { lang, tr, t, content } = useI18n()
const route = useRoute()
const site = content.site
const open = ref(false)
const sections = ['about', 'education', 'courses', 'experience', 'publications', 'projects', 'skills', 'certificates', 'contact']

function toggleTheme() {
  const isDark = document.documentElement.classList.toggle('dark')
  try {
    localStorage.theme = isDark ? 'dark' : 'light'
  } catch {}
}
</script>

<template>
  <header class="fixed inset-x-0 top-0 z-40 border-b border-slate-200/60 bg-cream/80 backdrop-blur-md dark:border-slate-700/60 dark:bg-slate-900/80">
    <div class="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
      <div class="flex h-16 items-center justify-between">
        <a href="#hero" class="font-bold text-lab-600 dark:text-lab-400">{{ tr(site.fullName) }}</a>

        <nav class="hidden items-center gap-0.5 lg:flex" aria-label="Main">
          <a
            v-for="id in sections"
            :key="id"
            :href="'#' + id"
            class="rounded-md px-2.5 py-1.5 text-xs font-medium text-slate-600 transition-colors hover:text-lab-500 dark:text-slate-300 dark:hover:text-lab-400"
          >{{ t('nav.' + id) }}</a>
        </nav>

        <div class="flex items-center gap-1.5">
          <nav class="flex items-center" aria-label="Language">
            <RouterLink
              :to="{ name: 'home', params: { lang: 'fa' }, hash: route.hash }"
              hreflang="fa"
              lang="fa"
              class="px-2 py-1 text-xs font-medium transition-colors"
              :class="lang === 'fa' ? 'text-lab-600 dark:text-lab-400' : 'text-slate-500 hover:text-lab-600 dark:hover:text-lab-400'"
            >FA</RouterLink>
            <span class="text-slate-300" aria-hidden="true">/</span>
            <RouterLink
              :to="{ name: 'home', params: { lang: 'en' }, hash: route.hash }"
              hreflang="en"
              lang="en"
              class="px-2 py-1 text-xs font-medium transition-colors"
              :class="lang === 'en' ? 'text-lab-600 dark:text-lab-400' : 'text-slate-500 hover:text-lab-600 dark:hover:text-lab-400'"
            >EN</RouterLink>
          </nav>

          <button
            type="button"
            :aria-label="t('header.toggleTheme')"
            class="cursor-pointer rounded-lg p-2 text-slate-500 transition-colors hover:bg-slate-200 dark:text-slate-400 dark:hover:bg-slate-700"
            @click="toggleTheme"
          >
            <Moon class="h-4 w-4 dark:hidden" />
            <Sun class="hidden h-4 w-4 dark:block" />
          </button>

          <a
            v-if="site.cvFile"
            :href="site.cvFile"
            download
            class="hidden items-center gap-1.5 rounded-lg bg-lab-500 px-3 py-1.5 text-xs font-medium text-white shadow-sm transition-colors hover:bg-lab-600 sm:inline-flex dark:bg-lab-400 dark:text-slate-900 dark:hover:bg-lab-500"
          >
            <Download class="h-3.5 w-3.5" />
            <span>{{ t('header.resumePdf') }}</span>
          </a>

          <Sheet v-model:open="open">
            <SheetTrigger as-child>
              <button
                type="button"
                :aria-label="t('header.openMenu')"
                class="cursor-pointer rounded-lg p-2 text-slate-500 transition-colors hover:bg-slate-200 lg:hidden dark:text-slate-400 dark:hover:bg-slate-700"
              >
                <Menu class="h-5 w-5" />
              </button>
            </SheetTrigger>
            <SheetContent side="right" class="w-72 bg-cream dark:bg-slate-800">
              <SheetTitle class="p-4 font-bold">{{ t('menu.title') }}</SheetTitle>
              <SheetDescription class="sr-only">{{ t('menu.title') }}</SheetDescription>
              <nav class="space-y-1 px-4" aria-label="Mobile">
                <a
                  v-for="id in sections"
                  :key="id"
                  :href="'#' + id"
                  class="block rounded-lg px-4 py-3 font-medium text-slate-700 transition-colors hover:bg-lab-50 hover:text-lab-600 dark:text-slate-200 dark:hover:bg-lab-900/30 dark:hover:text-lab-400"
                  @click="open = false"
                >{{ t('menu.' + id) }}</a>
              </nav>
              <div v-if="site.cvFile" class="border-t border-slate-200 p-4 dark:border-slate-700">
                <a
                  :href="site.cvFile"
                  download
                  class="flex w-full items-center justify-center gap-2 rounded-lg bg-lab-500 px-4 py-3 text-sm font-medium text-white transition-colors hover:bg-lab-600"
                >
                  <Download class="h-4 w-4" />
                  {{ t('menu.downloadResume') }}
                </a>
              </div>
            </SheetContent>
          </Sheet>
        </div>
      </div>
    </div>
  </header>
</template>