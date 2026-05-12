<template>
  <div class="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <div v-if="loading" class="text-center py-16">
      <div class="animate-spin w-12 h-12 border-4 border-primary-500 border-t-transparent rounded-full mx-auto mb-4"></div>
      <p class="text-gray-500">Verificando perfil...</p>
    </div>

    <div v-else-if="hasProfile">
      <div class="card p-8 text-center">
        <div class="w-20 h-20 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-6">
          <svg class="w-10 h-10 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
          </svg>
        </div>

        <h1 class="text-2xl font-bold mb-2">¡Ya tienes una tienda!</h1>
        <p class="text-gray-500 mb-2">Tu tienda: <span class="font-semibold text-gray-700">{{ vendorProfile.store_name }}</span></p>

        <div class="mb-6">
          <span :class="statusBadge(vendorProfile.status)" class="badge text-sm">
            {{ statusLabel(vendorProfile.status) }}
          </span>
        </div>

        <div v-if="vendorProfile.status === 'pending'" class="bg-yellow-50 border border-yellow-200 rounded-lg p-4 mb-6">
          <p class="text-sm text-yellow-800">Tu solicitud está pendiente de aprobación por el administrador.</p>
        </div>

        <div v-if="vendorProfile.status === 'rejected'" class="bg-red-50 border border-red-200 rounded-lg p-4 mb-6">
          <p class="text-sm text-red-800">Tu solicitud fue rechazada. Razón: {{ vendorProfile.rejection_reason || 'No especificada' }}</p>
        </div>

        <div class="flex gap-4 justify-center">
          <router-link to="/vendor/dashboard" class="btn-primary">
            <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6" />
            </svg>
            Ir al Panel
          </router-link>
          <router-link to="/vendor/products" class="btn-secondary">
            <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4" />
            </svg>
            Mis Productos
          </router-link>
        </div>
      </div>
    </div>

    <div v-else>
      <h1 class="text-3xl font-bold mb-8">Registro de Vendedor</h1>

      <div class="card p-6">
        <form @submit.prevent="handleRegister" class="space-y-6">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Nombre de la Tienda *</label>
            <input v-model="form.store_name" type="text" required class="input-field" placeholder="Mi Tienda Agro" />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Descripción</label>
            <textarea v-model="form.description" class="input-field" rows="3" placeholder="Describe tu tienda..."></textarea>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Razón Social</label>
              <input v-model="form.business_name" type="text" class="input-field" />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">NIT/CI</label>
              <input v-model="form.tax_id" type="text" class="input-field" />
            </div>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Teléfono</label>
              <input v-model="form.phone" type="tel" class="input-field" />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">WhatsApp</label>
              <input v-model="form.whatsapp" type="tel" class="input-field" />
            </div>
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Dirección</label>
            <input v-model="form.address" type="text" class="input-field" />
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Ciudad</label>
              <input v-model="form.city" type="text" class="input-field" />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Departamento</label>
              <input v-model="form.department" type="text" class="input-field" />
            </div>
          </div>

          <div class="bg-yellow-50 border border-yellow-200 rounded-lg p-4">
            <p class="text-sm text-yellow-800">
              Tu solicitud será revisada por un administrador. Recibirás una notificación cuando sea aprobada.
            </p>
          </div>

          <button type="submit" class="btn-agro w-full py-3" :disabled="submitting">
            {{ submitting ? 'Enviando...' : 'Enviar Solicitud' }}
          </button>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useToast } from 'vue-toastification'
import { useAuthStore } from '@/stores/auth'
import { vendorService } from '@/services/endpoints'

const router = useRouter()
const toast = useToast()
const authStore = useAuthStore()

const loading = ref(true)
const submitting = ref(false)
const hasProfile = ref(false)
const vendorProfile = ref(null)

const form = ref({
  store_name: '',
  description: '',
  business_name: '',
  tax_id: '',
  phone: '',
  whatsapp: '',
  address: '',
  city: '',
  department: '',
})

const statusLabel = (status) => {
  const labels = { pending: 'Pendiente', approved: 'Aprobado', rejected: 'Rechazado', suspended: 'Suspendido' }
  return labels[status] || status
}

const statusBadge = (status) => {
  const badges = { pending: 'badge-warning', approved: 'badge-success', rejected: 'badge-danger', suspended: 'badge-danger' }
  return badges[status] || 'badge-info'
}

async function handleRegister() {
  submitting.value = true
  try {
    await vendorService.register(form.value)
    toast.success('Solicitud enviada exitosamente')
    await checkProfile()
  } catch (error) {
    toast.error(error.response?.data?.error || 'Error al enviar solicitud')
  } finally {
    submitting.value = false
  }
}

async function checkProfile() {
  try {
    const { data } = await vendorService.myProfile()
    vendorProfile.value = data
    hasProfile.value = true
  } catch (error) {
    hasProfile.value = false
  } finally {
    loading.value = false
  }
}

onMounted(checkProfile)
</script>
