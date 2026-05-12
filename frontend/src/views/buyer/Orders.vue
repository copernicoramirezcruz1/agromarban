<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <h1 class="text-3xl font-bold mb-8">Mis Pedidos</h1>

    <div v-if="loading" class="space-y-4">
      <div v-for="i in 3" :key="i" class="card p-6 animate-pulse">
        <div class="skeleton h-6 w-1/4 mb-4"></div>
        <div class="skeleton h-4 w-1/2"></div>
      </div>
    </div>

    <div v-else-if="orders.length" class="space-y-4">
      <div v-for="order in orders" :key="order.id" class="card p-6">
        <div class="flex flex-col sm:flex-row justify-between items-start sm:items-center mb-4">
          <div>
            <h3 class="font-semibold text-lg">Pedido #{{ order.order_number }}</h3>
            <p class="text-sm text-gray-500">{{ formatDate(order.created_at) }}</p>
          </div>
          <span :class="statusClass(order.status)" class="badge mt-2 sm:mt-0">
            {{ statusLabel(order.status) }}
          </span>
        </div>

        <div class="flex justify-between items-center">
          <div>
            <p class="text-gray-600">{{ order.items_count }} productos</p>
            <p class="text-xl font-bold text-primary-600">{{ formatPrice(order.total) }}</p>
          </div>
          <router-link :to="`/orders/${order.id}`" class="btn-secondary text-sm">
            Ver Detalle
          </router-link>
        </div>
      </div>
    </div>

    <div v-else class="text-center py-16">
      <svg class="w-16 h-16 mx-auto text-gray-300 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
      </svg>
      <h3 class="text-lg font-medium text-gray-900 mb-2">No tienes pedidos</h3>
      <p class="text-gray-500 mb-6">Realiza tu primera compra en nuestro marketplace.</p>
      <router-link to="/marketplace" class="btn-primary">Explorar Productos</router-link>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { orderService } from '@/services/endpoints'

const orders = ref([])
const loading = ref(true)

const formatPrice = (price) => {
  return new Intl.NumberFormat('es-BO', { style: 'currency', currency: 'BOB' }).format(price)
}

const formatDate = (date) => {
  return new Date(date).toLocaleDateString('es-BO', { year: 'numeric', month: 'long', day: 'numeric' })
}

const statusLabel = (status) => {
  const labels = {
    pending: 'Pendiente',
    confirmed: 'Confirmado',
    processing: 'Procesando',
    shipped: 'Enviado',
    delivered: 'Entregado',
    cancelled: 'Cancelado',
  }
  return labels[status] || status
}

const statusClass = (status) => {
  const classes = {
    pending: 'badge-warning',
    confirmed: 'badge-info',
    processing: 'badge-info',
    shipped: 'badge-info',
    delivered: 'badge-success',
    cancelled: 'badge-danger',
  }
  return classes[status] || 'badge-info'
}

onMounted(async () => {
  try {
    const { data } = await orderService.list()
    orders.value = data.results || data
  } catch (error) {
    console.error('Error loading orders:', error)
  } finally {
    loading.value = false
  }
})
</script>
