import { ViteSSG } from 'vite-ssg'
import '@fontsource-variable/vazirmatn'
import '@fontsource-variable/inter'
import '@fontsource-variable/lora'
import '@fontsource-variable/lora/wght-italic.css'
import './style.css'
import App from './App.vue'
import { routes, scrollBehavior } from './router'

// vite-ssg خودش اپ را روی کلاینت mount می‌کند و موقع build هم HTML می‌سازد
export const createApp = ViteSSG(App, { routes, scrollBehavior })
