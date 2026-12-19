<script setup>
import { reactive, ref } from 'vue'
import { CircleCheck, Mail, MapPin, Phone, Send, TriangleAlert } from 'lucide-vue-next'
import SectionHeading from '@/components/SectionHeading.vue'
import { useI18n } from '@/lib/i18n'

const { lang, tr, t, content } = useI18n()
const site = content.site
const socialLinks = content.socialLinks

// آدرس API فرم تماس؛ در مرحله‌ی ساخت بک‌اند (Worker) ساخته می‌شود
const ENDPOINT = '/api/contact'

const form = reactive({ name: '', email: '', subject: '', message: '', website: '' })
const errors = reactive({ name: '', email: '', message: '' })
const status = ref('idle') // idle | sending | success | error

const inputCls =
  'w-full rounded-xl border border-slate-300 bg-cream px-4 py-3 text-sm text-slate-800 placeholder-slate-500 transition-colors focus:border-lab-500 focus:ring-2 focus:ring-lab-500/50 focus:outline-none dark:border-slate-600 dark:bg-slate-900/60 dark:text-slate-100 dark:placeholder-slate-400 dark:focus:border-lab-400'

function validate() {
  errors.name = form.name.trim() ? '' : t('form.required')
  errors.message = form.message.trim() ? '' : t('form.required')
  if (!form.email.trim()) errors.email = t('form.required')
  else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email.trim())) errors.email = t('form.invalidEmail')
  else errors.email = ''
  return !errors.name && !errors.email && !errors.message
}

async function submit() {
  status.value = 'idle'
  if (!validate()) return
  status.value = 'sending'
  try {
    const res = await fetch(ENDPOINT, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ ...form, lang: lang.value }),
    })
    if (!res.ok) throw new Error('bad response')
    Object.assign(form, { name: '', email: '', subject: '', message: '', website: '' })
    status.value = 'success'
  } catch {
    status.value = 'error'
  }
}
</script>

<template>
  <section id="contact" class="hex-pattern bg-white py-20 lg:py-28 dark:bg-slate-800/50">
    <div class="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
      <SectionHeading :eyebrow="t('contact.eyebrow')" :title="t('contact.title')" />

      <div class="grid gap-12 lg:grid-cols-5">
        <div class="reveal-on-scroll space-y-6 lg:col-span-2">
          <p class="leading-relaxed text-slate-600 dark:text-slate-300">{{ t('contact.intro') }}</p>

          <ul class="space-y-4">
            <li v-if="site.email">
              <a
                :href="'mailto:' + site.email"
                class="group flex items-center gap-3 text-slate-600 transition-colors hover:text-lab-700 dark:text-slate-300 dark:hover:text-lab-400"
              >
                <span
                  class="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl border border-lab-200 bg-lab-50 transition-colors group-hover:border-lab-600 group-hover:bg-lab-600 dark:border-lab-800 dark:bg-lab-900/30 dark:group-hover:border-lab-400 dark:group-hover:bg-lab-400"
                >
                  <Mail class="h-4 w-4 text-lab-600 transition-colors group-hover:text-white dark:text-lab-400 dark:group-hover:text-slate-900" />
                </span>
                <span class="font-inter text-sm break-all">{{ site.email }}</span>
              </a>
            </li>
            <li v-if="site.phone">
              <a
                :href="'tel:' + site.phone"
                class="group flex items-center gap-3 text-slate-600 transition-colors hover:text-lab-700 dark:text-slate-300 dark:hover:text-lab-400"
              >
                <span
                  class="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl border border-lab-200 bg-lab-50 transition-colors group-hover:border-lab-600 group-hover:bg-lab-600 dark:border-lab-800 dark:bg-lab-900/30 dark:group-hover:border-lab-400 dark:group-hover:bg-lab-400"
                >
                  <Phone class="h-4 w-4 text-lab-600 transition-colors group-hover:text-white dark:text-lab-400 dark:group-hover:text-slate-900" />
                </span>
                <span class="font-inter text-sm" dir="ltr">{{ site.phone }}</span>
              </a>
            </li>
            <li v-if="tr(site.location)" class="flex items-center gap-3 text-slate-600 dark:text-slate-300">
              <span
                class="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl border border-lab-200 bg-lab-50 dark:border-lab-800 dark:bg-lab-900/30"
              >
                <MapPin class="h-4 w-4 text-lab-600 dark:text-lab-400" />
              </span>
              <span class="text-sm">{{ tr(site.location) }}</span>
            </li>
          </ul>

          <ul v-if="socialLinks.length" class="flex flex-wrap gap-2 pt-2">
            <li v-for="link in socialLinks" :key="link.id">
              <a
                :href="link.url"
                target="_blank"
                rel="noopener noreferrer"
                class="inline-block rounded-xl border border-slate-200 bg-slate-100 px-4 py-2 text-sm font-medium text-slate-600 transition-colors hover:border-lab-300 hover:text-lab-700 dark:border-slate-600 dark:bg-slate-700/50 dark:text-slate-300 dark:hover:border-lab-700 dark:hover:text-lab-400"
              >{{ tr(link.platformName) }}</a>
            </li>
          </ul>
        </div>

        <div class="reveal-on-scroll lg:col-span-3">
          <form class="space-y-5" novalidate @submit.prevent="submit">
            <div class="grid gap-5 sm:grid-cols-2">
              <div>
                <label for="cf-name" class="mb-2 block text-sm font-medium text-slate-700 dark:text-slate-300">{{ t('form.name') }}</label>
                <input
                  id="cf-name"
                  v-model="form.name"
                  type="text"
                  name="name"
                  autocomplete="name"
                  required
                  :aria-invalid="!!errors.name"
                  :aria-describedby="errors.name ? 'cf-name-err' : undefined"
                  :placeholder="t('form.namePlaceholder')"
                  :class="inputCls"
                />
                <p v-if="errors.name" id="cf-name-err" class="mt-1.5 text-xs text-red-700 dark:text-red-400">{{ errors.name }}</p>
              </div>
              <div>
                <label for="cf-email" class="mb-2 block text-sm font-medium text-slate-700 dark:text-slate-300">{{ t('form.email') }}</label>
                <input
                  id="cf-email"
                  v-model="form.email"
                  type="email"
                  name="email"
                  autocomplete="email"
                  required
                  dir="ltr"
                  :aria-invalid="!!errors.email"
                  :aria-describedby="errors.email ? 'cf-email-err' : undefined"
                  :placeholder="t('form.emailPlaceholder')"
                  :class="[inputCls, 'font-inter']"
                />
                <p v-if="errors.email" id="cf-email-err" class="mt-1.5 text-xs text-red-700 dark:text-red-400">{{ errors.email }}</p>
              </div>
            </div>

            <div>
              <label for="cf-subject" class="mb-2 block text-sm font-medium text-slate-700 dark:text-slate-300">{{ t('form.subject') }}</label>
              <input
                id="cf-subject"
                v-model="form.subject"
                type="text"
                name="subject"
                :placeholder="t('form.subjectPlaceholder')"
                :class="inputCls"
              />
            </div>

            <div>
              <label for="cf-message" class="mb-2 block text-sm font-medium text-slate-700 dark:text-slate-300">{{ t('form.message') }}</label>
              <textarea
                id="cf-message"
                v-model="form.message"
                name="message"
                rows="5"
                required
                :aria-invalid="!!errors.message"
                :aria-describedby="errors.message ? 'cf-message-err' : undefined"
                :placeholder="t('form.messagePlaceholder')"
                :class="[inputCls, 'resize-none']"
              ></textarea>
              <p v-if="errors.message" id="cf-message-err" class="mt-1.5 text-xs text-red-700 dark:text-red-400">{{ errors.message }}</p>
            </div>

            <!-- تله‌ی ضد اسپم: کاربر واقعی آن را نمی‌بیند و پر نمی‌کند -->
            <div class="absolute -start-[9999px]" aria-hidden="true">
              <label for="cf-website">Website</label>
              <input id="cf-website" v-model="form.website" type="text" name="website" tabindex="-1" autocomplete="off" />
            </div>

            <button
              type="submit"
              :disabled="status === 'sending'"
              class="inline-flex cursor-pointer items-center gap-2 rounded-xl bg-lab-600 px-8 py-3 text-sm font-semibold text-white shadow-lg shadow-lab-600/25 transition-all hover:bg-lab-700 hover:shadow-xl disabled:cursor-wait disabled:opacity-70 dark:bg-lab-400 dark:text-slate-900 dark:shadow-lab-400/20 dark:hover:bg-lab-300"
            >
              <Send class="h-4 w-4" />
              {{ status === 'sending' ? t('form.sending') : t('form.submit') }}
            </button>

            <div role="status" aria-live="polite">
              <p
                v-if="status === 'success'"
                class="flex items-center gap-3 rounded-xl border border-lab-200 bg-lab-50 px-4 py-3 text-sm font-medium text-lab-800 dark:border-lab-800 dark:bg-lab-900/30 dark:text-lab-300"
              >
                <CircleCheck class="h-5 w-5 shrink-0" />
                <span>{{ t('form.success') }}</span>
              </p>
              <p
                v-else-if="status === 'error'"
                class="flex items-center gap-3 rounded-xl border border-red-200 bg-red-50 px-4 py-3 text-sm font-medium text-red-800 dark:border-red-900/50 dark:bg-red-900/20 dark:text-red-300"
              >
                <TriangleAlert class="h-5 w-5 shrink-0" />
                <span>{{ t('form.error') }}</span>
              </p>
            </div>
          </form>
        </div>
      </div>
    </div>
  </section>
</template>
