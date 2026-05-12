<template>
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <nav class="flex mb-6 text-sm text-gray-500">
      <router-link to="/orders" class="hover:text-primary-600">Pedidos</router-link>
      <span class="mx-2">/</span>
      <span class="text-gray-900">#{{ order?.order_number }}</span>
    </nav>

    <div v-if="loading" class="animate-pulse space-y-4">
      <div class="skeleton h-8 w-1/3"></div>
      <div class="skeleton h-48 w-full"></div>
    </div>

    <div v-else-if="order">
      <div class="card p-6 mb-6">
        <div class="flex justify-between items-start">
          <div>
            <h1 class="text-2xl font-bold mb-2">Pedido #{{ order.order_number }}</h1>
            <p class="text-gray-500">{{ formatDate(order.created_at) }}</p>
          </div>
          <span :class="statusClass(order.status)" class="badge text-sm">
            {{ statusLabel(order.status) }}
          </span>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
        <div class="card p-6">
          <h2 class="font-semibold mb-4">Productos</h2>
          <div class="space-y-4">
            <div v-for="item in order.items" :key="item.id" class="flex gap-4">
              <img :src="item.product_image || '/placeholder.png'" :alt="item.product_name" class="w-16 h-16 object-cover rounded-lg" />
              <div class="flex-1">
                <h3 class="font-medium">{{ item.product_name }}</h3>
                <p class="text-sm text-gray-500">Cantidad: {{ item.quantity }}</p>
                <p class="text-primary-600 font-medium">{{ formatPrice(item.total_price) }}</p>
              </div>
            </div>
          </div>
        </div>

        <div class="card p-6">
          <h2 class="font-semibold mb-4">Resumen</h2>
          <div class="space-y-3">
            <div class="flex justify-between">
              <span class="text-gray-600">Subtotal</span>
              <span>{{ formatPrice(order.subtotal) }}</span>
            </div>
            <div class="flex justify-between">
              <span class="text-gray-600">Envío</span>
              <span>{{ formatPrice(order.shipping_cost) }}</span>
            </div>
            <div class="border-t pt-3 flex justify-between font-semibold text-lg">
              <span>Total</span>
              <span class="text-primary-600">{{ formatPrice(order.total) }}</span>
            </div>
          </div>

          <div class="mt-6">
            <h3 class="font-medium mb-2">Dirección de Envío</h3>
            <p class="text-gray-600 text-sm">{{ order.shipping_address }}</p>
            <p class="text-gray-600 text-sm">{{ order.shipping_city }}, {{ order.shipping_department }}</p>
          </div>

          <div v-if="payments.length" class="mt-6">
            <h3 class="font-medium mb-2">Estado del Pago</h3>
            <div v-for="payment in payments" :key="payment.id" class="flex justify-between items-center p-3 bg-gray-50 rounded-lg">
              <div>
                <p class="text-sm font-medium">{{ payment.payment_number }}</p>
                <p class="text-xs text-gray-500">{{ payment.method === 'qr' ? 'Código QR' : payment.method }}</p>
              </div>
              <span :class="paymentStatusClass(payment.status)" class="badge text-xs">
                {{ paymentStatusLabel(payment.status) }}
              </span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { orderService, paymentService } from '@/services/endpoints'

const route = useRoute()
const order = ref(null)
const payments = ref([])
const loading = ref(true)

const formatPrice = (price) => {
  return new Intl.NumberFormat('es-BO', { style: 'currency', currency: 'BOB' }).format(price)
}

const formatDate = (date) => {
  return new Date(date).toLocaleDateString('es-BO', { year: 'numeric', month: 'long', day: 'numeric', hour: '2-digit', minute: '2-digit' })
}

const statusLabel = (status) => {
  const labels = { pending: 'Pendiente', confirmed: 'Confirmado', processing: 'Procesando', shipped: 'Enviado', delivered: 'Entregado', cancelled: 'Cancelado' }
  return labels[status] || status
}

const statusClass = (status) => {
  const classes = { pending: 'badge-warning', confirmed: 'badge-info', processing: 'badge-info', shipped: 'badge-info', delivered: 'badge-success', cancelled: 'badge-danger' }
  return classes[status] || 'badge-info'
}

const paymentStatusLabel = (status) => {
  const labels = { pending: 'Pendiente', processing: 'Procesando', completed: 'Completado', failed: 'Fallido' }
  return labels[status] || status
}

const paymentStatusClass = (status) => {
  const classes = { pending: 'badge-warning', processing: 'badge-info', completed: 'badge-success', failed: 'badge-danger' }
  return classes[status] || 'badge-info'
}

onMounted(async () => {
  try {
    const { data } = await orderService.get(route.params.id)
    order.value = data

    try {
      const paymentData = await paymentService.byOrder(data.id)
      payments.value = paymentData.data || []
    } catch (e) {}
  } catch (error) {
    console.error('Error loading order:', error)
  } finally {
    loading.value = false
  }
})
</script>
