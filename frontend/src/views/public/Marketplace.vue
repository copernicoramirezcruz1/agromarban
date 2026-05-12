<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <div class="flex flex-col lg:flex-row gap-8">
      <aside class="lg:w-64 flex-shrink-0">
        <div class="card p-6 sticky top-24">
          <h3 class="font-semibold text-lg mb-4">Filtros</h3>

          <div class="mb-6">
            <h4 class="font-medium text-gray-700 mb-2">Tipo</h4>
            <div class="space-y-2">
              <label class="flex items-center">
                <input type="radio" v-model="filters.product_type" value="" class="text-primary-600" @change="applyFilters" />
                <span class="ml-2 text-sm">Todos</span>
              </label>
              <label class="flex items-center">
                <input type="radio" v-model="filters.product_type" value="livestock" class="text-primary-600" @change="applyFilters" />
                <span class="ml-2 text-sm">Pecuario</span>
              </label>
              <label class="flex items-center">
                <input type="radio" v-model="filters.product_type" value="agriculture" class="text-primary-600" @change="applyFilters" />
                <span class="ml-2 text-sm">Agrícola</span>
              </label>
            </div>
          </div>

          <div class="mb-6">
            <h4 class="font-medium text-gray-700 mb-2">Categoría</h4>
            <select v-model="filters.category" class="input-field text-sm" @change="applyFilters">
              <option value="">Todas</option>
              <option v-for="cat in productStore.categories" :key="cat.id" :value="cat.id">
                {{ cat.name }}
              </option>
            </select>
          </div>

          <div class="mb-6">
            <h4 class="font-medium text-gray-700 mb-2">Rango de Precio</h4>
            <div class="flex gap-2">
              <input v-model="filters.min_price" type="number" placeholder="Mín" class="input-field text-sm" @change="applyFilters" />
              <input v-model="filters.max_price" type="number" placeholder="Máx" class="input-field text-sm" @change="applyFilters" />
            </div>
          </div>

          <div class="mb-6">
            <h4 class="font-medium text-gray-700 mb-2">Ordenar por</h4>
            <select v-model="filters.ordering" class="input-field text-sm" @change="applyFilters">
              <option value="-created_at">Más recientes</option>
              <option value="price">Precio: menor a mayor</option>
              <option value="-price">Precio: mayor a menor</option>
              <option value="-rating_average">Mejor calificados</option>
              <option value="-sales_count">Más vendidos</option>
            </select>
          </div>

          <button @click="clearFilters" class="btn-secondary w-full text-sm">
            Limpiar Filtros
          </button>
        </div>
      </aside>

      <div class="flex-1">
        <div class="flex justify-between items-center mb-6">
          <h1 class="text-2xl font-bold">
            {{ searchQuery ? `Resultados para "${searchQuery}"` : 'Mercado' }}
          </h1>
          <p class="text-gray-500">{{ products.length }} productos</p>
        </div>

        <div v-if="loading" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          <div v-for="i in 6" :key="i" class="card p-4">
            <div class="skeleton h-48 w-full mb-4"></div>
            <div class="skeleton h-4 w-3/4 mb-2"></div>
            <div class="skeleton h-4 w-1/2"></div>
          </div>
        </div>

        <div v-else-if="products.length" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          <ProductCard v-for="product in products" :key="product.id" :product="product" />
        </div>

        <div v-else class="text-center py-16">
          <svg class="w-16 h-16 mx-auto text-gray-300 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 13V6a2 2 0 00-2-2H6a2 2 0 00-2 2v7m16 0v5a2 2 0 01-2 2H6a2 2 0 01-2-2v-5m16 0h-2.586a1 1 0 00-.707.293l-2.414 2.414a1 1 0 01-.707.293h-3.172a1 1 0 01-.707-.293l-2.414-2.414A1 1 0 006.586 13H4" />
          </svg>
          <h3 class="text-lg font-medium text-gray-900 mb-2">No se encontraron productos</h3>
          <p class="text-gray-500">Intenta con otros filtros o términos de búsqueda.</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import { useProductStore } from '@/stores/products'
import ProductCard from '@/components/marketplace/ProductCard.vue'

const route = useRoute()
const productStore = useProductStore()

const products = ref([])
const loading = ref(false)
const searchQuery = ref('')

const filters = ref({
  product_type: '',
  category: '',
  min_price: '',
  max_price: '',
  ordering: '-created_at',
  search: '',
})

async function applyFilters() {
  loading.value = true
  const params = { ...filters.value }
  Object.keys(params).forEach(key => {
    if (!params[key]) delete params[key]
  })
  await productStore.fetchProducts(params)
  products.value = productStore.products
  loading.value = false
}

function clearFilters() {
  filters.value = {
    product_type: '',
    category: '',
    min_price: '',
    max_price: '',
    ordering: '-created_at',
    search: '',
  }
  applyFilters()
}

onMounted(async () => {
  await productStore.fetchCategories()

  if (route.query.search) {
    filters.value.search = route.query.search
    searchQuery.value = route.query.search
  }
  if (route.query.product_type) {
    filters.value.product_type = route.query.product_type
  }
  if (route.query.is_featured) {
    filters.value.is_featured = route.query.is_featured
  }

  applyFilters()
})

watch(() => route.query, (newQuery) => {
  if (newQuery.search) {
    filters.value.search = newQuery.search
    searchQuery.value = newQuery.search
  }
  applyFilters()
})
</script>
