<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <div v-if="loading" class="animate-pulse">
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <div class="skeleton h-96 rounded-xl"></div>
        <div class="space-y-4">
          <div class="skeleton h-8 w-3/4"></div>
          <div class="skeleton h-6 w-1/4"></div>
          <div class="skeleton h-24 w-full"></div>
        </div>
      </div>
    </div>

    <div v-else-if="product">
      <nav class="flex mb-6 text-sm text-gray-500">
        <router-link to="/" class="hover:text-primary-600">Inicio</router-link>
        <span class="mx-2">/</span>
        <router-link to="/marketplace" class="hover:text-primary-600">Mercado</router-link>
        <span class="mx-2">/</span>
        <span class="text-gray-900">{{ product.name }}</span>
      </nav>

      <div class="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-12">
        <div class="order-2 lg:order-1">
          <div class="bg-white rounded-xl overflow-hidden mb-4 border">
            <img
              :src="mainImage"
              :alt="product.name"
              class="w-full h-96 object-contain bg-gray-50"
              @error="handleImageError"
            />
          </div>
          <div v-if="product.images?.length > 1" class="flex gap-2 overflow-x-auto pb-2">
            <button
              v-for="img in product.images"
              :key="img.id"
              @click="selectedImage = img.image"
              class="flex-shrink-0 w-20 h-20 rounded-lg overflow-hidden border-2 transition-colors"
              :class="selectedImage === img.image ? 'border-primary-500' : 'border-gray-200'"
            >
              <img :src="img.image" :alt="img.alt_text" class="w-full h-full object-cover" @error="handleThumbError" />
            </button>
          </div>
        </div>

        <div class="order-1 lg:order-2">
          <div class="flex items-center gap-2 mb-2">
            <span class="badge badge-info">{{ product.product_type === 'livestock' ? 'Pecuario' : 'Agrícola' }}</span>
            <span v-if="product.is_featured" class="badge badge-warning">Destacado</span>
          </div>

          <h1 class="text-3xl font-bold text-gray-900 mb-2">{{ product.name }}</h1>

          <div class="flex items-center gap-4 mb-4">
            <div class="flex items-center">
              <div class="flex text-yellow-400">
                <svg v-for="i in 5" :key="i" class="w-5 h-5" :class="i <= Math.round(product.rating_average) ? 'fill-current' : 'text-gray-300'" viewBox="0 0 20 20">
                  <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
                </svg>
              </div>
              <span class="ml-2 text-sm text-gray-500">({{ product.rating_count }} reseñas)</span>
            </div>
            <span class="text-sm text-gray-500">{{ product.sales_count }} vendidos</span>
          </div>

          <div class="mb-6">
            <div class="flex items-baseline gap-3">
              <span class="text-4xl font-bold text-primary-600">{{ formatPrice(product.price) }}</span>
              <span v-if="product.compare_price" class="text-xl text-gray-400 line-through">{{ formatPrice(product.compare_price) }}</span>
              <span v-if="product.discount_percentage" class="badge badge-danger">-{{ product.discount_percentage }}%</span>
            </div>
            <p class="text-sm text-gray-500 mt-1">por {{ product.unit }}</p>
          </div>

          <div class="mb-6">
            <p class="text-gray-700">{{ product.description }}</p>
          </div>

          <div v-if="product.attributes?.length" class="mb-6">
            <h3 class="font-semibold text-gray-900 mb-3">Características</h3>
            <div class="grid grid-cols-2 gap-2">
              <div v-for="(attr, idx) in product.attributes" :key="idx" class="flex justify-between bg-gray-50 rounded-lg px-3 py-2">
                <span class="text-gray-600 text-sm">{{ attr.name }}</span>
                <span class="font-medium text-sm">{{ attr.value }}</span>
              </div>
            </div>
          </div>

          <div class="flex items-center gap-4 mb-6">
            <div class="flex items-center border border-gray-300 rounded-lg">
              <button @click="quantity > 1 && quantity--" class="px-3 py-2 text-gray-600 hover:bg-gray-100">-</button>
              <span class="px-4 py-2 border-x border-gray-300">{{ quantity }}</span>
              <button @click="quantity++" class="px-3 py-2 text-gray-600 hover:bg-gray-100">+</button>
            </div>
            <span class="text-sm text-gray-500">{{ product.stock }} disponibles</span>
          </div>

          <div class="flex gap-3 mb-8">
            <button @click="handleAddToCart" class="btn-agro flex-1 py-3" :disabled="!product.is_in_stock || addingToCart">
              <svg v-if="addingToCart" class="animate-spin w-5 h-5 mr-2" fill="none" viewBox="0 0 24 24">
                <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"></path>
              </svg>
              <svg v-else class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 100 4 2 2 0 000-4z" />
              </svg>
              {{ addingToCart ? 'Agregando...' : 'Agregar al Carrito' }}
            </button>
            <button @click="handleToggleWishlist" class="btn-secondary p-3" :disabled="togglingWishlist">
              <svg class="w-6 h-6" :class="isWishlisted ? 'text-red-500 fill-current' : 'text-gray-400'" viewBox="0 0 24 24">
                <path d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
              </svg>
            </button>
          </div>

          <div v-if="product.vendor" class="card p-4">
            <h3 class="font-semibold text-gray-900 mb-3">Información del Vendedor</h3>
            <div class="flex items-center gap-3 mb-3">
              <div class="w-12 h-12 bg-primary-100 rounded-full flex items-center justify-center">
                <span class="text-primary-700 font-medium">{{ product.vendor.name?.[0] }}</span>
              </div>
              <div>
                <p class="font-medium text-gray-900">{{ product.vendor.store_name || product.vendor.name }}</p>
                <div v-if="product.vendor.rating_average" class="flex items-center gap-1">
                  <svg class="w-4 h-4 text-yellow-400 fill-current" viewBox="0 0 20 20">
                    <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
                  </svg>
                  <span class="text-sm text-gray-500">{{ product.vendor.rating_average }}</span>
                </div>
              </div>
            </div>

            <div class="space-y-2 text-sm">
              <div v-if="product.vendor.phone" class="flex items-center gap-2 text-gray-600">
                <svg class="w-4 h-4 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z" />
                </svg>
                <span>{{ product.vendor.phone }}</span>
              </div>

              <div v-if="product.vendor.whatsapp" class="flex items-center gap-2 text-gray-600">
                <svg class="w-4 h-4 text-green-500" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/>
                </svg>
                <span>{{ product.vendor.whatsapp }}</span>
              </div>

              <div v-if="product.vendor.address" class="flex items-center gap-2 text-gray-600">
                <svg class="w-4 h-4 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                </svg>
                <span>{{ product.vendor.address }}, {{ product.vendor.city }}<span v-if="product.vendor.department">, {{ product.vendor.department }}</span></span>
              </div>
            </div>

            <button @click="contactVendor" class="btn-primary w-full mt-4">
              <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z" />
              </svg>
              Contactar Vendedor
            </button>
          </div>
        </div>
      </div>

      <section v-if="relatedProducts.length" class="mb-12">
        <h2 class="text-2xl font-bold mb-6">Productos Relacionados</h2>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <ProductCard v-for="p in relatedProducts" :key="p.id" :product="p" />
        </div>
      </section>

      <section>
        <h2 class="text-2xl font-bold mb-6">Reseñas</h2>
        <div v-if="reviews.length" class="space-y-4">
          <div v-for="review in reviews" :key="review.id" class="card p-4">
            <div class="flex items-center gap-3 mb-2">
              <div class="w-10 h-10 bg-primary-100 rounded-full flex items-center justify-center">
                <span class="text-primary-700 font-medium text-sm">{{ review.user_name?.[0] }}</span>
              </div>
              <div>
                <p class="font-medium">{{ review.user_name }}</p>
                <div class="flex text-yellow-400">
                  <svg v-for="i in 5" :key="i" class="w-4 h-4" :class="i <= review.rating ? 'fill-current' : 'text-gray-300'" viewBox="0 0 20 20">
                    <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
                  </svg>
                </div>
              </div>
            </div>
            <p class="text-gray-700">{{ review.comment }}</p>
          </div>
        </div>
        <p v-else class="text-gray-500 text-center py-8">No hay reseñas aún.</p>
      </section>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useToast } from 'vue-toastification'
import { useAuthStore } from '@/stores/auth'
import { useCartStore } from '@/stores/cart'
import { productService, reviewService, wishlistService, chatService } from '@/services/endpoints'
import ProductCard from '@/components/marketplace/ProductCard.vue'

const route = useRoute()
const router = useRouter()
const toast = useToast()
const authStore = useAuthStore()
const cartStore = useCartStore()

const product = ref(null)
const loading = ref(true)
const selectedImage = ref('')
const quantity = ref(1)
const isWishlisted = ref(false)
const relatedProducts = ref([])
const reviews = ref([])
const addingToCart = ref(false)
const togglingWishlist = ref(false)

const PLACEHOLDER = 'data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSI0MDAiIGhlaWdodD0iNDAwIiB2aWV3Qm94PSIwIDAgNDAwIDQwMCI+PHJlY3Qgd2lkdGg9IjQwMCIgaGVpZ2h0PSI0MDAiIGZpbGw9IiNmM2Y0ZjYiLz48dGV4dCB4PSIyMDAiIHk9IjIwMCIgZm9udC1mYW1pbHk9IkFyaWFsIiBmb250LXNpemU9IjI0IiBmaWxsPSIjOWNhM2FmIiB0ZXh0LWFuY2hvcj0ibWlkZGxlIiBkb21pbmFudC1iYXNlbGluZT0ibWlkZGxlIj5TaW4gaW1hZ2VuPC90ZXh0Pjwvc3ZnPg=='

const mainImage = computed(() => {
  return selectedImage.value || PLACEHOLDER
})

const formatPrice = (price) => {
  return new Intl.NumberFormat('es-BO', { style: 'currency', currency: 'BOB' }).format(price)
}

function handleImageError(e) {
  e.target.src = PLACEHOLDER
}

function handleThumbError(e) {
  e.target.src = PLACEHOLDER
}

async function handleAddToCart() {
  if (!authStore.isAuthenticated) {
    toast.warning('Necesitas iniciar sesión como comprador para agregar productos al carrito.')
    router.push({ name: 'Login', query: { redirect: route.fullPath } })
    return
  }

  addingToCart.value = true
  try {
    const result = await cartStore.addToCart(product.value.id, quantity.value)
    if (result.success) {
      toast.success('Producto agregado al carrito')
    } else {
      toast.error(result.error || 'Error al agregar al carrito')
    }
  } catch (error) {
    toast.error('Error al agregar al carrito')
  } finally {
    addingToCart.value = false
  }
}

async function handleToggleWishlist() {
  if (!authStore.isAuthenticated) {
    toast.warning('Necesitas iniciar sesión como comprador para agregar productos al carrito.')
    router.push({ name: 'Login', query: { redirect: route.fullPath } })
    return
  }

  togglingWishlist.value = true
  try {
    const { data } = await wishlistService.toggle(product.value.id)
    isWishlisted.value = data.status === 'added'
    toast.success(isWishlisted.value ? 'Agregado a favoritos' : 'Removido de favoritos')
  } catch (error) {
    console.error('Wishlist error:', error)
    toast.error('Error al actualizar favoritos')
  } finally {
    togglingWishlist.value = false
  }
}

async function contactVendor() {
  if (!authStore.isAuthenticated) {
    toast.warning('Necesitas iniciar sesión como comprador para contactar al vendedor.')
    router.push({ name: 'Login', query: { redirect: route.fullPath } })
    return
  }

  try {
    const { data } = await chatService.createConversation({
      participant_id: product.value.vendor.id,
      initial_message: `Hola, estoy interesado en tu producto: ${product.value.name}`
    })
    router.push('/chat')
    toast.success('Conversación creada')
  } catch (error) {
    console.error('Error creating conversation:', error)
    toast.error('Error al crear conversación')
  }
}

onMounted(async () => {
  try {
    const slug = route.params.slug
    const { data } = await productService.get(slug)
    product.value = data

    if (data.images?.length) {
      selectedImage.value = data.images[0].image
    }
    isWishlisted.value = data.is_wishlisted || false

    try {
      const relatedRes = await productService.related(slug)
      relatedProducts.value = relatedRes.data || relatedRes
    } catch (e) {}

    try {
      const reviewRes = await reviewService.list({ product_id: data.id })
      reviews.value = reviewRes.data?.results || reviewRes.results || []
    } catch (e) {}
  } catch (error) {
    console.error('Error loading product:', error)
    toast.error('Error al cargar el producto')
  } finally {
    loading.value = false
  }
})
</script>
