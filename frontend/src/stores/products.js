import { defineStore } from 'pinia'
import { ref } from 'vue'
import { productService, categoryService } from '@/services/endpoints'

export const useProductStore = defineStore('products', () => {
  const products = ref([])
  const featuredProducts = ref([])
  const categories = ref([])
  const currentProduct = ref(null)
  const loading = ref(false)
  const totalPages = ref(1)
  const currentPage = ref(1)

  async function fetchProducts(params = {}) {
    loading.value = true
    try {
      const { data } = await productService.list(params)
      products.value = data.results || data
      totalPages.value = Math.ceil((data.count || data.length) / 20)
    } catch (error) {
      console.error('Error fetching products:', error)
    } finally {
      loading.value = false
    }
  }

  async function fetchFeatured() {
    try {
      const { data } = await productService.featured()
      featuredProducts.value = data
    } catch (error) {
      console.error('Error fetching featured:', error)
    }
  }

  async function fetchCategories() {
    try {
      const { data } = await categoryService.list()
      categories.value = data.results || data
    } catch (error) {
      console.error('Error fetching categories:', error)
    }
  }

  async function fetchProduct(slug) {
    loading.value = true
    try {
      const { data } = await productService.get(slug)
      currentProduct.value = data
      return data
    } catch (error) {
      console.error('Error fetching product:', error)
      return null
    } finally {
      loading.value = false
    }
  }

  return {
    products,
    featuredProducts,
    categories,
    currentProduct,
    loading,
    totalPages,
    currentPage,
    fetchProducts,
    fetchFeatured,
    fetchCategories,
    fetchProduct,
  }
})
