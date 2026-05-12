<template>
  <div>
    <div class="flex justify-between items-center mb-6">
      <h1 class="text-2xl font-bold">Gestión de Usuarios</h1>
    </div>

    <div class="card overflow-hidden">
      <div class="p-4 border-b">
        <div class="flex gap-4">
          <input v-model="search" type="text" placeholder="Buscar usuarios..." class="input-field flex-1" @input="fetchUsers" />
          <select v-model="roleFilter" class="input-field w-48" @change="fetchUsers">
            <option value="">Todos los roles</option>
            <option value="buyer">Compradores</option>
            <option value="vendor">Vendedores</option>
            <option value="admin">Administradores</option>
          </select>
        </div>
      </div>

      <div class="overflow-x-auto">
        <table class="w-full">
          <thead class="bg-gray-50">
            <tr>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Usuario</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Rol</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Estado</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Fecha</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Acciones</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-gray-200">
            <tr v-for="user in users" :key="user.id" class="hover:bg-gray-50">
              <td class="px-6 py-4">
                <div>
                  <p class="font-medium">{{ user.full_name }}</p>
                  <p class="text-sm text-gray-500">{{ user.email }}</p>
                </div>
              </td>
              <td class="px-6 py-4">
                <span :class="roleBadge(user.role)" class="badge text-xs">{{ roleLabel(user.role) }}</span>
              </td>
              <td class="px-6 py-4">
                <span :class="user.is_blocked ? 'badge-danger' : 'badge-success'" class="badge text-xs">
                  {{ user.is_blocked ? 'Bloqueado' : 'Activo' }}
                </span>
              </td>
              <td class="px-6 py-4 text-sm text-gray-500">{{ formatDate(user.created_at) }}</td>
              <td class="px-6 py-4">
                <button @click="toggleBlock(user)" class="text-sm" :class="user.is_blocked ? 'text-green-600 hover:text-green-700' : 'text-red-600 hover:text-red-700'">
                  {{ user.is_blocked ? 'Desbloquear' : 'Bloquear' }}
                </button>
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
import { adminService } from '@/services/endpoints'

const toast = useToast()
const users = ref([])
const search = ref('')
const roleFilter = ref('')

const roleLabel = (role) => {
  const labels = { buyer: 'Comprador', vendor: 'Vendedor', admin: 'Admin' }
  return labels[role] || role
}

const roleBadge = (role) => {
  const badges = { buyer: 'badge-info', vendor: 'badge-success', admin: 'badge-warning' }
  return badges[role] || 'badge-info'
}

const formatDate = (date) => {
  return new Date(date).toLocaleDateString('es-BO')
}

async function fetchUsers() {
  try {
    const params = {}
    if (search.value) params.search = search.value
    if (roleFilter.value) params.role = roleFilter.value
    const { data } = await adminService.users(params)
    users.value = data.results || data
  } catch (error) {
    console.error('Error loading users:', error)
  }
}

async function toggleBlock(user) {
  try {
    await adminService.blockUser(user.id)
    user.is_blocked = !user.is_blocked
    toast.success(user.is_blocked ? 'Usuario bloqueado' : 'Usuario desbloqueado')
  } catch (error) {
    toast.error('Error al actualizar usuario')
  }
}

onMounted(fetchUsers)
</script>
