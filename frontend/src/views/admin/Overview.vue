<template>
  <div>
    <h1 class="text-3xl font-bold mb-8">Dashboard Administrativo</h1>

    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
      <div class="card p-6">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-gray-500">Usuarios</p>
            <p class="text-2xl font-bold">{{ stats.total_users || 0 }}</p>
          </div>
          <div class="w-12 h-12 bg-blue-100 rounded-full flex items-center justify-center">
            <svg class="w-6 h-6 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z" />
            </svg>
          </div>
        </div>
      </div>
      <div class="card p-6">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-gray-500">Vendedores</p>
            <p class="text-2xl font-bold">{{ stats.total_vendors || 0 }}</p>
          </div>
          <div class="w-12 h-12 bg-green-100 rounded-full flex items-center justify-center">
            <svg class="w-6 h-6 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
            </svg>
          </div>
        </div>
      </div>
      <div class="card p-6">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-gray-500">Productos</p>
            <p class="text-2xl font-bold">{{ stats.total_products || 0 }}</p>
          </div>
          <div class="w-12 h-12 bg-yellow-100 rounded-full flex items-center justify-center">
            <svg class="w-6 h-6 text-yellow-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4" />
            </svg>
          </div>
        </div>
      </div>
      <div class="card p-6">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-gray-500">Ingresos</p>
            <p class="text-2xl font-bold">{{ formatPrice(stats.total_revenue || 0) }}</p>
          </div>
          <div class="w-12 h-12 bg-primary-100 rounded-full flex items-center justify-center">
            <svg class="w-6 h-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
          </div>
        </div>
      </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
      <div class="card p-6">
        <h2 class="font-semibold mb-4">Pendientes de Aprobación</h2>
        <div class="space-y-3">
          <div class="flex justify-between items-center p-3 bg-yellow-50 rounded-lg">
            <span class="text-yellow-800">Vendedores pendientes</span>
            <span class="badge badge-warning">{{ stats.pending_vendors || 0 }}</span>
          </div>
          <div class="flex justify-between items-center p-3 bg-blue-50 rounded-lg">
            <span class="text-blue-800">Productos pendientes</span>
            <span class="badge badge-info">{{ stats.pending_products || 0 }}</span>
          </div>
        </div>
      </div>

      <div class="card p-6">
        <h2 class="font-semibold mb-4">Pedidos Recientes</h2>
        <div v-if="stats.recent_orders?.length" class="space-y-3">
          <div v-for="order in stats.recent_orders.slice(0, 5)" :key="order.id" class="flex justify-between items-center p-3 bg-gray-50 rounded-lg">
            <div>
              <p class="font-medium">#{{ order.order_number }}</p>
              <p class="text-sm text-gray-500">{{ formatDate(order.created_at) }}</p>
            </div>
            <span class="text-primary-600 font-medium">{{ formatPrice(order.total) }}</span>
          </div>
        </div>
        <p v-else class="text-gray-500 text-center py-4">No hay pedidos recientes</p>
      </div>
    </div>

    <div class="card p-6">
      <h2 class="font-semibold mb-4">Productos Más Vendidos</h2>
      <div v-if="stats.top_products?.length" class="overflow-x-auto">
        <table class="w-full">
          <thead>
            <tr class="text-left border-b">
              <th class="pb-3 font-medium text-gray-500">Producto</th>
              <th class="pb-3 font-medium text-gray-500">Precio</th>
              <th class="pb-3 font-medium text-gray-500">Ventas</th>
              <th class="pb-3 font-medium text-gray-500">Rating</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="product in stats.top_products" :key="product.id" class="border-b">
              <td class="py-3">{{ product.name }}</td>
              <td class="py-3">{{ formatPrice(product.price) }}</td>
              <td class="py-3">{{ product.sales_count }}</td>
              <td class="py-3">{{ product.rating_average }}</td>
            </tr>
          </tbody>
        </table>
      </div>
      <p v-else class="text-gray-500 text-center py-4">No hay datos disponibles</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { analyticsService } from '@/services/endpoints'

const stats = ref({})

const formatPrice = (price) => {
  return new Intl.NumberFormat('es-BO', { style: 'currency', currency: 'BOB' }).format(price)
}

const formatDate = (date) => {
  return new Date(date).toLocaleDateString('es-BO', { month: 'short', day: 'numeric' })
}

onMounted(async () => {
  try {
    const { data } = await analyticsService.dashboard()
    stats.value = data
  } catch (error) {
    console.error('Error loading dashboard:', error)
  }
})
</script>
