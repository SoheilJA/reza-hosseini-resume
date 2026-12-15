import { computed } from 'vue'
import { useRoute } from 'vue-router'
import content from '@/data/content.json'

export const LANGS = ['fa', 'en']

export function useI18n() {
  const route = useRoute()
  const lang = computed(() => (LANGS.includes(route.params.lang) ? route.params.lang : 'fa'))
  const dir = computed(() => (lang.value === 'fa' ? 'rtl' : 'ltr'))

  // مقدار دوزبانه {fa, en} را به متن زبان فعلی تبدیل می‌کند (اگر انگلیسی خالی بود، فارسی)
  const tr = (v) => (v && typeof v === 'object' ? v[lang.value] || v.fa || '' : (v ?? ''))
  // متن‌های ثابت رابط کاربری با کلید، مثل t('nav.about')
  const t = (key) => tr(content.ui[key])

  return { lang, dir, tr, t, content }
}