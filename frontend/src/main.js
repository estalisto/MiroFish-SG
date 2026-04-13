import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import i18n from './i18n'
import vue3GoogleLogin from 'vue3-google-login'

const app = createApp(App)

app.use(router)
app.use(i18n)

// Asegúrate de reemplazar 'YOUR_GOOGLE_CLIENT_ID' por tu Client ID real.
// En un proyecto real podrías importarlo desde import.meta.env.VITE_GOOGLE_CLIENT_ID
app.use(vue3GoogleLogin, {
  clientId: import.meta.env.VITE_GOOGLE_CLIENT_ID || 'YOUR_GOOGLE_CLIENT_ID'
})

app.mount('#app')
