<template>
  <div>
    <h1 class="text-2xl font-bold mb-6">Gestión de Productos</h1>

    <div class="card p-4 mb-6">
      <div class="flex gap-4">
        <input v-model="search" type="text" placeholder="Buscar productos..." class="input-field flex-1" @input="fetchProducts" />
        <select v-model="statusFilter" class="input-field w-48" @change="fetchProducts">
          <option value="">Todos</option>
          <option value="pending">Pendientes</option>
          <option value="approved">Aprobados</option>
          <option value="rejected">Rechazados</option>
        </select>
      </div>
    </div>

    <div class="card overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full">
          <thead class="bg-gray-50">
            <tr>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Producto</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Vendedor</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Precio</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Estado</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Acciones</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-gray-200">
            <tr v-for="product in products" :key="product.id" class="hover:bg-gray-50">
              <td class="px-6 py-4">
                <div class="flex items-center gap-3">
                  <img :src="product.primary_image?.image || '/placeholder.png'" class="w-10 h-10 rounded object-cover" />
                  <div>
                    <p class="font-medium">{{ product.name }}</p>
                    <p class="text-sm text-gray-500">{{ product.category_name }}</p>
                  </div>
                </div>
              </td>
              <td class="px-6 py-4 text-sm">{{ product.vendor_name }}</td>
              <td class="px-6 py-4 font-medium">{{ formatPrice(product.price) }}</td>
              <td class="px-6 py-4">
                <span :class="statusBadge(product.status)" class="badge text-xs">{{ statusLabel(product.status) }}</span>
              </td>
              <td class="px-6 py-4">
                <div class="flex gap-2">
                  <button v-if="product.status === 'pending'" @click="approveProduct(product.slug)" class="text-green-600 hover:text-green-700 text-sm">Aprobar</button>
                  <button v-if="product.status === 'pending'" @click="rejectProduct(product.slug)" class="text-red-600 hover:text-red-700 text-sm">Rechazar</button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useToast } from 'vue-toastification'
import { productService } from '@/services/endpoints'

const toast = useToast()
const products = ref([])
const search = ref('')
const statusFilter = ref('')

const formatPrice = (price) => new Intl.NumberFormat('es-BO', { style: 'currency', currency: 'BOB' }).format(price)
const statusLabel = (status) => ({ draft: 'Borrador', pending: 'Pendiente', approved: 'Aprobado', rejected: 'Rechazado', inactive: 'Inactivo' }[status] || status)
const statusBadge = (status) => ({ draft: 'badge-warning', pending: 'badge-info', approved: 'badge-success', rejected: 'badge-danger', inactive: 'badge-warning' }[status] || 'badge-info')

async function fetchProducts() {
  try {
    const params = {}
    if (search.value) params.search = search.value
    if (statusFilter.value) params.status = statusFilter.value
    const { data } = await productService.list(params)
    products.value = data.results || data
  } catch (error) {
    console.error('Error:', error)
  }
}

async function approveProduct(slug) {
  try {
    await productService.approve(slug)
    const product = products.value.find(p => p.slug === slug)
    if (product) product.status = 'approved'
    toast.success('Producto aprobado')
  } catch (error) {
    toast.error('Error al aprobar')
  }
}

async function rejectProduct(slug) {
  try {
    await productService.reject(slug, { reason: 'No cumple estándares' })
    const product = products.value.find(p => p.slug === slug)
    if (product) product.status = 'rejected'
    toast.success('Producto rechazado')
  } catch (error) {
    toast.error('Error al rechazar')
  }
}

onMounted(fetchProducts)
</script>
