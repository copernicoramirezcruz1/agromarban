<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <h1 class="text-3xl font-bold mb-8">Pedidos de Mi Tienda</h1>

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
          <div class="flex items-center gap-2 mt-2 sm:mt-0">
            <select v-model="order.status" @change="updateOrderStatus(order)" class="input-field text-sm py-1">
              <option value="pending">Pendiente</option>
              <option value="confirmed">Confirmado</option>
              <option value="processing">Procesando</option>
              <option value="shipped">Enviado</option>
              <option value="delivered">Entregado</option>
            </select>
          </div>
        </div>
        <div class="flex justify-between items-center">
          <p class="text-xl font-bold text-primary-600">{{ formatPrice(order.total) }}</p>
          <router-link :to="`/orders/${order.id}`" class="btn-secondary text-sm">Ver Detalle</router-link>
        </div>
      </div>
    </div>

    <div v-else class="text-center py-16">
      <h3 class="text-lg font-medium text-gray-900 mb-2">No hay pedidos</h3>
      <p class="text-gray-500">Los pedidos aparecerán aquí cuando los clientes compren tus productos.</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useToast } from 'vue-toastification'
import { orderService } from '@/services/endpoints'

const toast = useToast()
const orders = ref([])
const loading = ref(true)

const formatPrice = (price) => {
  return new Intl.NumberFormat('es-BO', { style: 'currency', currency: 'BOB' }).format(price)
}

const formatDate = (date) => {
  return new Date(date).toLocaleDateString('es-BO', { year: 'numeric', month: 'long', day: 'numeric' })
}

async function updateOrderStatus(order) {
  try {
    await orderService.updateStatus(order.id, { status: order.status })
    toast.success('Estado actualizado')
  } catch (error) {
    toast.error('Error al actualizar estado')
  }
}

onMounted(async () => {
  try {
    const { data } = await orderService.vendorOrders()
    orders.value = data
  } catch (error) {
    console.error('Error loading orders:', error)
  } finally {
    loading.value = false
  }
})
</script>
