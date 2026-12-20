import { useHead } from '@unhead/vue'
import { useI18n } from '@/lib/i18n'

const SITE = (import.meta.env.VITE_SITE_URL || 'https://example.com').replace(/\/$/, '')
const LOCALES = { fa: 'fa_IR', en: 'en_US' }

// عنوان، توضیحات، canonical، hreflang، Open Graph و داده‌ی ساختاریافته (JSON-LD)
export function useSeo() {
  const { lang, dir, tr, content } = useI18n()
  const site = content.site

  useHead(() => {
    const l = lang.value
    const other = l === 'fa' ? 'en' : 'fa'
    const name = tr(site.fullName)
    const title = [name, tr(site.degreeTitle)].filter(Boolean).join(' — ')
    const description = (tr(site.tagline) || tr(site.bio)).replace(/\s+/g, ' ').trim().slice(0, 160)
    const url = `${SITE}/${l}`
    const image = site.profileImage ? new URL(site.profileImage, SITE).href : null

    const person = {
      '@context': 'https://schema.org',
      '@type': 'Person',
      name,
      jobTitle: tr(site.degreeTitle) || undefined,
      description: description || undefined,
      url,
      email: site.email || undefined,
      image: image || undefined,
      sameAs: content.socialLinks.map((s) => s.url),
    }

    return {
      htmlAttrs: { lang: l, dir: dir.value },
      title,
      meta: [
        { name: 'description', content: description },
        { property: 'og:type', content: 'website' },
        { property: 'og:title', content: title },
        { property: 'og:description', content: description },
        { property: 'og:url', content: url },
        { property: 'og:locale', content: LOCALES[l] },
        { property: 'og:locale:alternate', content: LOCALES[other] },
        { name: 'twitter:card', content: image ? 'summary_large_image' : 'summary' },
        ...(image
          ? [
              { property: 'og:image', content: image },
              { name: 'twitter:image', content: image },
            ]
          : []),
      ],
      link: [
        { rel: 'canonical', href: url },
        { rel: 'alternate', hreflang: 'fa', href: `${SITE}/fa` },
        { rel: 'alternate', hreflang: 'en', href: `${SITE}/en` },
        { rel: 'alternate', hreflang: 'x-default', href: `${SITE}/fa` },
      ],
      script: [{ type: 'application/ld+json', innerHTML: JSON.stringify(person).replace(/</g, '\\u003c') }],
    }
  })
}
