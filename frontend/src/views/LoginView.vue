<template>
  <div class="login-container">
    <div class="login-card">
      <div class="logo-container">
        <h2>MiroFish</h2>
        <p>Inicia sesión para continuar</p>
      </div>

      <div class="login-action">
        <GoogleLogin :callback="handleLoginSuccess" prompt />
      </div>

      <div v-if="error" class="error-msg">
        {{ error }}
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'

const router = useRouter()
const route = useRoute()
const error = ref('')

const handleLoginSuccess = (response) => {
  if (response.credential) {
    // Almacenar token
    localStorage.setItem('mirofish_auth_token', response.credential)
    // Redirigir a donde iba el usuario o a Home
    const redirectPath = route.query.redirect || '/'
    router.push(redirectPath)
  } else {
    error.value = 'No se pudo obtener credenciales de Google.'
  }
}
</script>

<style scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
  background-color: #f5f7fa;
}

.login-card {
  background: white;
  padding: 2.5rem;
  border-radius: 12px;
  box-shadow: 0 4px 6px rgba(0,0,0,0.1);
  text-align: center;
  width: 100%;
  max-width: 400px;
}

.logo-container h2 {
  margin: 0 0 0.5rem 0;
  color: #2c3e50;
  font-size: 2rem;
}

.logo-container p {
  color: #7f8c8d;
  margin-bottom: 2rem;
}

.login-action {
  display: flex;
  justify-content: center;
}

.error-msg {
  margin-top: 1rem;
  color: #e74c3c;
  font-size: 0.9rem;
}
</style>
