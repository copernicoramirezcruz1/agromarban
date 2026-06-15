<template>
  <div class="min-h-screen bg-neutral-50">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div class="flex flex-col lg:flex-row gap-8">
        <aside class="lg:w-72 flex-shrink-0">
          <div class="card-elevated p-6 sticky top-20">
            <div class="flex items-center justify-between mb-6">
              <h3 class="font-semibold text-lg text-neutral-900">Filtros</h3>
              <button v-if="hasActiveFilters" @click="clearFilters" class="text-sm text-primary-600 hover:text-primary-700 font-medium">
                Limpiar todo
              </button>
            </div>

            <div class="space-y-6">
              <div>
                <h4 class="text-sm font-medium text-neutral-700 mb-3">Tipo de Producto</h4>
                <div class="space-y-2">
                  <label class="flex items-center gap-3 p-2.5 rounded-xl hover:bg-neutral-50 cursor-pointer transition-colors" :class="{ 'bg-primary-50 border border-primary-100': filters.product_type === '' }">
                    <input type="radio" v-model="filters.product_type" value="" class="w-4 h-4 text-primary-600 focus:ring-primary-500" @change="applyFilters" />
                    <span class="text-sm text-neutral-700">Todos</span>
                  </label>
                  <label class="flex items-center gap-3 p-2.5 rounded-xl hover:bg-neutral-50 cursor-pointer transition-colors" :class="{ 'bg-primary-50 border border-primary-100': filters.product_type === 'livestock' }">
                    <input type="radio" v-model="filters.product_type" value="livestock" class="w-4 h-4 text-primary-600 focus:ring-primary-500" @change="applyFilters" />
                    <span class="text-sm text-neutral-700">Pecuario</span>
                  </label>
                  <label class="flex items-center gap-3 p-2.5 rounded-xl hover:bg-neutral-50 cursor-pointer transition-colors" :class="{ 'bg-primary-50 border border-primary-100': filters.product_type === 'agriculture' }">
                    <input type="radio" v-model="filters.product_type" value="agriculture" class="w-4 h-4 text-primary-600 focus:ring-primary-500" @change="applyFilters" />
                    <span class="text-sm text-neutral-700">Agrícola</span>
                  </label>
                </div>
              </div>

              <div class="border-t border-neutral-100" />

              <div>
                <h4 class="text-sm font-medium text-neutral-700 mb-3">Categoría</h4>
                <select v-model="filters.category" class="input-field text-sm" @change="applyFilters">
                  <option value="">Todas las categorías</option>
                  <option v-for="cat in productStore.categories" :key="cat.id" :value="cat.id">
                    {{ cat.name }}
                  </option>
                </select>
              </div>

              <div class="border-t border-neutral-100" />

              <div>
                <h4 class="text-sm font-medium text-neutral-700 mb-3">Rango de Precio</h4>
                <div class="flex gap-3">
                  <div class="flex-1">
                    <input v-model="filters.min_price" type="number" placeholder="Mín" class="input-field text-sm" @change="applyFilters" />
                  </div>
                  <div class="flex-1">
                    <input v-model="filters.max_price" type="number" placeholder="Máx" class="input-field text-sm" @change="applyFilters" />
                  </div>
                </div>
              </div>

              <div class="border-t border-neutral-100" />

              <div>
                <h4 class="text-sm font-medium text-neutral-700 mb-3">Ordenar por</h4>
                <select v-model="filters.ordering" class="input-field text-sm" @change="applyFilters">
                  <option value="-created_at">Más recientes</option>
                  <option value="price">Precio: menor a mayor</option>
                  <option value="-price">Precio: mayor a menor</option>
                  <option value="-rating_average">Mejor calificados</option>
                  <option value="-sales_count">Más vendidos</option>
                </select>
              </div>
            </div>
          </div>
        </aside>

        <div class="flex-1">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 mb-8">
            <div>
              <h1 class="text-2xl font-bold text-neutral-900">
                {{ searchQuery ? `Resultados para "${searchQuery}"` : 'Mercado' }}
              </h1>
              <p class="text-sm text-neutral-500 mt-1">{{ products.length }} productos encontrados</p>
            </div>
          </div>

          <div v-if="loading" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
            <div v-for="i in 6" :key="i" class="card p-4">
              <div class="skeleton aspect-square w-full mb-4 rounded-xl" />
              <div class="skeleton h-4 w-3/4 mb-2 rounded" />
              <div class="skeleton h-4 w-1/2 rounded" />
            </div>
          </div>

          <div v-else-if="products.length" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
            <ProductCard v-for="product in products" :key="product.id" :product="product" class="animate-fade-in-up" :style="{ animationDelay: `${products.indexOf(product) * 50}ms` }" />
          </div>

          <div v-else class="empty-state">
            <svg class="empty-state-icon" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M20 13V6a2 2 0 00-2-2H6a2 2 0 00-2 2v7m16 0v5a2 2 0 01-2 2H6a2 2 0 01-2-2v-5m16 0h-2.586a1 1 0 00-.707.293l-2.414 2.414a1 1 0 01-.707.293h-3.172a1 1 0 01-.707-.293l-2.414-2.414A1 1 0 006.586 13H4" />
            </svg>
            <h3 class="empty-state-title">No se encontraron productos</h3>
            <p class="empty-state-description">Intenta con otros filtros o términos de búsqueda.</p>
            <button @click="clearFilters" class="btn-primary">
              Limpiar Filtros
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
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

const hasActiveFilters = computed(() => {
  return filters.value.product_type || filters.value.category || filters.value.min_price || filters.value.max_price || filters.value.search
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

<style scoped>
.animate-fade-in-up {
  animation: fadeInUp 0.4s ease-out both;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>