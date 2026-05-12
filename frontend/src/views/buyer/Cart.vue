<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <h1 class="text-3xl font-bold mb-8">Carrito de Compras</h1>

    <div v-if="cartStore.items.length === 0" class="text-center py-16">
      <svg class="w-20 h-20 mx-auto text-gray-300 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 100 4 2 2 0 000-4z" />
      </svg>
      <h2 class="text-xl font-semibold text-gray-700 mb-2">Tu carrito está vacío</h2>
      <p class="text-gray-500 mb-6">Explora nuestros productos y encuentra lo que necesitas.</p>
      <router-link to="/marketplace" class="btn-primary">Explorar Productos</router-link>
    </div>

    <div v-else class="grid grid-cols-1 lg:grid-cols-3 gap-8">
      <div class="lg:col-span-2 space-y-4">
        <div v-for="item in cartStore.items" :key="item.id" class="card p-4 flex gap-4">
          <img :src="item.product_detail?.primary_image?.image || '/placeholder.png'" :alt="item.product_detail?.name" class="w-24 h-24 object-cover rounded-lg" />
          <div class="flex-1">
            <h3 class="font-semibold text-gray-900">{{ item.product_detail?.name }}</h3>
            <p class="text-sm text-gray-500">{{ item.product_detail?.vendor_store }}</p>
            <p class="text-lg font-bold text-primary-600 mt-1">{{ formatPrice(item.unit_price) }}</p>
          </div>
          <div class="flex flex-col items-end justify-between">
            <button @click="removeItem(item.id)" class="text-gray-400 hover:text-red-500">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
              </svg>
            </button>
            <div class="flex items-center border border-gray-300 rounded-lg">
              <button @click="updateQuantity(item, item.quantity - 1)" class="px-2 py-1 text-gray-600 hover:bg-gray-100">-</button>
              <span class="px-3 py-1 border-x border-gray-300">{{ item.quantity }}</span>
              <button @click="updateQuantity(item, item.quantity + 1)" class="px-2 py-1 text-gray-600 hover:bg-gray-100">+</button>
            </div>
          </div>
        </div>
      </div>

      <div>
        <div class="card p-6 sticky top-24">
          <h3 class="text-lg font-semibold mb-4">Resumen del Pedido</h3>
          <div class="space-y-3 mb-6">
            <div class="flex justify-between text-gray-600">
              <span>Subtotal ({{ cartStore.itemsCount }} items)</span>
              <span>{{ formatPrice(cartStore.total) }}</span>
            </div>
            <div class="flex justify-between text-gray-600">
              <span>Envío</span>
              <span class="text-green-600">Gratis</span>
            </div>
            <div class="border-t border-gray-200 pt-3 flex justify-between font-semibold text-lg">
              <span>Total</span>
              <span class="text-primary-600">{{ formatPrice(cartStore.total) }}</span>
            </div>
          </div>
          <router-link to="/checkout" class="btn-agro w-full py-3 text-center block">
            Proceder al Pago
          </router-link>
          <router-link to="/marketplace" class="block text-center text-primary-600 mt-4 text-sm hover:underline">
            Seguir comprando
          </router-link>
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
