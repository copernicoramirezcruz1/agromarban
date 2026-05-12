<template>
  <div class="flex min-h-screen bg-gray-100">
    <aside class="w-64 bg-white shadow-lg">
      <div class="p-6">
        <router-link to="/admin" class="flex items-center space-x-2">
          <div class="w-10 h-10 bg-gradient-to-br from-primary-500 to-agro-600 rounded-lg flex items-center justify-center">
            <svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3.055 11H5a2 2 0 012 2v1a2 2 0 002 2 2 2 0 012 2v2.945M8 3.935V5.5A2.5 2.5 0 0010.5 8h.5a2 2 0 012 2 2 2 0 104 0 2 2 0 012-2h1.064M15 20.488V18a2 2 0 012-2h3.064M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
          </div>
          <span class="text-lg font-bold text-gradient">Admin</span>
        </router-link>
      </div>
      <nav class="px-4 pb-4 space-y-1">
        <router-link to="/admin" class="flex items-center px-4 py-2.5 text-gray-700 rounded-lg hover:bg-primary-50 hover:text-primary-600">
          <svg class="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6" /></svg>
          Dashboard
        </router-link>
        <router-link to="/admin/users" class="flex items-center px-4 py-2.5 text-gray-700 rounded-lg hover:bg-primary-50 hover:text-primary-600">
          <svg class="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z" /></svg>
          Usuarios
        </router-link>
        <router-link to="/admin/vendors" class="flex items-center px-4 py-2.5 text-gray-700 rounded-lg hover:bg-primary-50 hover:text-primary-600">
          <svg class="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" /></svg>
          Vendedores
        </router-link>
        <router-link to="/admin/products" class="flex items-center px-4 py-2.5 text-gray-700 rounded-lg hover:bg-primary-50 hover:text-primary-600">
          <svg class="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4" /></svg>
          Productos
        </router-link>
        <router-link to="/admin/orders" class="flex items-center px-4 py-2.5 text-gray-700 rounded-lg hover:bg-primary-50 hover:text-primary-600 bg-primary-50 text-primary-600">
          <svg class="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" /></svg>
          Pedidos
        </router-link>
      </nav>
    </aside>

    <main class="flex-1 p-8">
      <h1 class="text-3xl font-bold mb-8">Gestión de Pedidos</h1>

      <div class="card p-6">
        <div class="overflow-x-auto">
          <table class="w-full">
            <thead>
              <tr class="border-b border-gray-200">
                <th class="text-left py-3 px-4 font-medium text-gray-700">Pedido</th>
                <th class="text-left py-3 px-4 font-medium text-gray-700">Comprador</th>
                <th class="text-left py-3 px-4 font-medium text-gray-700">Total</th>
                <th class="text-left py-3 px-4 font-medium text-gray-700">Estado</th>
                <th class="text-left py-3 px-4 font-medium text-gray-700">Fecha</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="order in orders" :key="order.id" class="border-b border-gray-100 hover:bg-gray-50">
                <td class="py-3 px-4 font-medium">#{{ order.order_number }}</td>
                <td class="py-3 px-4">{{ order.buyer_name }}</td>
                <td class="py-3 px-4 font-medium">{{ formatPrice(order.total) }}</td>
                <td class="py-3 px-4">
                  <span :class="statusBadge(order.status)" class="badge text-xs">{{ statusLabel(order.status) }}</span>
                </td>
                <td class="py-3 px-4 text-sm text-gray-500">{{ formatDate(order.created_at) }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { orderService } from '@/services/endpoints'

const orders = ref([])

const formatPrice = (price) => new Intl.NumberFormat('es-BO', { style: 'currency', currency: 'BOB' }).format(price)
const formatDate = (date) => new Date(date).toLocaleDateString('es-BO')
const statusLabel = (status) => ({ pending: 'Pendiente', confirmed: 'Confirmado', processing: 'Procesando', shipped: 'Enviado', delivered: 'Entregado', cancelled: 'Cancelado' }[status] || status)
const statusBadge = (status) => ({ pending: 'badge-warning', confirmed: 'badge-info', processing: 'badge-info', shipped: 'badge-info', delivered: 'badge-success', cancelled: 'badge-danger' }[status] || 'badge-info')

onMounted(async () => {
  try {
    const { data } = await orderService.list()
    orders.value = data.results || data
  } catch (error) {
    console.error('Error loading orders:', error)
  }
})
</script>
