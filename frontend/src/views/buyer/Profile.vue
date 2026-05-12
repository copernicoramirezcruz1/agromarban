<template>
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <h1 class="text-3xl font-bold mb-8">Mi Perfil</h1>

    <div class="card p-6">
      <form @submit.prevent="handleUpdate" class="space-y-6">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Nombre</label>
            <input v-model="form.first_name" type="text" class="input-field" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Apellido</label>
            <input v-model="form.last_name" type="text" class="input-field" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Teléfono</label>
            <input v-model="form.phone" type="tel" class="input-field" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Ciudad</label>
            <input v-model="form.city" type="text" class="input-field" />
          </div>
          <div class="md:col-span-2">
            <label class="block text-sm font-medium text-gray-700 mb-1">Dirección</label>
            <input v-model="form.address" type="text" class="input-field" />
          </div>
        </div>

        <div class="flex justify-end">
          <button type="submit" class="btn-primary" :disabled="loading">
            {{ loading ? 'Guardando...' : 'Guardar Cambios' }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useToast } from 'vue-toastification'
import { useAuthStore } from '@/stores/auth'
import { authService } from '@/services/endpoints'

const toast = useToast()
const authStore = useAuthStore()
const loading = ref(false)

const form = ref({
  first_name: '',
  last_name: '',
  phone: '',
  city: '',
  address: '',
})

onMounted(() => {
  if (authStore.user) {
    form.value = {
      first_name: authStore.user.first_name || '',
      last_name: authStore.user.last_name || '',
      phone: authStore.user.phone || '',
      city: authStore.user.city || '',
      address: authStore.user.address || '',
    }
  }
})

async function handleUpdate() {
  loading.value = true
  try {
    await authService.updateProfile(form.value)
    await authStore.fetchProfile()
    toast.success('Perfil actualizado')
  } catch (error) {
    toast.error('Error al actualizar perfil')
  } finally {
    loading.value = false
  }
}
</script>
