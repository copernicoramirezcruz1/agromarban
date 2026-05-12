<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <h1 class="text-3xl font-bold mb-8">Mis Favoritos</h1>

    <div v-if="loading" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
      <div v-for="i in 4" :key="i" class="card p-4 animate-pulse">
        <div class="skeleton h-48 w-full mb-4"></div>
        <div class="skeleton h-4 w-3/4 mb-2"></div>
        <div class="skeleton h-4 w-1/2"></div>
      </div>
    </div>

    <div v-else-if="wishlist.length" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
      <ProductCard v-for="item in wishlist" :key="item.id" :product="item.product" />
    </div>

    <div v-else class="text-center py-16">
      <svg class="w-16 h-16 mx-auto text-gray-300 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
      </svg>
      <h3 class="text-lg font-medium text-gray-900 mb-2">No tienes favoritos</h3>
      <p class="text-gray-500 mb-6">Guarda productos que te interesen.</p>
      <router-link to="/marketplace" class="btn-primary">Explorar Productos</router-link>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { wishlistService } from '@/services/endpoints'
import ProductCard from '@/components/marketplace/ProductCard.vue'

const wishlist = ref([])
const loading = ref(true)

onMounted(async () => {
  try {
    const { data } = await wishlistService.list()
    wishlist.value = data.results || data
  } catch (error) {
    console.error('Error loading wishlist:', error)
  } finally {
    loading.value = false
  }
})
</script>
