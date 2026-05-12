<template>
  <div>
    <div class="flex justify-between items-center mb-6">
      <h1 class="text-2xl font-bold">Gestión de Vendedores</h1>
      <div class="flex gap-2">
        <button @click="filter = 'pending'" :class="filter === 'pending' ? 'btn-primary' : 'btn-secondary'" class="text-sm">
          Pendientes ({{ pendingCount }})
        </button>
        <button @click="filter = 'approved'" :class="filter === 'approved' ? 'btn-primary' : 'btn-secondary'" class="text-sm">
          Aprobados
        </button>
      </div>
    </div>

    <div class="space-y-4">
      <div v-for="vendor in filteredVendors" :key="vendor.id" class="card p-6">
        <div class="flex flex-col md:flex-row justify-between items-start gap-4">
          <div class="flex items-center gap-4">
            <div class="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center">
              <span class="text-primary-700 font-bold text-xl">{{ vendor.store_name?.[0] }}</span>
            </div>
            <div>
              <h3 class="font-semibold text-lg">{{ vendor.store_name }}</h3>
              <p class="text-gray-500">{{ vendor.user_name }}</p>
              <p class="text-sm text-gray-500">{{ vendor.city }}, {{ vendor.department }}</p>
            </div>
          </div>

          <div class="flex items-center gap-3">
            <span :class="statusBadge(vendor.status)" class="badge">{{ statusLabel(vendor.status) }}</span>
            <template v-if="vendor.status === 'pending'">
              <button @click="approveVendor(vendor.id)" class="btn-primary text-sm">Aprobar</button>
              <button @click="rejectVendor(vendor.id)" class="btn-danger text-sm">Rechazar</button>
            </template>
          </div>
        </div>

        <div v-if="vendor.description" class="mt-4 text-gray-600">
          <p>{{ vendor.description }}</p>
        </div>

        <div class="mt-4 flex gap-6 text-sm text-gray-500">
          <span>Rating: {{ vendor.rating_average }}/5</span>
          <span>Ventas: {{ vendor.total_sales }}</span>
          <span>Productos: {{ vendor.total_products }}</span>
        </div>
      </div>
    </div>

    <div v-if="!filteredVendors.length" class="text-center py-16">
      <p class="text-gray-500">No hay vendedores {{ filter === 'pending' ? 'pendientes' : 'aprobados' }}.</p>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useToast } from 'vue-toastification'
import { vendorService } from '@/services/endpoints'

const toast = useToast()
const vendors = ref([])
const filter = ref('pending')

const pendingCount = computed(() => vendors.value.filter(v => v.status === 'pending').length)

const filteredVendors = computed(() => {
  if (filter.value === 'pending') return vendors.value.filter(v => v.status === 'pending')
  return vendors.value.filter(v => v.status === 'approved')
})

const statusLabel = (status) => {
  const labels = { pending: 'Pendiente', approved: 'Aprobado', rejected: 'Rechazado', suspended: 'Suspendido' }
  return labels[status] || status
}

const statusBadge = (status) => {
  const badges = { pending: 'badge-warning', approved: 'badge-success', rejected: 'badge-danger', suspended: 'badge-danger' }
  return badges[status] || 'badge-info'
}

async function approveVendor(id) {
  try {
    await vendorService.approve(id)
    const vendor = vendors.value.find(v => v.id === id)
    if (vendor) vendor.status = 'approved'
    toast.success('Vendedor aprobado')
  } catch (error) {
    toast.error('Error al aprobar vendedor')
  }
}

async function rejectVendor(id) {
  try {
    await vendorService.reject(id, { rejection_reason: 'No cumple requisitos' })
    vendors.value = vendors.value.filter(v => v.id !== id)
    toast.success('Vendedor rechazado')
  } catch (error) {
    toast.error('Error al rechazar vendedor')
  }
}

onMounted(async () => {
  try {
    const { data } = await vendorService.list()
    vendors.value = data.results || data
  } catch (error) {
    console.error('Error loading vendors:', error)
  }
})
</script>
