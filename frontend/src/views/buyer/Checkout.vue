<template>
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <h1 class="text-3xl font-bold mb-8">Checkout</h1>

    <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
      <div>
        <div class="card p-6 mb-6">
          <h2 class="text-lg font-semibold mb-4">Dirección de Envío</h2>
          <form class="space-y-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Dirección</label>
              <input v-model="form.shipping_address" type="text" class="input-field" placeholder="Av. Principal #123" required />
            </div>
            <div class="grid grid-cols-2 gap-4">
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">Ciudad</label>
                <input v-model="form.shipping_city" type="text" class="input-field" placeholder="Santa Cruz" required />
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">Departamento</label>
                <input v-model="form.shipping_department" type="text" class="input-field" placeholder="Santa Cruz" required />
              </div>
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Notas (opcional)</label>
              <textarea v-model="form.notes" class="input-field" rows="3" placeholder="Instrucciones especiales de entrega..."></textarea>
            </div>
          </form>
        </div>

        <div class="card p-6">
          <h2 class="text-lg font-semibold mb-4">Método de Pago</h2>
          <div class="space-y-3">
            <label class="flex items-center p-3 border rounded-lg cursor-pointer" :class="paymentMethod === 'qr' ? 'border-primary-500 bg-primary-50' : 'border-gray-200'">
              <input type="radio" v-model="paymentMethod" value="qr" class="text-primary-600" />
              <div class="ml-3">
                <span class="font-medium">Código QR</span>
                <p class="text-sm text-gray-500">Paga con QR de tu banco</p>
              </div>
            </label>
            <label class="flex items-center p-3 border rounded-lg cursor-pointer" :class="paymentMethod === 'transfer' ? 'border-primary-500 bg-primary-50' : 'border-gray-200'">
              <input type="radio" v-model="paymentMethod" value="transfer" class="text-primary-600" />
              <div class="ml-3">
                <span class="font-medium">Transferencia Bancaria</span>
                <p class="text-sm text-gray-500">Transferencia directa</p>
              </div>
            </label>
          </div>
        </div>
      </div>

      <div>
        <div class="card p-6 sticky top-24">
          <h3 class="text-lg font-semibold mb-4">Resumen del Pedido</h3>
          <div class="space-y-3 mb-6">
            <div v-for="item in cartStore.items" :key="item.id" class="flex justify-between text-sm">
              <span class="text-gray-600">{{ item.product_detail?.name }} x{{ item.quantity }}</span>
              <span>{{ formatPrice(item.total_price) }}</span>
            </div>
            <div class="border-t border-gray-200 pt-3 flex justify-between">
              <span class="text-gray-600">Subtotal</span>
              <span>{{ formatPrice(cartStore.total) }}</span>
            </div>
            <div class="flex justify-between">
              <span class="text-gray-600">Envío</span>
              <span class="text-green-600">Gratis</span>
            </div>
            <div class="border-t border-gray-200 pt-3 flex justify-between font-semibold text-lg">
              <span>Total</span>
              <span class="text-primary-600">{{ formatPrice(cartStore.total) }}</span>
            </div>
          </div>

          <button @click="handleCheckout" class="btn-agro w-full py-3" :disabled="loading">
            <svg v-if="loading" class="animate-spin -ml-1 mr-3 h-5 w-5 text-white" fill="none" viewBox="0 0 24 24">
              <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
              <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
            </svg>
            Confirmar Pedido
          </button>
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
  console.log('Checkout started')
  console.log('Form:', form.value)
  console.log('Cart items:', cartStore.items.length)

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
    console.log('Creating order...')
    const orderResponse = await orderService.create(form.value)
    console.log('Order created:', orderResponse.data)

    console.log('Creating payment...')
    const paymentResponse = await paymentService.create({
      order_id: orderResponse.data.id,
      method: paymentMethod.value,
    })
    console.log('Payment created:', paymentResponse.data)

    toast.success('¡Pedido creado exitosamente!')
    await cartStore.fetchCart()
    router.push(`/orders/${orderResponse.data.id}`)
  } catch (error) {
    console.error('Checkout error:', error.response?.data || error.message)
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
