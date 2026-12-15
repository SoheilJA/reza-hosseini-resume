import { createApp } from 'vue'
import '@fontsource-variable/vazirmatn'
import '@fontsource-variable/inter'
import '@fontsource-variable/lora'
import '@fontsource-variable/lora/wght-italic.css'
import './style.css'
import App from './App.vue'
import router from './router'

createApp(App).use(router).mount('#app')