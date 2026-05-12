<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <div class="flex justify-between items-center mb-8">
      <h1 class="text-3xl font-bold">Mis Productos</h1>
      <button @click="showCreateModal = true" class="btn-primary">
        <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
        </svg>
        Nuevo Producto
      </button>
    </div>

    <div v-if="loading" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div v-for="i in 6" :key="i" class="card p-4 animate-pulse">
        <div class="skeleton h-48 w-full mb-4"></div>
        <div class="skeleton h-4 w-3/4 mb-2"></div>
        <div class="skeleton h-4 w-1/2"></div>
      </div>
    </div>

    <div v-else-if="products.length" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div v-for="product in products" :key="product.id" class="card overflow-hidden">
        <div class="relative">
          <img :src="product.primary_image?.image || '/placeholder.png'" :alt="product.name" class="w-full h-48 object-cover" />
          <span :class="statusClass(product.status)" class="absolute top-2 right-2 badge text-xs">{{ statusLabel(product.status) }}</span>
        </div>
        <div class="p-4">
          <h3 class="font-semibold mb-2">{{ product.name }}</h3>

          <div v-if="product.status === 'pending'" class="bg-yellow-50 border border-yellow-200 rounded-lg p-3 mb-3">
            <div class="flex items-center gap-2">
              <svg class="w-5 h-5 text-yellow-600 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
              <p class="text-sm text-yellow-800">En espera de aprobación por el administrador</p>
            </div>
          </div>

          <div v-else-if="product.status === 'approved'" class="bg-green-50 border border-green-200 rounded-lg p-3 mb-3">
            <div class="flex items-center gap-2">
              <svg class="w-5 h-5 text-green-600 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
              <p class="text-sm text-green-800">Aprobado y visible en el marketplace</p>
            </div>
          </div>

          <div v-else-if="product.status === 'rejected'" class="bg-red-50 border border-red-200 rounded-lg p-3 mb-3">
            <div class="flex items-center gap-2">
              <svg class="w-5 h-5 text-red-600 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 14l2-2m0 0l2-2m-2 2l-2-2m2 2l2 2m7-2a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
              <p class="text-sm text-red-800">Rechazado - {{ product.rejection_reason || 'Contacta al administrador' }}</p>
            </div>
          </div>

          <div v-else-if="product.status === 'draft'" class="bg-gray-50 border border-gray-200 rounded-lg p-3 mb-3">
            <div class="flex items-center gap-2">
              <svg class="w-5 h-5 text-gray-600 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
              </svg>
              <p class="text-sm text-gray-800">Borrador - Completa los datos y envía para aprobación</p>
            </div>
          </div>

          <p class="text-primary-600 font-bold mb-1">{{ formatPrice(product.price) }}</p>
          <p class="text-sm text-gray-500 mb-2">Stock: {{ product.stock }} {{ product.unit }}</p>

          <div v-if="product.attributes?.length" class="flex flex-wrap gap-1 mb-3">
            <span v-for="(attr, idx) in product.attributes.slice(0, 3)" :key="idx" class="text-xs bg-primary-50 text-primary-700 px-2 py-0.5 rounded-full">
              {{ attr.name }}: {{ attr.value }}
            </span>
            <span v-if="product.attributes.length > 3" class="text-xs text-gray-400">+{{ product.attributes.length - 3 }}</span>
          </div>

          <div class="flex gap-2">
            <button @click="editProduct(product)" class="btn-secondary flex-1 text-sm">Editar</button>
            <button @click="deleteProduct(product.slug)" class="btn-danger text-sm">Eliminar</button>
          </div>
        </div>
      </div>
    </div>

    <div v-else class="text-center py-16">
      <h3 class="text-lg font-medium text-gray-900 mb-2">No tienes productos</h3>
      <p class="text-gray-500 mb-6">Crea tu primer producto para empezar a vender.</p>
      <button @click="showCreateModal = true" class="btn-primary">Crear Producto</button>
    </div>

    <!-- Modal Crear Producto -->
    <teleport to="body">
      <div v-if="showCreateModal" class="fixed inset-0 z-50 flex items-center justify-center p-4">
        <div class="absolute inset-0 bg-black/50" @click="showCreateModal = false"></div>
        <div class="relative bg-white rounded-2xl shadow-xl w-full max-w-2xl max-h-[90vh] overflow-y-auto">
          <div class="sticky top-0 bg-white border-b px-6 py-4 flex justify-between items-center">
            <h2 class="text-xl font-bold">Nuevo Producto</h2>
            <button @click="showCreateModal = false" class="text-gray-400 hover:text-gray-600">
              <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>
          </div>

          <form @submit.prevent="handleCreate" class="p-6 space-y-5">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Nombre del producto *</label>
              <input v-model="form.name" type="text" required class="input-field" placeholder="Ej: Vacuno Holstein" />
            </div>

            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Descripción *</label>
              <textarea v-model="form.description" required class="input-field" rows="3" placeholder="Describe tu producto..."></textarea>
            </div>

            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Descripción corta</label>
              <input v-model="form.short_description" type="text" class="input-field" placeholder="Resumen breve" />
            </div>

            <div class="grid grid-cols-2 gap-4">
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">Tipo *</label>
                <select v-model="form.product_type" required class="input-field">
                  <option value="">Seleccionar</option>
                  <option value="livestock">Pecuario</option>
                  <option value="agriculture">Agrícola</option>
                </select>
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">Categoría *</label>
                <select v-model="form.category" required class="input-field">
                  <option value="">Seleccionar</option>
                  <option v-for="cat in categories" :key="cat.id" :value="cat.id">{{ cat.name }}</option>
                </select>
              </div>
            </div>

            <div class="grid grid-cols-3 gap-4">
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">Precio (BOB) *</label>
                <input v-model="form.price" type="number" step="0.01" min="0" required class="input-field" placeholder="0.00" />
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">Precio comparación</label>
                <input v-model="form.compare_price" type="number" step="0.01" min="0" class="input-field" placeholder="0.00" />
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">Stock *</label>
                <input v-model="form.stock" type="number" min="0" required class="input-field" placeholder="0" />
              </div>
            </div>

            <div class="grid grid-cols-2 gap-4">
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">Unidad</label>
                <select v-model="form.unit" class="input-field">
                  <option value="unidad">Unidad</option>
                  <option value="kg">Kilogramo</option>
                  <option value="lb">Libra</option>
                  <option value="quintal">Quintal</option>
                  <option value="saco">Saco</option>
                  <option value="docena">Docena</option>
                  <option value="cabeza">Cabeza (ganado)</option>
                </select>
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">SKU</label>
                <input v-model="form.sku" type="text" class="input-field" placeholder="Opcional" />
              </div>
            </div>

            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Atributos del producto</label>
              <p class="text-xs text-gray-500 mb-3">Agrega características como raza, variedad, peso, origen, etc.</p>
              <div class="space-y-2">
                <div v-for="(attr, idx) in attributes" :key="idx" class="flex gap-2 items-center">
                  <input v-model="attr.name" type="text" class="input-field flex-1" placeholder="Nombre (ej: Raza)" />
                  <input v-model="attr.value" type="text" class="input-field flex-1" placeholder="Valor (ej: Nelore)" />
                  <button @click="removeAttribute(idx)" type="button" class="text-red-500 hover:text-red-700 p-2">
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                    </svg>
                  </button>
                </div>
              </div>
              <button @click="addAttribute" type="button" class="mt-2 text-sm text-primary-600 hover:text-primary-700 flex items-center gap-1">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
                </svg>
                Agregar atributo
              </button>
            </div>

            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Imágenes del producto</label>
              <input type="file" multiple accept="image/*" @change="handleFileSelect" class="input-field" />
              <p class="text-xs text-gray-500 mt-1">Puedes seleccionar hasta 5 imágenes</p>
              <div v-if="imagePreviews.length" class="flex gap-2 mt-3 flex-wrap">
                <div v-for="(preview, idx) in imagePreviews" :key="idx" class="relative w-20 h-20">
                  <img :src="preview" class="w-full h-full object-cover rounded-lg" />
                  <button @click="removeImage(idx)" type="button" class="absolute -top-2 -right-2 bg-red-500 text-white rounded-full w-5 h-5 flex items-center justify-center text-xs">&times;</button>
                </div>
              </div>
            </div>

            <div class="flex justify-end gap-3 pt-4 border-t">
              <button type="button" @click="showCreateModal = false" class="btn-secondary">Cancelar</button>
              <button type="submit" class="btn-primary" :disabled="creating">
                {{ creating ? 'Creando...' : 'Crear Producto' }}
              </button>
            </div>
          </form>
        </div>
      </div>
    </teleport>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useToast } from 'vue-toastification'
import { productService, categoryService } from '@/services/endpoints'

const toast = useToast()
const products = ref([])
const categories = ref([])
const loading = ref(true)
const showCreateModal = ref(false)
const creating = ref(false)
const imageFiles = ref([])
const imagePreviews = ref([])
const attributes = ref([{ name: '', value: '' }])

function addAttribute() {
  attributes.value.push({ name: '', value: '' })
}

function removeAttribute(index) {
  attributes.value.splice(index, 1)
}

const form = ref({
  name: '',
  description: '',
  short_description: '',
  product_type: '',
  category: '',
  price: '',
  compare_price: '',
  stock: '',
  unit: 'unidad',
  sku: '',
})

const formatPrice = (price) => {
  return new Intl.NumberFormat('es-BO', { style: 'currency', currency: 'BOB' }).format(price)
}

const statusLabel = (status) => {
  const labels = { draft: 'Borrador', pending: 'Pendiente', approved: 'Aprobado', rejected: 'Rechazado', inactive: 'Inactivo' }
  return labels[status] || status
}

const statusClass = (status) => {
  const classes = { draft: 'badge-warning', pending: 'badge-info', approved: 'badge-success', rejected: 'badge-danger', inactive: 'badge-warning' }
  return classes[status] || 'badge-info'
}

function handleFileSelect(event) {
  const files = Array.from(event.target.files)
  if (files.length + imageFiles.value.length > 5) {
    toast.error('Máximo 5 imágenes')
    return
  }
  files.forEach(file => {
    imageFiles.value.push(file)
    const reader = new FileReader()
    reader.onload = (e) => imagePreviews.value.push(e.target.result)
    reader.readAsDataURL(file)
  })
}

function removeImage(index) {
  imageFiles.value.splice(index, 1)
  imagePreviews.value.splice(index, 1)
}

async function handleCreate() {
  creating.value = true
  try {
    const formData = new FormData()
    Object.keys(form.value).forEach(key => {
      if (form.value[key] !== '' && form.value[key] !== null) {
        formData.append(key, form.value[key])
      }
    })
    imageFiles.value.forEach(file => {
      formData.append('uploaded_images', file)
    })

    const validAttributes = attributes.value.filter(a => a.name.trim() && a.value.trim())
    if (validAttributes.length) {
      formData.append('attributes', JSON.stringify(validAttributes))
    }

    await productService.create(formData)
    toast.success('Producto creado exitosamente')
    showCreateModal.value = false
    resetForm()

    const { data } = await productService.myProducts()
    products.value = data
  } catch (error) {
    const msg = error.response?.data
    if (typeof msg === 'object') {
      const firstKey = Object.keys(msg)[0]
      toast.error(`${firstKey}: ${msg[firstKey][0]}`)
    } else {
      toast.error('Error al crear producto')
    }
  } finally {
    creating.value = false
  }
}

function resetForm() {
  form.value = {
    name: '', description: '', short_description: '', product_type: '',
    category: '', price: '', compare_price: '', stock: '', unit: 'unidad', sku: '',
  }
  imageFiles.value = []
  imagePreviews.value = []
  attributes.value = [{ name: '', value: '' }]
}

function editProduct(product) {
  toast.info('Funcionalidad de edición en desarrollo')
}

async function deleteProduct(slug) {
  if (!confirm('¿Estás seguro de eliminar este producto?')) return
  try {
    await productService.delete(slug)
    products.value = products.value.filter(p => p.slug !== slug)
    toast.success('Producto eliminado')
  } catch (error) {
    toast.error('Error al eliminar producto')
  }
}

onMounted(async () => {
  try {
    const [productsRes, categoriesRes] = await Promise.all([
      productService.myProducts(),
      categoryService.list()
    ])
    products.value = productsRes.data
    categories.value = categoriesRes.data.results || categoriesRes.data
  } catch (error) {
    console.error('Error loading data:', error)
  } finally {
    loading.value = false
  }
})
</script>
