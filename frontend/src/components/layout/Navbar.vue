<template>
  <nav class="bg-white shadow-lg sticky top-0 z-50">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex justify-between h-16">
        <div class="flex items-center">
          <router-link to="/" class="flex items-center space-x-2">
            <div class="w-10 h-10 bg-gradient-to-br from-primary-500 to-agro-600 rounded-lg flex items-center justify-center">
              <svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3.055 11H5a2 2 0 012 2v1a2 2 0 002 2 2 2 0 012 2v2.945M8 3.935V5.5A2.5 2.5 0 0010.5 8h.5a2 2 0 012 2 2 2 0 104 0 2 2 0 012-2h1.064M15 20.488V18a2 2 0 012-2h3.064M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <span class="text-xl font-bold text-gradient">AgroMarban</span>
          </router-link>

          <div class="hidden md:flex ml-10 space-x-8">
            <router-link to="/marketplace" class="text-gray-600 hover:text-primary-600 font-medium transition-colors">
              Mercado
            </router-link>
          </div>
        </div>

        <div class="flex items-center space-x-4">
          <div class="hidden sm:flex flex-1 max-w-lg mx-8">
            <div class="relative w-full">
              <input
                v-model="searchQuery"
                type="text"
                placeholder="Buscar productos..."
                class="input-field pl-10 pr-4"
                @keyup.enter="handleSearch"
              />
              <svg class="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
              </svg>
            </div>
          </div>

          <template v-if="authStore.isAuthenticated">
            <router-link to="/wishlist" class="relative p-2 text-gray-600 hover:text-primary-600">
              <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
              </svg>
            </router-link>

            <router-link to="/cart" class="relative p-2 text-gray-600 hover:text-primary-600">
              <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 100 4 2 2 0 000-4z" />
              </svg>
              <span v-if="cartStore.itemsCount > 0" class="absolute -top-1 -right-1 bg-red-500 text-white text-xs rounded-full w-5 h-5 flex items-center justify-center">
                {{ cartStore.itemsCount }}
              </span>
            </router-link>

            <router-link to="/chat" class="p-2 text-gray-600 hover:text-primary-600">
              <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z" />
              </svg>
            </router-link>

            <div class="relative" ref="menuRef">
              <button @click="showMenu = !showMenu" class="flex items-center space-x-2 p-2 rounded-lg hover:bg-gray-100">
                <div class="w-8 h-8 bg-primary-100 rounded-full flex items-center justify-center">
                  <span class="text-primary-700 font-medium text-sm">{{ userInitials }}</span>
                </div>
                <svg class="w-4 h-4 text-gray-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
                </svg>
              </button>

              <transition
                enter-active-class="transition ease-out duration-100"
                enter-from-class="transform opacity-0 scale-95"
                enter-to-class="transform opacity-100 scale-100"
                leave-active-class="transition ease-in duration-75"
                leave-from-class="transform opacity-100 scale-100"
                leave-to-class="transform opacity-0 scale-95"
              >
                <div v-if="showMenu" class="absolute right-0 mt-2 w-56 bg-white rounded-xl shadow-lg py-2 border border-gray-100">
                  <div class="px-4 py-2 border-b border-gray-100">
                    <p class="font-medium text-gray-900">{{ authStore.fullName }}</p>
                    <p class="text-sm text-gray-500">{{ authStore.user?.email }}</p>
                  </div>

                  <router-link to="/profile" class="block px-4 py-2 text-gray-700 hover:bg-gray-50" @click="showMenu = false">
                    Mi Perfil
                  </router-link>
                  <router-link to="/orders" class="block px-4 py-2 text-gray-700 hover:bg-gray-50" @click="showMenu = false">
                    Mis Pedidos
                  </router-link>
                  <router-link v-if="authStore.isVendor" to="/vendor/dashboard" class="block px-4 py-2 text-gray-700 hover:bg-gray-50" @click="showMenu = false">
                    Panel Vendedor
                  </router-link>
                  <router-link v-if="authStore.isAdmin" to="/admin" class="block px-4 py-2 text-gray-700 hover:bg-gray-50" @click="showMenu = false">
                    Admin Dashboard
                  </router-link>

                  <div class="border-t border-gray-100 mt-1 pt-1">
                    <button @click="handleLogout" class="block w-full text-left px-4 py-2 text-red-600 hover:bg-red-50">
                      Cerrar Sesión
                    </button>
                  </div>
                </div>
              </transition>
            </div>
          </template>

          <template v-else>
            <router-link to="/login" class="btn-secondary text-sm">
              Iniciar Sesión
            </router-link>
            <router-link to="/register" class="btn-primary text-sm">
              Registrarse
            </router-link>
          </template>

          <button @click="mobileMenu = !mobileMenu" class="md:hidden p-2 text-gray-600">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path v-if="!mobileMenu" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16" />
              <path v-else stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>
      </div>
    </div>

    <transition
      enter-active-class="transition ease-out duration-200"
      enter-from-class="opacity-0 -translate-y-1"
      enter-to-class="opacity-100 translate-y-0"
      leave-active-class="transition ease-in duration-150"
      leave-from-class="opacity-100 translate-y-0"
      leave-to-class="opacity-0 -translate-y-1"
    >
      <div v-if="mobileMenu" class="md:hidden bg-white border-t border-gray-100 py-4 px-4">
        <div class="mb-4">
          <input
            v-model="searchQuery"
            type="text"
            placeholder="Buscar productos..."
            class="input-field"
            @keyup.enter="handleSearch"
          />
        </div>
        <div class="space-y-2">
          <router-link to="/marketplace" class="block py-2 text-gray-700 hover:text-primary-600" @click="mobileMenu = false">
            Mercado
          </router-link>
        </div>
      </div>
    </transition>
  </nav>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { useCartStore } from '@/stores/cart'

const router = useRouter()
const authStore = useAuthStore()
const cartStore = useCartStore()

const searchQuery = ref('')
const showMenu = ref(false)
const mobileMenu = ref(false)
const menuRef = ref(null)

const userInitials = computed(() => {
  if (!authStore.user) return ''
  return `${authStore.user.first_name?.[0] || ''}${authStore.user.last_name?.[0] || ''}`.toUpperCase()
})

function handleSearch() {
  if (searchQuery.value.trim()) {
    router.push({ name: 'Marketplace', query: { search: searchQuery.value } })
    mobileMenu.value = false
  }
}

function handleLogout() {
  authStore.logout()
  showMenu.value = false
  router.push('/')
}

function handleClickOutside(event) {
  if (menuRef.value && !menuRef.value.contains(event.target)) {
    showMenu.value = false
  }
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
  if (authStore.isAuthenticated) {
    cartStore.fetchCart()
  }
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
})
</script>
