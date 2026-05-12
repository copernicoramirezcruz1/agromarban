import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { cartService } from '@/services/endpoints'

export const useCartStore = defineStore('cart', () => {
  const items = ref([])
  const total = ref(0)
  const itemsCount = ref(0)
  const loading = ref(false)

  async function fetchCart() {
    loading.value = true
    try {
      const { data } = await cartService.get()
      items.value = data.items || []
      total.value = parseFloat(data.total) || 0
      itemsCount.value = data.items_count || 0
    } catch (error) {
      console.error('Error fetching cart:', error)
    } finally {
      loading.value = false
    }
  }

  async function addToCart(productId, quantity = 1, variantId = null) {
    try {
      const payload = { product_id: productId, quantity }
      if (variantId) payload.variant_id = variantId
      const { data } = await cartService.add(payload)
      items.value = data.items || []
      total.value = parseFloat(data.total) || 0
      itemsCount.value = data.items_count || 0
      return { success: true }
    } catch (error) {
      return { success: false, error: error.response?.data?.error || 'Error al agregar' }
    }
  }

  async function updateItem(itemId, quantity) {
    try {
      const { data } = await cartService.updateItem({ item_id: itemId, quantity })
      items.value = data.items || []
      total.value = parseFloat(data.total) || 0
      itemsCount.value = data.items_count || 0
    } catch (error) {
      console.error('Error updating cart:', error)
    }
  }

  async function removeItem(itemId) {
    try {
      const { data } = await cartService.remove({ item_id: itemId })
      items.value = data.items || []
      total.value = parseFloat(data.total) || 0
      itemsCount.value = data.items_count || 0
    } catch (error) {
      console.error('Error removing from cart:', error)
    }
  }

  async function clearCart() {
    try {
      await cartService.clear()
      items.value = []
      total.value = 0
      itemsCount.value = 0
    } catch (error) {
      console.error('Error clearing cart:', error)
    }
  }

  return {
    items,
    total,
    itemsCount,
    loading,
    fetchCart,
    addToCart,
    updateItem,
    removeItem,
    clearCart,
  }
})
