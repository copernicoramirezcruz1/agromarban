<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <div class="flex justify-between items-center mb-8">
      <div>
        <h1 class="text-3xl font-bold text-neutral-900">Mis Productos</h1>
        <p class="text-neutral-500 mt-1">{{ products.length }} productos</p>
      </div>
      <button @click="openCreateModal" class="btn-primary">
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
        </svg>
        Nuevo Producto
      </button>
    </div>

    <div v-if="loading" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div v-for="i in 6" :key="i" class="card p-4 animate-pulse">
        <div class="skeleton h-48 w-full mb-4 rounded-xl"></div>
        <div class="skeleton h-4 w-3/4 mb-2 rounded"></div>
        <div class="skeleton h-4 w-1/2 rounded"></div>
      </div>
    </div>

    <div v-else-if="products.length" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div v-for="product in products" :key="product.id" class="card overflow-hidden group">
        <div class="relative aspect-video">
          <img :src="product.primary_image?.image || '/placeholder.png'" :alt="product.name" class="w-full h-full object-cover" />
          <span :class="statusClass(product.status)" class="absolute top-3 right-3 badge text-xs">{{ statusLabel(product.status) }}</span>
        </div>
        <div class="p-5">
          <h3 class="font-semibold text-neutral-900 mb-2 line-clamp-1">{{ product.name }}</h3>

          <div v-if="product.status === 'pending'" class="bg-warning-50 border border-warning-100 rounded-xl p-3 mb-4">
            <div class="flex items-center gap-2">
              <svg class="w-5 h-5 text-warning-600 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
              <p class="text-sm text-warning-800">En espera de aprobación</p>
            </div>
          </div>

          <div v-else-if="product.status === 'approved'" class="bg-success-50 border border-success-100 rounded-xl p-3 mb-4">
            <div class="flex items-center gap-2">
              <svg class="w-5 h-5 text-success-600 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
              <p class="text-sm text-success-800">Visible en el marketplace</p>
            </div>
          </div>

          <div v-else-if="product.status === 'rejected'" class="bg-danger-50 border border-danger-100 rounded-xl p-3 mb-4">
            <div class="flex items-center gap-2">
              <svg class="w-5 h-5 text-danger-600 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 14l2-2m0 0l2-2m-2 2l-2-2m2 2l2 2m7-2a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
              <p class="text-sm text-danger-800">{{ product.rejection_reason || 'Rechazado' }}</p>
            </div>
          </div>

          <div v-else-if="product.status === 'draft'" class="bg-neutral-50 border border-neutral-200 rounded-xl p-3 mb-4">
            <div class="flex items-center gap-2">
              <svg class="w-5 h-5 text-neutral-600 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
              </svg>
              <p class="text-sm text-neutral-700">Borrador - Completa y envía</p>
            </div>
          </div>

          <div class="flex items-baseline gap-2 mb-2">
            <span class="text-xl font-bold text-neutral-900">{{ formatPrice(product.price) }}</span>
            <span v-if="product.compare_price" class="text-sm text-neutral-400 line-through">{{ formatPrice(product.compare_price) }}</span>
          </div>
          <p class="text-sm text-neutral-500 mb-3">Stock: {{ product.stock }} {{ product.unit }}</p>

          <div v-if="product.attributes?.length" class="flex flex-wrap gap-1.5 mb-4">
            <span v-for="(attr, idx) in product.attributes.slice(0, 3)" :key="idx" class="text-xs bg-primary-50 text-primary-700 px-2 py-1 rounded-lg">
              {{ attr.name }}: {{ attr.value }}
            </span>
            <span v-if="product.attributes.length > 3" class="text-xs text-neutral-400">+{{ product.attributes.length - 3 }}</span>
          </div>

          <div class="flex gap-2 pt-3 border-t border-neutral-100">
            <button @click="openEditModal(product)" class="btn-secondary flex-1 text-sm">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
              </svg>
              Editar
            </button>
            <button @click="deleteProduct(product.slug)" class="btn-danger text-sm px-3">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
              </svg>
            </button>
          </div>
        </div>
      </div>
    </div>

    <div v-else class="empty-state">
      <div class="w-24 h-24 mx-auto mb-6 bg-gradient-to-br from-neutral-100 to-neutral-50 rounded-3xl flex items-center justify-center">
        <svg class="w-12 h-12 text-neutral-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4" />
        </svg>
      </div>
      <h3 class="empty-state-title">No tienes productos</h3>
      <p class="empty-state-description">Crea tu primer producto para empezar a vender en el marketplace.</p>
      <button @click="openCreateModal" class="btn-primary">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
        </svg>
        Crear Producto
      </button>
    </div>

    <!-- Modal Crear/Editar Producto -->
    <teleport to="body">
      <div v-if="showModal" class="fixed inset-0 z-50 flex items-center justify-center p-4">
        <div class="absolute inset-0 bg-neutral-900/50 backdrop-blur-sm" @click="closeModal"></div>
        <div class="relative bg-white rounded-2xl shadow-elevated w-full max-w-2xl max-h-[90vh] overflow-y-auto animate-scale-in">
          <div class="sticky top-0 bg-white border-b border-neutral-100 px-6 py-4 flex justify-between items-center z-10">
            <h2 class="text-xl font-bold text-neutral-900">{{ isEditing ? 'Editar Producto' : 'Nuevo Producto' }}</h2>
            <button @click="closeModal" class="w-10 h-10 rounded-xl hover:bg-neutral-100 flex items-center justify-center text-neutral-400 hover:text-neutral-600 transition-colors">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>
          </div>

          <form @submit.prevent="handleSubmit" class="p-6 space-y-6">
            <div>
              <label class="input-label">Nombre del producto *</label>
              <input v-model="form.name" type="text" required class="input-field" placeholder="Ej: Vacuno Holstein" />
            </div>

            <div>
              <label class="input-label">Descripción *</label>
              <textarea v-model="form.description" required class="input-field resize-none" rows="3" placeholder="Describe tu producto en detalle..."></textarea>
            </div>

            <div>
              <label class="input-label">Descripción corta</label>
              <input v-model="form.short_description" type="text" class="input-field" placeholder="Resumen breve para tarjetas" />
            </div>

            <div class="grid grid-cols-2 gap-4">
              <div>
                <label class="input-label">Tipo *</label>
                <select v-model="form.product_type" required class="input-field">
                  <option value="">Seleccionar tipo</option>
                  <option value="livestock">Pecuario</option>
                  <option value="agriculture">Agrícola</option>
                </select>
              </div>
              <div>
                <label class="input-label">Categoría *</label>
                <select v-model="form.category" required class="input-field">
                  <option value="">Seleccionar categoría</option>
                  <option v-for="cat in categories" :key="cat.id" :value="cat.id">{{ cat.name }}</option>
                </select>
              </div>
            </div>

            <div class="grid grid-cols-3 gap-4">
              <div>
                <label class="input-label">Precio (BOB) *</label>
                <input v-model="form.price" type="number" step="0.01" min="0" required class="input-field" placeholder="0.00" />
              </div>
              <div>
                <label class="input-label">Precio anterior</label>
                <input v-model="form.compare_price" type="number" step="0.01" min="0" class="input-field" placeholder="0.00" />
              </div>
              <div>
                <label class="input-label">Stock *</label>
                <input v-model="form.stock" type="number" min="0" required class="input-field" placeholder="0" />
              </div>
            </div>

            <div class="grid grid-cols-2 gap-4">
              <div>
                <label class="input-label">Unidad</label>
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
                <label class="input-label">SKU</label>
                <input v-model="form.sku" type="text" class="input-field" placeholder="Código interno (opcional)" />
              </div>
            </div>

            <div>
              <label class="input-label">Atributos del producto</label>
              <p class="text-xs text-neutral-500 mb-3">Agrega características como raza, variedad, peso, origen, etc.</p>
              <div class="space-y-2">
                <div v-for="(attr, idx) in attributes" :key="idx" class="flex gap-2 items-center">
                  <input v-model="attr.name" type="text" class="input-field flex-1" placeholder="Nombre (ej: Raza)" />
                  <input v-model="attr.value" type="text" class="input-field flex-1" placeholder="Valor (ej: Nelore)" />
                  <button @click="removeAttribute(idx)" type="button" class="w-10 h-10 rounded-xl text-danger-500 hover:bg-danger-50 flex items-center justify-center transition-colors">
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                    </svg>
                  </button>
                </div>
              </div>
              <button @click="addAttribute" type="button" class="mt-3 text-sm text-primary-600 hover:text-primary-700 font-medium flex items-center gap-1">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
                </svg>
                Agregar atributo
              </button>
            </div>

            <div>
              <label class="input-label">{{ isEditing ? 'Agregar más imágenes' : 'Imágenes del producto' }}</label>
              <p class="text-xs text-neutral-500 mb-3">{{ isEditing ? 'Selecciona nuevas imágenes para agregar' : 'Puedes seleccionar hasta 5 imágenes' }}</p>
              <input type="file" multiple accept="image/*" @change="handleFileSelect" class="input-field" />
              <div v-if="imagePreviews.length" class="flex gap-2 mt-3 flex-wrap">
                <div v-for="(preview, idx) in imagePreviews" :key="idx" class="relative w-20 h-20">
                  <img :src="preview" class="w-full h-full object-cover rounded-xl" />
                  <button @click="removeImage(idx)" type="button" class="absolute -top-2 -right-2 bg-danger-500 text-white rounded-full w-6 h-6 flex items-center justify-center text-sm hover:bg-danger-600 transition-colors">&times;</button>
                </div>
              </div>
            </div>

            <div class="flex justify-end gap-3 pt-4 border-t border-neutral-100">
              <button type="button" @click="closeModal" class="btn-secondary">Cancelar</button>
              <button type="submit" class="btn-primary" :disabled="submitting">
                <svg v-if="submitting" class="animate-spin -ml-1 mr-2 h-4 w-4" fill="none" viewBox="0 0 24 24">
                  <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                  <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg>
                {{ isEditing ? 'Guardar Cambios' : 'Crear Producto' }}
              </button>
            </div>
          </form>
        </div>
      </div>
    </teleport>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useToast } from 'vue-toastification'
import { productService, categoryService } from '@/services/endpoints'

const toast = useToast()
const products = ref([])
const categories = ref([])
const loading = ref(true)
const showModal = ref(false)
const isEditing = ref(false)
const submitting = ref(false)
const imageFiles = ref([])
const imagePreviews = ref([])
const attributes = ref([{ name: '', value: '' }])
const editingProduct = ref(null)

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

function addAttribute() {
  attributes.value.push({ name: '', value: '' })
}

function removeAttribute(index) {
  attributes.value.splice(index, 1)
}

function handleFileSelect(event) {
  const files = Array.from(event.target.files)
  const maxImages = isEditing.value ? 5 : 5
  if (files.length + imageFiles.value.length > maxImages) {
    toast.error(`Máximo ${maxImages} imágenes`)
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

function openCreateModal() {
  isEditing.value = false
  editingProduct.value = null
  resetForm()
  showModal.value = true
}

function openEditModal(product) {
  isEditing.value = true
  editingProduct.value = product

  form.value = {
    name: product.name || '',
    description: product.description || '',
    short_description: product.short_description || '',
    product_type: product.product_type || '',
    category: product.category?.id || product.category || '',
    price: product.price || '',
    compare_price: product.compare_price || '',
    stock: product.stock || '',
    unit: product.unit || 'unidad',
    sku: product.sku || '',
  }

  attributes.value = product.attributes?.length
    ? product.attributes.map(a => ({ name: a.name, value: a.value }))
    : [{ name: '', value: '' }]

  imageFiles.value = []
  imagePreviews.value = product.images?.map(img => img.image) || []
  if (product.primary_image?.image) {
    imagePreviews.value = [product.primary_image.image, ...imagePreviews.value.filter(p => p !== product.primary_image.image)]
  }

  showModal.value = true
}

function closeModal() {
  showModal.value = false
  isEditing.value = false
  editingProduct.value = null
  resetForm()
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

async function handleSubmit() {
  submitting.value = true
  try {
    const formData = new FormData()
    Object.keys(form.value).forEach(key => {
      if (form.value[key] !== '' && form.value[key] !== null && form.value[key] !== undefined) {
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

    if (isEditing.value) {
      await productService.update(editingProduct.value.slug, formData)
      toast.success('Producto actualizado exitosamente')
    } else {
      await productService.create(formData)
      toast.success('Producto creado exitosamente')
    }

    closeModal()
    await loadProducts()
  } catch (error) {
    const msg = error.response?.data
    if (typeof msg === 'object' && msg !== null) {
      const firstKey = Object.keys(msg)[0]
      toast.error(`${firstKey}: ${Array.isArray(msg[firstKey]) ? msg[firstKey][0] : msg[firstKey]}`)
    } else {
      toast.error(`Error al ${isEditing.value ? 'actualizar' : 'crear'} producto`)
    }
  } finally {
    submitting.value = false
  }
}

async function deleteProduct(slug) {
  if (!confirm('¿Estás seguro de eliminar este producto? Esta acción no se puede deshacer.')) return
  try {
    await productService.delete(slug)
    products.value = products.value.filter(p => p.slug !== slug)
    toast.success('Producto eliminado')
  } catch (error) {
    toast.error('Error al eliminar producto')
  }
}

async function loadProducts() {
  const { data } = await productService.myProducts()
  products.value = data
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