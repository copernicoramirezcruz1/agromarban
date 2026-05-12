<template>
  <footer class="bg-gray-900 text-gray-300">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <div class="grid grid-cols-1 md:grid-cols-4 gap-8">
        <div>
          <div class="flex items-center space-x-2 mb-4">
            <div class="w-10 h-10 bg-gradient-to-br from-primary-500 to-agro-600 rounded-lg flex items-center justify-center">
              <svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3.055 11H5a2 2 0 012 2v1a2 2 0 002 2 2 2 0 012 2v2.945M8 3.935V5.5A2.5 2.5 0 0010.5 8h.5a2 2 0 012 2 2 2 0 104 0 2 2 0 012-2h1.064M15 20.488V18a2 2 0 012-2h3.064M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <span class="text-xl font-bold text-white">AgroMarban</span>
          </div>
          <p class="text-sm text-gray-400">
            Mercado agropecuario multi-vendedor. Conectamos productores con compradores en toda Bolivia.
          </p>
        </div>

        <div>
          <h3 class="text-white font-semibold mb-4">Navegación</h3>
          <ul class="space-y-2 text-sm">
            <li><router-link to="/marketplace" class="hover:text-primary-400 transition-colors">Mercado</router-link></li>
          </ul>
        </div>

        <div>
          <h3 class="text-white font-semibold mb-4">Para Vendedores</h3>
          <ul class="space-y-2 text-sm">
            <li v-if="authStore.isAuthenticated"><router-link to="/vendor/register" class="hover:text-primary-400 transition-colors">Vender en AgroMarban</router-link></li>
            <li><router-link to="/login" class="hover:text-primary-400 transition-colors">Panel de Vendedor</router-link></li>
          </ul>
        </div>

        <div>
          <h3 class="text-white font-semibold mb-4">Soporte</h3>
          <ul class="space-y-2 text-sm">
            <li><a href="#" class="hover:text-primary-400 transition-colors">Centro de Ayuda</a></li>
            <li><a href="#" class="hover:text-primary-400 transition-colors">Términos y Condiciones</a></li>
            <li><a href="#" class="hover:text-primary-400 transition-colors">Política de Privacidad</a></li>
            <li><a href="#" class="hover:text-primary-400 transition-colors">Contacto</a></li>
          </ul>
        </div>
      </div>

      <div class="border-t border-gray-800 mt-8 pt-8 text-center text-sm text-gray-500">
        <p>&copy; {{ new Date().getFullYear() }} AgroMarban. Todos los derechos reservados.</p>
      </div>
    </div>
  </footer>
</template>

<script setup>
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()
</script>
