<template>
  <nav class="bg-white/80 backdrop-blur-xl border-b border-neutral-100 sticky top-0 z-50">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex justify-between h-16">
        <div class="flex items-center">
          <router-link to="/" class="flex items-center gap-3 group">
            <div class="w-10 h-10 bg-gradient-to-br from-primary-600 to-primary-700 rounded-xl flex items-center justify-center shadow-md shadow-primary-500/20 group-hover:shadow-lg group-hover:shadow-primary-500/30 transition-all duration-300">
              <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3.055 11H5a2 2 0 012 2v1a2 2 0 002 2 2 2 0 012 2v2.945M8 3.935V5.5A2.5 2.5 0 0010.5 8h.5a2 2 0 012 2 2 2 0 104 0 2 2 0 012-2h1.064M15 20.488V18a2 2 0 012-2h3.064M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <span class="text-xl font-bold text-gradient">AgroMarban</span>
          </router-link>

          <div class="hidden md:flex ml-10 space-x-1">
            <router-link to="/marketplace" class="nav-link text-sm font-medium" active-class="nav-link-active">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 100 4 2 2 0 000-4z" />
              </svg>
              Mercado
            </router-link>
          </div>
        </div>

        <div class="flex items-center gap-3">
          <div class="hidden sm:flex flex-1 max-w-md mx-4">
            <div class="relative w-full">
              <input
                v-model="searchQuery"
                type="text"
                placeholder="Buscar productos..."
                class="search-input"
                @keyup.enter="handleSearch"
              />
              <svg class="absolute left-4 top-1/2 -translate-y-1/2 w-4 h-4 text-neutral-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
              </svg>
            </div>
          </div>

          <template v-if="authStore.isAuthenticated">
            <router-link to="/wishlist" class="btn-icon relative" title="Favoritos">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
              </svg>
            </router-link>

            <router-link to="/cart" class="btn-icon relative" title="Carrito">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 100 4 2 2 0 000-4z" />
              </svg>
              <span v-if="cartStore.itemsCount > 0" class="absolute -top-0.5 -right-0.5 bg-primary-600 text-white text-[10px] font-bold rounded-full w-5 h-5 flex items-center justify-center animate-bounce-in">
                {{ cartStore.itemsCount > 9 ? '9+' : cartStore.itemsCount }}
              </span>
            </router-link>

            <router-link to="/chat" class="btn-icon hidden sm:flex" title="Mensajes">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z" />
              </svg>
            </router-link>

            <div class="relative" ref="menuRef">
              <button @click="showMenu = !showMenu" class="flex items-center gap-2 p-1.5 rounded-xl hover:bg-neutral-100 transition-colors">
                <div class="avatar avatar-sm">
                  {{ userInitials }}
                </div>
                <svg class="w-4 h-4 text-neutral-500 hidden sm:block" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
                </svg>
              </button>

              <transition name="scale">
                <div v-if="showMenu" class="absolute right-0 mt-2 w-72 bg-white rounded-2xl shadow-elevated border border-neutral-100 overflow-hidden animate-scale-in">
                  <div class="px-4 py-3 bg-gradient-to-r from-primary-50 to-primary-100/50 border-b border-primary-100">
                    <p class="font-semibold text-neutral-900">{{ authStore.fullName }}</p>
                    <p class="text-sm text-neutral-600">{{ authStore.user?.email }}</p>
                  </div>

                  <div class="py-2">
                    <router-link to="/profile" class="flex items-center gap-3 px-4 py-2.5 text-neutral-700 hover:bg-neutral-50 hover:text-primary-700 transition-colors" @click="showMenu = false">
                      <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                      </svg>
                      Mi Perfil
                    </router-link>
                    <router-link to="/orders" class="flex items-center gap-3 px-4 py-2.5 text-neutral-700 hover:bg-neutral-50 hover:text-primary-700 transition-colors" @click="showMenu = false">
                      <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                      </svg>
                      Mis Pedidos
                    </router-link>
                    <router-link v-if="authStore.isVendor" to="/vendor/dashboard" class="flex items-center gap-3 px-4 py-2.5 text-neutral-700 hover:bg-neutral-50 hover:text-primary-700 transition-colors" @click="showMenu = false">
                      <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
                      </svg>
                      Panel Vendedor
                    </router-link>
                    <router-link v-if="authStore.isAdmin" to="/admin" class="flex items-center gap-3 px-4 py-2.5 text-neutral-700 hover:bg-neutral-50 hover:text-primary-700 transition-colors" @click="showMenu = false">
                      <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z" />
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
                      </svg>
                      Admin Dashboard
                    </router-link>
                  </div>

                  <div class="border-t border-neutral-100 py-2">
                    <button @click="handleLogout" class="flex items-center gap-3 w-full px-4 py-2.5 text-danger-600 hover:bg-danger-50 transition-colors">
                      <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1" />
                      </svg>
                      Cerrar Sesión
                    </button>
                  </div>
                </div>
              </transition>
            </div>
          </template>

          <template v-else>
            <router-link to="/login" class="btn-secondary text-sm hidden sm:inline-flex">
              Iniciar Sesión
            </router-link>
            <router-link to="/register" class="btn-primary text-sm">
              Registrarse
            </router-link>
          </template>

          <button @click="mobileMenu = !mobileMenu" class="md:hidden btn-icon">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path v-if="!mobileMenu" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16" />
              <path v-else stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>
      </div>
    </div>

    <transition name="slide-up">
      <div v-if="mobileMenu" class="md:hidden border-t border-neutral-100 bg-white">
        <div class="p-4 space-y-4">
          <div class="relative">
            <input
              v-model="searchQuery"
              type="text"
              placeholder="Buscar productos..."
              class="search-input"
              @keyup.enter="handleSearch"
            />
            <svg class="absolute left-4 top-1/2 -translate-y-1/2 w-4 h-4 text-neutral-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
            </svg>
          </div>
          <div class="space-y-1">
            <router-link to="/marketplace" class="flex items-center gap-3 px-4 py-3 rounded-xl text-neutral-700 hover:bg-neutral-50 hover:text-primary-700 transition-colors" @click="mobileMenu = false">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 100 4 2 2 0 000-4z" />
              </svg>
              Mercado
            </router-link>
            <router-link v-if="!authStore.isAuthenticated" to="/login" class="flex items-center gap-3 px-4 py-3 rounded-xl text-neutral-700 hover:bg-neutral-50 transition-colors" @click="mobileMenu = false">
              Iniciar Sesión
            </router-link>
          </div>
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
    showMenu.value = false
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

<style scoped>
.animate-bounce-in {
  animation: bounceIn 0.4s cubic-bezier(0.68, -0.55, 0.265, 1.55);
}

@keyframes bounceIn {
  0% { transform: scale(0); }
  50% { transform: scale(1.2); }
  100% { transform: scale(1); }
}

.scale-enter-active,
.scale-leave-active {
  transition: all 0.2s ease;
  transform-origin: top right;
}

.scale-enter-from,
.scale-leave-to {
  opacity: 0;
  transform: scale(0.95) translateY(-10px);
}
</style>