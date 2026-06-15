<template>
  <div class="p-8">
    <div class="mb-8">
      <h1 class="text-2xl font-bold text-neutral-900 mb-2">Dashboard Administrativo</h1>
      <p class="text-neutral-500">Resumen de la actividad de la plataforma</p>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
      <div class="stat-card group hover:shadow-card-hover transition-all duration-300">
        <div class="flex items-center justify-between mb-4">
          <div class="w-12 h-12 bg-gradient-to-br from-primary-100 to-primary-50 rounded-2xl flex items-center justify-center group-hover:scale-110 transition-transform duration-300">
            <svg class="w-6 h-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z" />
            </svg>
          </div>
          <span class="badge-success text-xs">+12%</span>
        </div>
        <p class="text-sm text-neutral-500 mb-1">Usuarios Totales</p>
        <p class="text-3xl font-bold text-neutral-900">{{ stats.total_users || 0 }}</p>
      </div>

      <div class="stat-card group hover:shadow-card-hover transition-all duration-300">
        <div class="flex items-center justify-between mb-4">
          <div class="w-12 h-12 bg-gradient-to-br from-success-100 to-success-50 rounded-2xl flex items-center justify-center group-hover:scale-110 transition-transform duration-300">
            <svg class="w-6 h-6 text-success-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
            </svg>
          </div>
          <span class="badge-success text-xs">+8%</span>
        </div>
        <p class="text-sm text-neutral-500 mb-1">Vendedores</p>
        <p class="text-3xl font-bold text-neutral-900">{{ stats.total_vendors || 0 }}</p>
      </div>

      <div class="stat-card group hover:shadow-card-hover transition-all duration-300">
        <div class="flex items-center justify-between mb-4">
          <div class="w-12 h-12 bg-gradient-to-br from-warning-100 to-warning-50 rounded-2xl flex items-center justify-center group-hover:scale-110 transition-transform duration-300">
            <svg class="w-6 h-6 text-warning-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4" />
            </svg>
          </div>
          <span class="badge-warning text-xs">+23%</span>
        </div>
        <p class="text-sm text-neutral-500 mb-1">Productos</p>
        <p class="text-3xl font-bold text-neutral-900">{{ stats.total_products || 0 }}</p>
      </div>

      <div class="stat-card group hover:shadow-card-hover transition-all duration-300">
        <div class="flex items-center justify-between mb-4">
          <div class="w-12 h-12 bg-gradient-to-br from-primary-100 to-primary-50 rounded-2xl flex items-center justify-center group-hover:scale-110 transition-transform duration-300">
            <svg class="w-6 h-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
          </div>
          <span class="badge-success text-xs">+18%</span>
        </div>
        <p class="text-sm text-neutral-500 mb-1">Ingresos Totales</p>
        <p class="text-3xl font-bold text-neutral-900">{{ formatPrice(stats.total_revenue || 0) }}</p>
      </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
      <div class="card-elevated p-6">
        <h2 class="font-semibold text-lg text-neutral-900 mb-6 flex items-center gap-2">
          <svg class="w-5 h-5 text-warning-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
          </svg>
          Pendientes de Aprobación
        </h2>
        <div class="space-y-4">
          <div class="flex items-center justify-between p-4 bg-warning-50 rounded-xl border border-warning-100">
            <div class="flex items-center gap-3">
              <div class="w-10 h-10 bg-warning-100 rounded-xl flex items-center justify-center">
                <svg class="w-5 h-5 text-warning-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
                </svg>
              </div>
              <span class="font-medium text-warning-800">Vendedores pendientes</span>
            </div>
            <span class="badge-warning text-base font-semibold px-3 py-1">{{ stats.pending_vendors || 0 }}</span>
          </div>

          <div class="flex items-center justify-between p-4 bg-primary-50 rounded-xl border border-primary-100">
            <div class="flex items-center gap-3">
              <div class="w-10 h-10 bg-primary-100 rounded-xl flex items-center justify-center">
                <svg class="w-5 h-5 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4" />
                </svg>
              </div>
              <span class="font-medium text-primary-800">Productos pendientes</span>
            </div>
            <span class="badge-primary text-base font-semibold px-3 py-1">{{ stats.pending_products || 0 }}</span>
          </div>
        </div>
      </div>

      <div class="card-elevated p-6">
        <h2 class="font-semibold text-lg text-neutral-900 mb-6 flex items-center gap-2">
          <svg class="w-5 h-5 text-primary-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
          Pedidos Recientes
        </h2>
        <div v-if="stats.recent_orders?.length" class="space-y-3">
          <div v-for="order in stats.recent_orders.slice(0, 5)" :key="order.id" class="flex items-center justify-between p-4 bg-neutral-50 rounded-xl hover:bg-neutral-100 transition-colors">
            <div class="flex items-center gap-3">
              <div class="w-10 h-10 bg-primary-100 rounded-xl flex items-center justify-center">
                <span class="text-sm font-semibold text-primary-700">#{{ order.order_number?.slice(-4) }}</span>
              </div>
              <div>
                <p class="font-medium text-neutral-900">{{ order.buyer_name || 'Cliente' }}</p>
                <p class="text-xs text-neutral-500">{{ formatDate(order.created_at) }}</p>
              </div>
            </div>
            <span class="font-semibold text-primary-600">{{ formatPrice(order.total) }}</span>
          </div>
        </div>
        <p v-else class="text-neutral-500 text-center py-8">No hay pedidos recientes</p>
      </div>
    </div>

    <div class="card-elevated p-6">
      <h2 class="font-semibold text-lg text-neutral-900 mb-6 flex items-center gap-2">
        <svg class="w-5 h-5 text-success-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6" />
        </svg>
        Productos Más Vendidos
      </h2>
      <div v-if="stats.top_products?.length" class="table-container">
        <table class="table">
          <thead>
            <tr>
              <th class="text-left">Producto</th>
              <th class="text-left">Precio</th>
              <th class="text-left">Ventas</th>
              <th class="text-left">Rating</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="product in stats.top_products" :key="product.id" class="hover:bg-neutral-50 transition-colors">
              <td class="font-medium text-neutral-900">{{ product.name }}</td>
              <td class="text-neutral-600">{{ formatPrice(product.price) }}</td>
              <td>
                <span class="inline-flex items-center gap-1 text-neutral-600">
                  <svg class="w-4 h-4 text-success-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6" />
                  </svg>
                  {{ product.sales_count || 0 }}
                </span>
              </td>
              <td>
                <div class="flex items-center gap-1">
                  <svg class="w-4 h-4 text-warning-400 fill-current" viewBox="0 0 20 20">
                    <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
                  </svg>
                  <span class="text-neutral-600">{{ product.rating_average?.toFixed(1) || '0.0' }}</span>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
      <p v-else class="text-neutral-500 text-center py-8">No hay datos disponibles</p>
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
  return new Date(date).toLocaleDateString('es-BO', { month: 'short', day: 'numeric', year: 'numeric' })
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