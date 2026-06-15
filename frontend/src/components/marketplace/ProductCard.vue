<template>
  <router-link :to="`/product/${product.slug}`" class="group card overflow-hidden flex flex-col">
    <div class="relative aspect-square bg-neutral-100 overflow-hidden">
      <img
        :src="product.primary_image?.image || '/placeholder.png'"
        :alt="product.name"
        class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
      />
      <div class="absolute inset-0 bg-gradient-to-t from-neutral-900/20 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300" />

      <div class="absolute top-3 left-3 flex flex-col gap-2">
        <span v-if="product.discount_percentage" class="badge-danger">
          -{{ product.discount_percentage }}%
        </span>
        <span v-if="product.is_featured" class="badge-warning">
          <svg class="w-3 h-3 mr-1 inline" fill="currentColor" viewBox="0 0 20 20">
            <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
          </svg>
          Destacado
        </span>
      </div>

      <button
        @click.prevent="toggleWishlist"
        class="absolute top-3 right-3 w-10 h-10 bg-white/90 backdrop-blur-sm rounded-xl shadow-lg flex items-center justify-center hover:bg-white hover:scale-110 transition-all duration-200 opacity-0 group-hover:opacity-100"
        :class="{ 'opacity-100': isWishlisted }"
      >
        <svg class="w-5 h-5 transition-colors" :class="isWishlisted ? 'text-danger-500 fill-current' : 'text-neutral-400'" viewBox="0 0 24 24">
          <path d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
        </svg>
      </button>
    </div>

    <div class="p-4 flex flex-col flex-1">
      <div class="flex items-center gap-2 mb-2">
        <span class="badge-neutral text-xs">
          {{ product.product_type === 'livestock' ? 'Pecuario' : 'Agrícola' }}
        </span>
      </div>

      <h3 class="font-semibold text-neutral-900 mb-1 line-clamp-2 group-hover:text-primary-700 transition-colors text-sm leading-tight">
        {{ product.name }}
      </h3>

      <p v-if="product.short_description" class="text-xs text-neutral-500 mb-3 line-clamp-1">
        {{ product.short_description }}
      </p>

      <div v-if="product.attributes?.length" class="flex flex-wrap gap-1 mb-3">
        <span v-for="(attr, idx) in product.attributes.slice(0, 2)" :key="idx" class="text-[10px] bg-primary-50 text-primary-700 px-2 py-0.5 rounded-md">
          {{ attr.name }}: {{ attr.value }}
        </span>
        <span v-if="product.attributes.length > 2" class="text-[10px] text-neutral-400">+{{ product.attributes.length - 2 }}</span>
      </div>

      <div class="flex items-center gap-1.5 mb-3">
        <div class="flex text-warning-400">
          <svg v-for="i in 5" :key="i" class="w-3 h-3" :class="i <= Math.round(product.rating_average) ? 'fill-current' : 'text-neutral-300'" viewBox="0 0 20 20">
            <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
          </svg>
        </div>
        <span class="text-xs text-neutral-500">({{ product.rating_count || 0 }})</span>
      </div>

      <div class="mt-auto">
        <div class="flex items-center justify-between">
          <div>
            <span class="text-lg font-bold text-neutral-900">{{ formatPrice(product.price) }}</span>
            <span v-if="product.compare_price" class="text-sm text-neutral-400 line-through ml-2">{{ formatPrice(product.compare_price) }}</span>
          </div>
        </div>

        <p v-if="product.vendor_store" class="text-xs text-neutral-500 mt-1 flex items-center gap-1">
          <svg class="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
          </svg>
          {{ product.vendor_store }}
        </p>
      </div>
    </div>

    <div class="px-4 pb-4">
      <button class="w-full btn-secondary text-sm py-2.5 group-hover:bg-primary-50 group-hover:border-primary-200 group-hover:text-primary-700 transition-colors">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 100 4 2 2 0 000-4z" />
        </svg>
        Ver Detalles
      </button>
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