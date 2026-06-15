<template>
  <div>
    <section class="relative overflow-hidden">
      <div class="absolute inset-0 bg-gradient-to-br from-primary-800 via-primary-900 to-primary-950" />
      <div class="absolute inset-0 opacity-30">
        <svg class="w-full h-full" viewBox="0 0 100 100" preserveAspectRatio="none">
          <path d="M0,100 C30,80 70,90 100,70 L100,100 Z" fill="white"/>
        </svg>
      </div>
      <div class="absolute top-0 right-0 w-1/2 h-full bg-gradient-to-l from-primary-600/20 to-transparent" />

      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 md:py-32 relative">
        <div class="max-w-3xl">
          <div class="inline-flex items-center gap-2 px-4 py-2 bg-white/10 backdrop-blur-sm rounded-full text-white/90 text-sm mb-6">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 3v4M3 5h4M6 17v4m-2-2h4m5-16l2.286 6.857L21 12l-5.714 2.143L13 21l-2.286-6.857L5 12l5.714-2.143L13 3z" />
            </svg>
            Marketplace Agropecuario #1 en Bolivia
          </div>

          <h1 class="text-4xl md:text-6xl font-extrabold mb-6 leading-[1.1] text-white">
            Comercio<br/>
            <span class="text-primary-300">Agrícola</span> Simplificado
          </h1>
          <p class="text-lg md:text-xl text-primary-100 mb-10 max-w-xl leading-relaxed">
            Conectamos productores rurales con compradores en toda Bolivia. Compra y venta de productos pecuarios y agrícolas de forma segura.
          </p>
          <div class="flex flex-col sm:flex-row gap-4">
            <router-link to="/marketplace" class="btn-agro text-base px-8 py-4 shadow-lg shadow-primary-500/30">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 100 4 2 2 0 000-4z" />
              </svg>
              Explorar Productos
            </router-link>
            <router-link v-if="authStore.isAuthenticated" to="/vendor/register" class="btn-secondary bg-white/10 border-white/20 text-white hover:bg-white/20 backdrop-blur-sm text-base px-8 py-4">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
              </svg>
              Vender en AgroMarban
            </router-link>
          </div>
        </div>

        <div class="hidden lg:block absolute bottom-0 right-0 w-96 h-96 bg-gradient-to-t from-primary-600/30 to-transparent rounded-full blur-3xl" />
      </div>
    </section>

    <section class="py-20 bg-white">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="text-center mb-12">
          <h2 class="text-3xl font-bold text-neutral-900 mb-4">Explora por Categoría</h2>
          <p class="text-neutral-500 max-w-2xl mx-auto">Encuentra exactamente lo que buscas organizado por categorías</p>
        </div>

        <div class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-4">
          <router-link
            v-for="(cat, index) in categories"
            :key="cat.id"
            :to="`/category/${cat.slug}`"
            class="card p-6 text-center group hover:shadow-card-hover hover:-translate-y-1 transition-all duration-300"
            :style="{ animationDelay: `${index * 100}ms` }"
          >
            <div class="w-14 h-14 mx-auto mb-4 bg-gradient-to-br from-primary-100 to-primary-50 rounded-2xl flex items-center justify-center group-hover:scale-110 transition-transform duration-300">
              <svg class="w-7 h-7 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4" />
              </svg>
            </div>
            <h3 class="font-semibold text-neutral-900 group-hover:text-primary-700 transition-colors">{{ cat.name }}</h3>
            <p class="text-xs text-neutral-500 mt-1">{{ cat.product_count || '' }} productos</p>
          </router-link>
        </div>
      </div>
    </section>

    <section class="py-20 bg-neutral-50">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4 mb-10">
          <div>
            <h2 class="text-3xl font-bold text-neutral-900 mb-2">Productos Destacados</h2>
            <p class="text-neutral-500">Los productos más populares de nuestra plataforma</p>
          </div>
          <router-link to="/marketplace?is_featured=true" class="btn-secondary text-sm self-start sm:self-auto">
            Ver todos los productos
            <svg class="w-4 h-4 ml-1 inline" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8l4 4m0 0l-4 4m4-4H3" />
            </svg>
          </router-link>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <ProductCard v-for="product in featured" :key="product.id" :product="product" class="animate-fade-in-up" />
        </div>
      </div>
    </section>

    <section class="py-24 bg-white">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="text-center mb-16">
          <h2 class="text-3xl font-bold text-neutral-900 mb-4">¿Por qué elegir AgroMarban?</h2>
          <p class="text-neutral-500 max-w-2xl mx-auto">Todo lo que necesitas para comprar y vender productos agropecuarios de forma segura</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
          <div class="card p-8 text-center group hover:shadow-card-hover transition-all duration-300">
            <div class="w-16 h-16 mx-auto mb-6 bg-gradient-to-br from-success-100 to-success-50 rounded-2xl flex items-center justify-center group-hover:scale-110 transition-transform duration-300">
              <svg class="w-8 h-8 text-success-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z" />
              </svg>
            </div>
            <h3 class="text-xl font-semibold text-neutral-900 mb-3">Seguro y Confiable</h3>
            <p class="text-neutral-600 leading-relaxed">Transacciones protegidas con verificación de pagos y vendedores aprobados por nuestro equipo.</p>
          </div>

          <div class="card p-8 text-center group hover:shadow-card-hover transition-all duration-300">
            <div class="w-16 h-16 mx-auto mb-6 bg-gradient-to-br from-primary-100 to-primary-50 rounded-2xl flex items-center justify-center group-hover:scale-110 transition-transform duration-300">
              <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" />
              </svg>
            </div>
            <h3 class="text-xl font-semibold text-neutral-900 mb-3">Multi-Vendedor</h3>
            <p class="text-neutral-600 leading-relaxed">Amplia red de productores verificados en todo el país, variedad y competencia saudável.</p>
          </div>

          <div class="card p-8 text-center group hover:shadow-card-hover transition-all duration-300">
            <div class="w-16 h-16 mx-auto mb-6 bg-gradient-to-br from-warning-100 to-warning-50 rounded-2xl flex items-center justify-center group-hover:scale-110 transition-transform duration-300">
              <svg class="w-8 h-8 text-warning-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
              </svg>
            </div>
            <h3 class="text-xl font-semibold text-neutral-900 mb-3">Pagos QR</h3>
            <p class="text-neutral-600 leading-relaxed">Sistema de pagos QR integrado con bancos bolivianos. Rápido, sencillo y sin comisiones.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="py-20 bg-gradient-to-br from-primary-800 to-primary-900 text-white relative overflow-hidden">
      <div class="absolute inset-0 opacity-10">
        <svg class="w-full h-full" viewBox="0 0 100 100" preserveAspectRatio="none">
          <path d="M0,100 C40,60 80,80 100,50 L100,100 Z" fill="currentColor"/>
        </svg>
      </div>

      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative">
        <div class="text-center mb-12">
          <h2 class="text-3xl font-bold mb-4">Empieza hoy mismo</h2>
          <p class="text-primary-200 max-w-2xl mx-auto">Únete a miles de productores y compradores que ya están transformando el comercio agropecuario en Bolivia.</p>
        </div>

        <div class="flex flex-col sm:flex-row justify-center gap-4">
          <router-link to="/register" class="btn-agro text-base px-8 py-4 bg-white text-primary-800 hover:bg-primary-50 shadow-xl">
            Crear Cuenta Gratis
          </router-link>
          <router-link to="/marketplace" class="btn-secondary bg-white/10 border-white/20 text-white hover:bg-white/20 backdrop-blur-sm text-base px-8 py-4">
            Explorar Primero
          </router-link>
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

<style scoped>
.animate-fade-in-up {
  animation: fadeInUp 0.5s ease-out both;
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