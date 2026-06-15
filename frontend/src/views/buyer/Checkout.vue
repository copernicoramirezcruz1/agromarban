<template>
  <div class="min-h-screen bg-neutral-50 py-8 px-4">
    <div class="max-w-5xl mx-auto">
      <div class="flex items-center gap-4 mb-8">
        <router-link to="/cart" class="btn-icon">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18" />
          </svg>
        </router-link>
        <h1 class="text-2xl font-bold text-neutral-900">Finalizar Pedido</h1>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-5 gap-8">
        <div class="lg:col-span-3 space-y-6">
          <div class="card-elevated p-6">
            <div class="flex items-center gap-3 mb-6">
              <div class="w-10 h-10 bg-primary-100 rounded-xl flex items-center justify-center">
                <svg class="w-5 h-5 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                </svg>
              </div>
              <div>
                <h2 class="font-semibold text-lg text-neutral-900">Dirección de Envío</h2>
                <p class="text-sm text-neutral-500">¿Dónde enviamos tu pedido?</p>
              </div>
            </div>

            <form class="space-y-4">
              <div>
                <label class="input-label">Dirección completa</label>
                <input v-model="form.shipping_address" type="text" class="input-field" placeholder="Av. Principal #123, Zona Central" required />
              </div>

              <div class="grid grid-cols-2 gap-4">
                <div>
                  <label class="input-label">Ciudad</label>
                  <input v-model="form.shipping_city" type="text" class="input-field" placeholder="Santa Cruz" required />
                </div>
                <div>
                  <label class="input-label">Departamento</label>
                  <input v-model="form.shipping_department" type="text" class="input-field" placeholder="Santa Cruz" required />
                </div>
              </div>

              <div>
                <label class="input-label">Notas del pedido (opcional)</label>
                <textarea v-model="form.notes" class="input-field resize-none" rows="3" placeholder="Instrucciones especiales para la entrega..."></textarea>
              </div>
            </form>
          </div>

          <div class="card-elevated p-6">
            <div class="flex items-center gap-3 mb-6">
              <div class="w-10 h-10 bg-success-100 rounded-xl flex items-center justify-center">
                <svg class="w-5 h-5 text-success-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h18M7 15h1m4 0h1m-7 4h12a3 3 0 003-3V8a3 3 0 00-3-3H6a3 3 0 00-3 3v8a3 3 0 003 3z" />
                </svg>
              </div>
              <div>
                <h2 class="font-semibold text-lg text-neutral-900">Método de Pago</h2>
                <p class="text-sm text-neutral-500">Elige cómo quieres pagar</p>
              </div>
            </div>

            <div class="space-y-3">
              <label class="flex items-center gap-4 p-4 rounded-xl border-2 cursor-pointer transition-all duration-200" :class="paymentMethod === 'qr' ? 'border-primary-500 bg-primary-50' : 'border-neutral-200 hover:border-neutral-300'">
                <input type="radio" v-model="paymentMethod" value="qr" class="w-5 h-5 text-primary-600 focus:ring-primary-500" />
                <div class="flex-1">
                  <div class="flex items-center gap-2">
                    <svg class="w-5 h-5 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v1m6 11h2m-6 0h-2v4m0-11v3m0 0h.01M12 12h4.01M16 20h4M4 12h4m12 0h.01M5 8h2a1 1 0 001-1V5a1 1 0 00-1-1H5a1 1 0 00-1 1v2a1 1 0 001 1zm12 0h2a1 1 0 001-1V5a1 1 0 00-1-1h-2a1 1 0 00-1 1v2a1 1 0 001 1zM5 20h2a1 1 0 001-1v-2a1 1 0 00-1-1H5a1 1 0 00-1 1v2a1 1 0 001 1z" />
                    </svg>
                    <span class="font-semibold text-neutral-900">Código QR</span>
                  </div>
                  <p class="text-sm text-neutral-500 mt-1">Paga escaneando un QR desde tu app de banco</p>
                </div>
                <div class="w-12 h-12 bg-white rounded-lg border border-neutral-200 flex items-center justify-center">
                  <svg class="w-6 h-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v1m6 11h2m-6 0h-2v4m0-11v3m0 0h.01M12 12h4.01M16 20h4M4 12h4m12 0h.01M5 8h2a1 1 0 001-1V5a1 1 0 00-1-1H5a1 1 0 00-1 1v2a1 1 0 001 1zm12 0h2a1 1 0 001-1V5a1 1 0 00-1-1h-2a1 1 0 00-1 1v2a1 1 0 001 1zM5 20h2a1 1 0 001-1v-2a1 1 0 00-1-1H5a1 1 0 00-1 1v2a1 1 0 001 1z" />
                  </svg>
                </div>
              </label>

              <label class="flex items-center gap-4 p-4 rounded-xl border-2 cursor-pointer transition-all duration-200" :class="paymentMethod === 'transfer' ? 'border-primary-500 bg-primary-50' : 'border-neutral-200 hover:border-neutral-300'">
                <input type="radio" v-model="paymentMethod" value="transfer" class="w-5 h-5 text-primary-600 focus:ring-primary-500" />
                <div class="flex-1">
                  <div class="flex items-center gap-2">
                    <svg class="w-5 h-5 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7h12m0 0l-4-4m4 4l-4 4m0 6H4m0 0l4 4m-4-4l4-4" />
                    </svg>
                    <span class="font-semibold text-neutral-900">Transferencia Bancaria</span>
                  </div>
                  <p class="text-sm text-neutral-500 mt-1">Transferencia directa a nuestra cuenta bancaria</p>
                </div>
                <div class="w-12 h-12 bg-white rounded-lg border border-neutral-200 flex items-center justify-center">
                  <svg class="w-6 h-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
                  </svg>
                </div>
              </label>
            </div>
          </div>
        </div>

        <div class="lg:col-span-2">
          <div class="card-elevated p-6 sticky top-20">
            <h3 class="font-semibold text-lg text-neutral-900 mb-6">Resumen del Pedido</h3>

            <div class="space-y-4 mb-6">
              <div v-for="item in cartStore.items" :key="item.id" class="flex items-center gap-4">
                <div class="w-16 h-16 bg-neutral-100 rounded-xl overflow-hidden flex-shrink-0">
                  <img :src="item.product_detail?.primary_image?.image || '/placeholder.png'" :alt="item.product_detail?.name" class="w-full h-full object-cover" />
                </div>
                <div class="flex-1 min-w-0">
                  <p class="text-sm font-medium text-neutral-900 truncate">{{ item.product_detail?.name }}</p>
                  <p class="text-xs text-neutral-500">Cantidad: {{ item.quantity }}</p>
                </div>
                <span class="text-sm font-semibold text-neutral-900">{{ formatPrice(item.total_price) }}</span>
              </div>
            </div>

            <div class="border-t border-neutral-100 pt-4 space-y-3">
              <div class="flex justify-between text-sm">
                <span class="text-neutral-500">Subtotal</span>
                <span class="text-neutral-700">{{ formatPrice(cartStore.total) }}</span>
              </div>
              <div class="flex justify-between text-sm">
                <span class="text-neutral-500">Envío</span>
                <span class="text-success-600 font-medium">Gratis</span>
              </div>
              <div class="flex justify-between text-base font-semibold pt-3 border-t border-neutral-100">
                <span class="text-neutral-900">Total</span>
                <span class="text-primary-600">{{ formatPrice(cartStore.total) }}</span>
              </div>
            </div>

            <button @click="handleCheckout" class="btn-agro w-full py-4 mt-6 text-base" :disabled="loading">
              <svg v-if="loading" class="animate-spin -ml-1 mr-2 h-5 w-5" fill="none" viewBox="0 0 24 24">
                <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
              </svg>
              Confirmar Pedido
            </button>

            <div class="flex items-center justify-center gap-2 mt-4 text-xs text-neutral-500">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
              </svg>
              Pago 100% seguro
            </div>

            <router-link to="/cart" class="block text-center text-sm text-primary-600 hover:text-primary-700 mt-4 font-medium">
              ← Volver al carrito
            </router-link>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useToast } from 'vue-toastification'
import { useCartStore } from '@/stores/cart'
import { orderService, paymentService } from '@/services/endpoints'

const router = useRouter()
const toast = useToast()
const cartStore = useCartStore()

const form = ref({
  shipping_address: '',
  shipping_city: '',
  shipping_department: '',
  notes: '',
})
const paymentMethod = ref('qr')
const loading = ref(false)

const isValid = computed(() => {
  return form.value.shipping_address && form.value.shipping_city && form.value.shipping_department
})

const formatPrice = (price) => {
  return new Intl.NumberFormat('es-BO', { style: 'currency', currency: 'BOB' }).format(price)
}

async function handleCheckout() {
  if (!form.value.shipping_address || !form.value.shipping_city || !form.value.shipping_department) {
    toast.error('Completa la dirección de envío')
    return
  }

  if (!cartStore.items.length) {
    toast.error('Tu carrito está vacío')
    return
  }

  loading.value = true
  try {
    const orderResponse = await orderService.create(form.value)
    await paymentService.create({
      order_id: orderResponse.data.id,
      method: paymentMethod.value,
    })

    toast.success('¡Pedido creado exitosamente!')
    await cartStore.fetchCart()
    router.push(`/orders/${orderResponse.data.id}`)
  } catch (error) {
    const errorMsg = error.response?.data?.error || error.response?.data?.detail || 'Error al crear el pedido'
    toast.error(errorMsg)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  cartStore.fetchCart()
})
</script>