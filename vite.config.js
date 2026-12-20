import { fileURLToPath, URL } from 'node:url'
import { writeFileSync } from 'node:fs'
import tailwindcss from '@tailwindcss/vite'
import vue from '@vitejs/plugin-vue'
import { defineConfig, loadEnv } from 'vite'

const LANGS = ['fa', 'en']

export default defineConfig(({ mode }) => {
  const env = loadEnv(mode, process.cwd(), '')
  const SITE = (env.VITE_SITE_URL || 'https://example.com').replace(/\/$/, '')

  return {
    plugins: [vue(), tailwindcss()],
    resolve: {
      alias: { '@': fileURLToPath(new URL('./src', import.meta.url)) },
    },
    ssgOptions: {
      // صفحه‌هایی که موقع build به HTML کامل تبدیل می‌شوند
      includedRoutes: () => LANGS.map((l) => `/${l}`),
      // بعد از build: sitemap و robots.txt را می‌سازیم
      onFinished() {
        const today = new Date().toISOString().slice(0, 10)
        const alternates = [
          ...LANGS.map((l) => `    <xhtml:link rel="alternate" hreflang="${l}" href="${SITE}/${l}"/>`),
          `    <xhtml:link rel="alternate" hreflang="x-default" href="${SITE}/fa"/>`,
        ].join('\n')
        const urls = LANGS.map(
          (l) => `  <url>\n    <loc>${SITE}/${l}</loc>\n${alternates}\n    <lastmod>${today}</lastmod>\n  </url>`,
        ).join('\n')
        writeFileSync(
          'dist/sitemap.xml',
          `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n${urls}\n</urlset>\n`,
        )
        writeFileSync('dist/robots.txt', `User-agent: *\nAllow: /\nDisallow: /admin\n\nSitemap: ${SITE}/sitemap.xml\n`)
      },
    },
  }
})
