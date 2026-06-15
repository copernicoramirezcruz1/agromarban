<template>
  <div class="min-h-screen bg-neutral-50 py-8 px-4">
    <div class="max-w-5xl mx-auto">
      <div class="flex items-center gap-4 mb-8">
        <div class="w-12 h-12 bg-gradient-to-br from-primary-100 to-primary-50 rounded-2xl flex items-center justify-center">
          <svg class="w-6 h-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 100 4 2 2 0 000-4z" />
          </svg>
        </div>
        <div>
          <h1 class="text-2xl font-bold text-neutral-900">Carrito de Compras</h1>
          <p class="text-sm text-neutral-500">{{ cartStore.itemsCount }} productos</p>
        </div>
      </div>

      <div v-if="cartStore.items.length === 0" class="empty-state">
        <div class="w-24 h-24 mx-auto mb-6 bg-gradient-to-br from-neutral-100 to-neutral-50 rounded-3xl flex items-center justify-center">
          <svg class="w-12 h-12 text-neutral-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 100 4 2 2 0 000-4z" />
          </svg>
        </div>
        <h2 class="text-xl font-semibold text-neutral-800 mb-2">Tu carrito está vacío</h2>
        <p class="text-neutral-500 mb-8 max-w-sm">Parece que aún no has añadido productos. Explora nuestro marketplace y encuentra productos increíbles.</p>
        <router-link to="/marketplace" class="btn-primary">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 100 4 2 2 0 000-4z" />
          </svg>
          Explorar Productos
        </router-link>
      </div>

      <div v-else class="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div class="lg:col-span-2 space-y-4">
          <div v-for="(item, index) in cartStore.items" :key="item.id" class="card-elevated p-4 sm:p-6 group animate-fade-in-up" :style="{ animationDelay: `${index * 50}ms` }">
            <div class="flex flex-col sm:flex-row gap-4 sm:gap-6">
              <div class="w-full sm:w-28 h-40 sm:h-28 bg-neutral-100 rounded-2xl overflow-hidden flex-shrink-0">
                <img :src="item.product_detail?.primary_image?.image || '/placeholder.png'" :alt="item.product_detail?.name" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500" />
              </div>

              <div class="flex-1 flex flex-col justify-between">
                <div class="flex justify-between">
                  <div>
                    <h3 class="font-semibold text-neutral-900 mb-1">{{ item.product_detail?.name }}</h3>
                    <p class="text-sm text-neutral-500 flex items-center gap-1">
                      <svg class="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
                      </svg>
                      {{ item.product_detail?.vendor_store }}
                    </p>
                  </div>
                  <button @click="removeItem(item.id)" class="w-10 h-10 rounded-xl text-neutral-400 hover:text-danger-500 hover:bg-danger-50 flex items-center justify-center transition-all duration-200 opacity-0 group-hover:opacity-100 sm:opacity-100">
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                    </svg>
                  </button>
                </div>

                <div class="flex items-end justify-between mt-4 sm:mt-0">
                  <div class="flex items-center gap-3">
                    <div class="flex items-center bg-neutral-100 rounded-xl overflow-hidden">
                      <button @click="updateQuantity(item, item.quantity - 1)" class="w-10 h-10 flex items-center justify-center text-neutral-500 hover:bg-neutral-200 hover:text-neutral-700 transition-colors" :disabled="item.quantity <= 1">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 12H4" />
                        </svg>
                      </button>
                      <span class="w-12 text-center font-medium text-neutral-900">{{ item.quantity }}</span>
                      <button @click="updateQuantity(item, item.quantity + 1)" class="w-10 h-10 flex items-center justify-center text-neutral-500 hover:bg-neutral-200 hover:text-neutral-700 transition-colors">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
                        </svg>
                      </button>
                    </div>
                  </div>
                  <div class="text-right">
                    <p class="text-xl font-bold text-neutral-900">{{ formatPrice(item.total_price) }}</p>
                    <p class="text-sm text-neutral-400">{{ formatPrice(item.unit_price) }} / unidad</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div class="lg:col-span-1">
          <div class="card-elevated p-6 sticky top-20">
            <h3 class="font-semibold text-lg text-neutral-900 mb-6">Resumen del Pedido</h3>

            <div class="space-y-4 mb-6">
              <div class="flex justify-between text-sm">
                <span class="text-neutral-500">Subtotal ({{ cartStore.itemsCount }} items)</span>
                <span class="text-neutral-700">{{ formatPrice(cartStore.total) }}</span>
              </div>
              <div class="flex justify-between text-sm">
                <span class="text-neutral-500">Envío</span>
                <span class="text-success-600 font-medium">Gratis</span>
              </div>
            </div>

            <div class="border-t border-neutral-100 pt-4 mb-6">
              <div class="flex justify-between">
                <span class="text-base font-semibold text-neutral-900">Total</span>
                <span class="text-2xl font-bold text-neutral-900">{{ formatPrice(cartStore.total) }}</span>
              </div>
            </div>

            <router-link to="/checkout" class="btn-agro w-full py-4 text-base">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h18M7 15h1m4 0h1m-7 4h12a3 3 0 003-3V8a3 3 0 00-3-3H6a3 3 0 00-3 3v8a3 3 0 003 3z" />
              </svg>
              Proceder al Pago
            </router-link>

            <router-link to="/marketplace" class="flex items-center justify-center gap-2 text-sm text-primary-600 hover:text-primary-700 mt-4 font-medium">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18" />
              </svg>
              Continuar comprando
            </router-link>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useCartStore } from '@/stores/cart'
import { useToast } from 'vue-toastification'

const cartStore = useCartStore()
const toast = useToast()

const formatPrice = (price) => {
  return new Intl.NumberFormat('es-BO', { style: 'currency', currency: 'BOB' }).format(price)
}

async function updateQuantity(item, newQuantity) {
  if (newQuantity < 1) return
  await cartStore.updateItem(item.id, newQuantity)
}

async function removeItem(itemId) {
  await cartStore.removeItem(itemId)
  toast.success('Producto removido del carrito')
}

onMounted(() => {
  cartStore.fetchCart()
})
</script>

<style scoped>
.animate-fade-in-up {
  animation: fadeInUp 0.4s ease-out both;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>