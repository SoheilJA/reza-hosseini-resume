import HomeView from '@/views/HomeView.vue'

export const routes = [
  { path: '/', redirect: '/fa' },
  { path: '/:lang(fa|en)', name: 'home', component: HomeView },
  { path: '/:pathMatch(.*)*', redirect: '/fa' },
]

export function scrollBehavior(to) {
  if (to.hash) return { el: to.hash, behavior: 'smooth' }
  return { top: 0 }
}
