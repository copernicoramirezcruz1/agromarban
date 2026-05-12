<template>
  <router-link :to="`/product/${product.slug}`" class="card overflow-hidden group">
    <div class="relative h-48 bg-gray-100 overflow-hidden">
      <img
        :src="product.primary_image?.image || '/placeholder.png'"
        :alt="product.name"
        class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
      />
      <div class="absolute top-2 left-2 flex gap-1">
        <span v-if="product.discount_percentage" class="badge badge-danger">
          -{{ product.discount_percentage }}%
        </span>
        <span v-if="product.is_featured" class="badge badge-warning">Destacado</span>
      </div>
      <button
        @click.prevent="toggleWishlist"
        class="absolute top-2 right-2 w-8 h-8 bg-white rounded-full shadow flex items-center justify-center hover:bg-red-50 transition-colors"
      >
        <svg class="w-5 h-5" :class="isWishlisted ? 'text-red-500 fill-current' : 'text-gray-400'" viewBox="0 0 24 24">
          <path d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
        </svg>
      </button>
    </div>

    <div class="p-4">
      <div class="flex items-center gap-1 mb-1">
        <span class="text-xs text-gray-500 bg-gray-100 px-2 py-0.5 rounded">
          {{ product.product_type === 'livestock' ? 'Pecuario' : 'Agrícola' }}
        </span>
      </div>

      <h3 class="font-semibold text-gray-900 mb-1 line-clamp-2 group-hover:text-primary-600 transition-colors">
        {{ product.name }}
      </h3>

      <p v-if="product.short_description" class="text-sm text-gray-500 mb-2 line-clamp-1">
        {{ product.short_description }}
      </p>

      <div v-if="product.attributes?.length" class="flex flex-wrap gap-1 mb-2">
        <span v-for="(attr, idx) in product.attributes.slice(0, 3)" :key="idx" class="text-xs bg-primary-50 text-primary-700 px-2 py-0.5 rounded-full">
          {{ attr.name }}: {{ attr.value }}
        </span>
        <span v-if="product.attributes.length > 3" class="text-xs text-gray-400">+{{ product.attributes.length - 3 }}</span>
      </div>

      <div class="flex items-center gap-2 mb-2">
        <div class="flex text-yellow-400">
          <svg v-for="i in 5" :key="i" class="w-3.5 h-3.5" :class="i <= Math.round(product.rating_average) ? 'fill-current' : 'text-gray-300'" viewBox="0 0 20 20">
            <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
          </svg>
        </div>
        <span class="text-xs text-gray-500">({{ product.rating_count }})</span>
      </div>

      <div class="flex items-center justify-between">
        <div>
          <span class="text-xl font-bold text-primary-600">{{ formatPrice(product.price) }}</span>
          <span v-if="product.compare_price" class="text-sm text-gray-400 line-through ml-2">{{ formatPrice(product.compare_price) }}</span>
        </div>
      </div>

      <p v-if="product.vendor_store" class="text-xs text-gray-500 mt-2">
        {{ product.vendor_store }}
      </p>
    </div>
  </router-link>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { wishlistService } from '@/services/endpoints'
import { useToast } from 'vue-toastification'

const props = defineProps({
  product: { type: Object, required: true }
})

const router = useRouter()
const authStore = useAuthStore()
const toast = useToast()
const isWishlisted = ref(false)

const formatPrice = (price) => {
  return new Intl.NumberFormat('es-BO', { style: 'currency', currency: 'BOB' }).format(price)
}

async function toggleWishlist() {
  if (!authStore.isAuthenticated) {
    router.push('/login')
    return
  }
  try {
    await wishlistService.toggle(props.product.id)
    isWishlisted.value = !isWishlisted.value
    toast.success(isWishlisted.value ? 'Agregado a favoritos' : 'Removido de favoritos')
  } catch (error) {
    toast.error('Error al actualizar favoritos')
  }
}
</script>
