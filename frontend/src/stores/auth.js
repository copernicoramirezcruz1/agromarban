import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { authService } from '@/services/endpoints'
import api from '@/services/api'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(JSON.parse(localStorage.getItem('user') || 'null'))
  const accessToken = ref(localStorage.getItem('accessToken') || '')
  const refreshToken = ref(localStorage.getItem('refreshToken') || '')
  const loading = ref(false)

  const isAuthenticated = computed(() => !!accessToken.value && !!user.value)
  const isAdmin = computed(() => user.value?.role === 'admin')
  const isVendor = computed(() => user.value?.role === 'vendor')
  const isBuyer = computed(() => user.value?.role === 'buyer')
  const fullName = computed(() => user.value ? `${user.value.first_name} ${user.value.last_name}` : '')

  function setTokens(access, refresh) {
    accessToken.value = access
    refreshToken.value = refresh
    localStorage.setItem('accessToken', access)
    localStorage.setItem('refreshToken', refresh)
  }

  function setUser(userData) {
    user.value = userData
    localStorage.setItem('user', JSON.stringify(userData))
  }

  async function login(email, password) {
    loading.value = true
    try {
      const { data } = await authService.login({ email, password })
      if (data.success) {
        setTokens(data.data.tokens.access, data.data.tokens.refresh)
        setUser(data.data.user)
        return { success: true }
      }
      return { success: false, error: data.error }
    } catch (error) {
      return {
        success: false,
        error: error.response?.data?.error || 'Error al iniciar sesión'
      }
    } finally {
      loading.value = false
    }
  }

  async function register(userData) {
    loading.value = true
    try {
      const { data } = await authService.register(userData)
      if (data.success) {
        setTokens(data.data.tokens.access, data.data.tokens.refresh)
        setUser(data.data.user)
        return { success: true }
      }
      return { success: false, error: data.error }
    } catch (error) {
      return {
        success: false,
        error: error.response?.data?.error || 'Error al registrarse'
      }
    } finally {
      loading.value = false
    }
  }

  async function fetchProfile() {
    try {
      const { data } = await authService.getProfile()
      if (data.success) {
        setUser(data.data)
      }
    } catch (error) {
      console.error('Error fetching profile:', error)
    }
  }

  function logout() {
    user.value = null
    accessToken.value = ''
    refreshToken.value = ''
    localStorage.removeItem('user')
    localStorage.removeItem('accessToken')
    localStorage.removeItem('refreshToken')
  }

  return {
    user,
    accessToken,
    refreshToken,
    loading,
    isAuthenticated,
    isAdmin,
    isVendor,
    isBuyer,
    fullName,
    setTokens,
    setUser,
    login,
    register,
    fetchProfile,
    logout,
  }
})
