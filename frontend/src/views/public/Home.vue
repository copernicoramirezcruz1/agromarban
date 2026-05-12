<template>
  <div>
    <section class="relative bg-gradient-to-br from-primary-700 via-primary-800 to-agro-900 text-white overflow-hidden">
      <div class="absolute inset-0 opacity-10">
        <svg class="w-full h-full" viewBox="0 0 100 100" preserveAspectRatio="none">
          <path d="M0,100 C30,80 70,90 100,70 L100,100 Z" fill="currentColor"/>
        </svg>
      </div>
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 md:py-32 relative">
        <div class="max-w-3xl">
          <h1 class="text-4xl md:text-6xl font-extrabold mb-6 leading-tight">
            Mercado<br/>
            <span class="text-primary-300">Agropecuario</span>
          </h1>
          <p class="text-xl md:text-2xl text-primary-100 mb-8">
            Conectamos productores rurales con compradores. Compra y venta de productos pecuarios y agrícolas en toda Bolivia.
          </p>
          <div class="flex flex-col sm:flex-row gap-4">
            <router-link to="/marketplace" class="btn-agro text-lg px-8 py-4">
              Explorar Productos
            </router-link>
            <router-link v-if="authStore.isAuthenticated" to="/vendor/register" class="inline-flex items-center justify-center px-8 py-4 bg-white/10 text-white font-semibold rounded-lg hover:bg-white/20 transition-all border border-white/20">
              Vender en AgroMarban
            </router-link>
          </div>
        </div>
      </div>
    </section>

    <section class="py-16 bg-white">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h2 class="text-3xl font-bold text-center mb-12">Categorías</h2>
        <div class="grid grid-cols-2 md:grid-cols-4 gap-6">
          <router-link
            v-for="cat in categories"
            :key="cat.id"
            :to="`/category/${cat.slug}`"
            class="card p-6 text-center hover:scale-105 transition-transform"
          >
            <div class="w-16 h-16 mx-auto mb-4 bg-primary-100 rounded-full flex items-center justify-center">
              <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4" />
              </svg>
            </div>
            <h3 class="font-semibold text-gray-900">{{ cat.name }}</h3>
          </router-link>
        </div>
      </div>
    </section>

    <section class="py-16 bg-gray-50">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between items-center mb-8">
          <h2 class="text-3xl font-bold">Productos Destacados</h2>
          <router-link to="/marketplace?is_featured=true" class="text-primary-600 hover:text-primary-700 font-medium">
            Ver todos →
          </router-link>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <ProductCard v-for="product in featured" :key="product.id" :product="product" />
        </div>
      </div>
    </section>

    <section class="py-16 bg-white">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h2 class="text-3xl font-bold text-center mb-12">¿Por qué AgroMarban?</h2>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
          <div class="text-center p-6">
            <div class="w-16 h-16 mx-auto mb-4 bg-primary-100 rounded-full flex items-center justify-center">
              <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z" />
              </svg>
            </div>
            <h3 class="text-xl font-semibold mb-2">Seguro y Confiable</h3>
            <p class="text-gray-600">Transacciones seguras con verificación de pagos y vendedores aprobados.</p>
          </div>
          <div class="text-center p-6">
            <div class="w-16 h-16 mx-auto mb-4 bg-primary-100 rounded-full flex items-center justify-center">
              <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" />
              </svg>
            </div>
            <h3 class="text-xl font-semibold mb-2">Multi-Vendedor</h3>
            <p class="text-gray-600">Amplia red de productores verificados en todo el país.</p>
          </div>
          <div class="text-center p-6">
            <div class="w-16 h-16 mx-auto mb-4 bg-primary-100 rounded-full flex items-center justify-center">
              <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 10h18M7 15h1m4 0h1m-7 4h12a3 3 0 003-3V8a3 3 0 00-3-3H6a3 3 0 00-3 3v8a3 3 0 003 3z" />
              </svg>
            </div>
            <h3 class="text-xl font-semibold mb-2">Pagos QR</h3>
            <p class="text-gray-600">Sistema de pagos QR integrado para Bolivia. Rápido y sencillo.</p>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useProductStore } from '@/stores/products'
import { useAuthStore } from '@/stores/auth'
import ProductCard from '@/components/marketplace/ProductCard.vue'

const productStore = useProductStore()
const authStore = useAuthStore()
const categories = ref([])
const featured = ref([])

onMounted(async () => {
  await productStore.fetchCategories()
  await productStore.fetchFeatured()
  categories.value = productStore.categories.slice(0, 8)
  featured.value = productStore.featuredProducts.slice(0, 8)
})
</script>
