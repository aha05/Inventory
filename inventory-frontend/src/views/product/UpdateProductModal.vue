<template>
  <div
    v-if="isOpen"
    class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black bg-opacity-25 backdrop-blur-sm transition"
    @click.self="close"
  >
    <div class="bg-white rounded-lg shadow-xl w-full max-w-2xl max-h-[90vh] overflow-y-auto">
      <!-- Header -->
      <div class="flex items-center justify-between p-6 pb-0 border-gray-200">
        <h2 class="text-xl font-semibold text-gray-900">Update Product</h2>
        <button @click="close" class="text-gray-500 hover:text-gray-800 focus:outline-none">
          <XIcon class="w-4 h-4" />
        </button>
      </div>

      <!-- Form -->
      <form ref="formEl" @submit.prevent="submit" class="p-6">
        <div class="space-y-6">
          <!-- Product name & SKU -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <Input v-model="form.id" id="id" type="hidden" />
            <div>
              <Label forId="name" mainText="Product Name" noteText="*" />
              <Input
                v-model="form.name"
                id="name"
                placeholder="Enter product name"
                :class="[
                  errors.name &&
                    'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                ]"
              />
              <p v-if="errors.name" class="text-red-600 text-sm mt-1">
                {{ errors.name }}
              </p>
            </div>
            <div>
              <Label forId="sku" mainText="SKU" noteText="*" />
              <Input
                v-model="form.sku"
                id="sku"
                placeholder="Enter SKU"
                :class="[
                  errors.sku &&
                    'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                ]"
              />
              <p v-if="errors.sku" class="text-red-600 text-sm mt-1">
                {{ errors.sku }}
              </p>
            </div>
          </div>

          <!-- Slug name & Brand -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <Label forId="slug" mainText="Slug" noteText="*" />
              <Input
                v-model="form.slug"
                id="slug"
                placeholder="Enter Slug"
                :class="[
                  errors.slug &&
                    'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                ]"
              />
              <p v-if="errors.slug" class="text-red-600 text-sm mt-1">
                {{ errors.slug }}
              </p>
            </div>
            <div>
              <Label forId="brand" mainText="Brand" noteText="*" />
              <select
                v-model="form.brand"
                id="brand"
                class="w-full px-3 py-2 border text-sm border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-300 focus:border-blue-500 transition"
                :class="[
                  errors.brand &&
                    'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                ]"
              >
                <option value="">Select Brand</option>
                <option v-for="brand in brands" :key="brand.id" :value="brand.id">
                  {{ brand.name }}
                </option>
              </select>
              <p v-if="errors.brand" class="text-red-600 text-sm mt-1">
                {{ errors.brand }}
              </p>
            </div>
          </div>

          <!-- Category & Purchase -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <Label forId="category" mainText="Category" noteText="*" />
              <select
                v-model="form.category"
                id="category"
                class="w-full px-3 py-2 border text-sm border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-300 focus:border-blue-500 transition"
                :class="[
                  errors.category &&
                    'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                ]"
              >
                <option value="">Select category</option>
                <option v-for="category in categories" :key="category.id" :value="category.id">
                  {{ category.name }}
                </option>
              </select>
              <p v-if="errors.category" class="text-red-600 text-sm mt-1">
                {{ errors.category }}
              </p>
            </div>
            <div>
              <Label forId="purchasePrice" mainText="Purchase Price" noteText="*" />
              <div class="relative">
                <span class="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-500"
                  >$</span
                >
                <Input
                  v-model="form.cost_price"
                  id="purchasePrice"
                  type="number"
                  min="0"
                  step="0.01"
                  placeholder="0.00"
                  class="pl-6"
                  :class="[
                    errors.cost_price &&
                      'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                  ]"
                />
              </div>
              <p v-if="errors.cost_price" class="text-red-600 text-sm mt-1">
                {{ errors.cost_price }}
              </p>
            </div>
          </div>

          <!-- Purchase & Unit of Measure -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <Label forId="sellingPrice" mainText="Selling Price" noteText="*" />
              <div class="relative">
                <span class="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-500"
                  >$</span
                >
                <Input
                  v-model="form.price"
                  id="sellingPrice"
                  type="number"
                  min="0"
                  step="0.01"
                  placeholder="0.00"
                  class="pl-6"
                  :class="[
                    errors.price &&
                      'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                  ]"
                />
              </div>
              <p v-if="errors.price" class="text-red-600 text-sm mt-1">
                {{ errors.price }}
              </p>
            </div>
            <div>
              <Label forId="unitOfMeasure" mainText="Unit of Measure" noteText="*" />
              <select
                v-model="form.unit_of_measure"
                id="unitOfMeasure"
                class="w-full px-2 py-2 border border-gray-300 text-sm rounded-md focus:outline-none focus:ring-2 focus:ring-blue-300 focus:border-blue-500 transition"
                :class="[
                  errors.unit_of_measure &&
                    'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                ]"
              >
                <option value="">Select Unit of Measure</option>
                <option
                  v-for="unitOfMeasure in unitOfMeasures"
                  :key="unitOfMeasure.id"
                  :value="unitOfMeasure.id"
                >
                  {{ unitOfMeasure.name }}
                </option>
              </select>
              <p v-if="errors.unit_of_measure" class="text-red-600 text-sm mt-1">
                {{ errors.unit_of_measure }}
              </p>
            </div>
          </div>
          <Checkbox
            id="trackInventory1"
            v-model="form.track_inventory"
            label="Track Inventory"
            checked-bg="green-600"
            checked-border="green-600"
          />

          <!-- Is Active -->
          <div class="flex items-center space-x-3 mb-4">
            <div class="relative">
              <input
                id="isActive"
                type="checkbox"
                v-model="form.is_active"
                class="w-4 h-4 rounded border-1 border-gray-300 bg-white appearance-none checked:bg-blue-600 checked:border-blue-600 cursor-pointer"
              />
              <!-- Checkmark -->
              <svg
                v-if="form.is_active"
                class="absolute top-0.5 left-0.5 w-3 h-4 text-white pointer-events-none"
                fill="none"
                stroke="currentColor"
                stroke-width="2"
                viewBox="0 0 24 24"
              >
                <path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7" />
              </svg>
            </div>
            <label
              for="isActive"
              class="text-sm font-medium text-gray-700 cursor-pointer select-none"
            >
              Is Active
            </label>
          </div>

          <!-- Track Inventory -->
          <div class="flex items-center space-x-3">
            <div class="relative">
              <input
                id="trackInventory"
                type="checkbox"
                v-model="form.track_inventory"
                class="w-4 h-4 rounded border-1 border-gray-300 bg-white appearance-none checked:bg-green-600 checked:border-green-600 cursor-pointer"
              />
              <!-- Checkmark -->
              <svg
                v-if="form.track_inventory"
                class="absolute top-0.5 left-0.5 w-3 h-4 text-white pointer-events-none"
                fill="none"
                stroke="currentColor"
                stroke-width="2"
                viewBox="0 0 24 24"
              >
                <path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7" />
              </svg>
            </div>
            <label
              for="trackInventory"
              class="text-sm font-medium text-gray-800 cursor-pointer select-none"
            >
              Track Inventory
            </label>
          </div>

          <!-- Description -->
          <div>
            <Label forId="description" mainText="Description" />
            <TextArea
              v-model="form.description"
              id="description"
              rows="4"
              placeholder="Enter product description (optional)"
              :class="[
                errors.description &&
                  'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
              ]"
            />
            <p v-if="errors.description" class="text-red-600 text-sm mt-1">
              {{ errors.description }}
            </p>
          </div>
        </div>

        <!-- Buttons -->
        <div class="flex justify-end space-x-3 mt-8 border-gray-200">
          <button
            type="button"
            @click="close"
            class="px-4 py-2 text-sm font-medium text-gray-700 bg-white border border-gray-300 rounded-md hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-gray-500 transition-colors"
          >
            Cancel
          </button>
          <button
            type="submit"
            class="px-4 py-2 text-sm font-medium text-white bg-blue-600 border border-transparent rounded-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 transition-colors"
          >
            Save
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { watch, nextTick, ref, reactive } from 'vue'
import { XIcon } from 'lucide-vue-next'
import { Input, Label, TextArea } from '@/components/ui'
import { CategoryAPI, BrandAPI, UnitOfMeasureAPI } from '@/services/api.js'

// Props
const props = defineProps({
  isOpen: { type: Boolean, required: true },
  product: Object,
  backendErrors: { type: Object, default: () => ({}) },
})

const errors = reactive({})

const clearErrors = () => {
  for (const key in errors) {
    delete errors[key]
  }
}
// Watch incoming errors from backend
const formEl = ref(null)

watch(
  () => props.backendErrors,
  async (newErrors) => {
    clearErrors()
    if (newErrors) {
      for (const key in newErrors) {
        errors[key] = newErrors[key][0] || 'Invalid input'
      }

      await nextTick()

      // Scroll to the first errored input
      const firstErrorKey = Object.keys(newErrors)[0]
      if (firstErrorKey) {
        const el = formEl.value?.querySelector(`#${firstErrorKey}`)
        if (el) {
          el.scrollIntoView({ behavior: 'smooth', block: 'center' })
          el.focus()
        }
      }
    } else {
      resetForm()
    }
  },
)

const categories = ref([])
const unitOfMeasures = ref([])
const brands = ref([])
const fetchData = async () => {
  // Fetch Categories
  const categoryRes = await CategoryAPI.list()
  categories.value = categoryRes.data.results

  // Fetch Unit of Measure
  const unitOfMeasureRes = await UnitOfMeasureAPI.list()
  unitOfMeasures.value = unitOfMeasureRes.data.results
  console.log(unitOfMeasureRes)

  // Fetch Brand
  const brandRes = await BrandAPI.list()
  brands.value = brandRes.data.results
  console.log(brandRes)
}
fetchData()

// Emits
const emit = defineEmits(['close', 'save'])

// Form data
const form = reactive({
  id: null,
  name: '',
  sku: '',
  slug: '',
  category: '',
  brand: '',
  cost_price: '',
  price: '',
  is_active: false,
  unit_of_measure: '',
  track_inventory: false,
  description: '',
})

const close = () => {
  emit('close')
}

const submit = () => {
  clearErrors()
  emit('save', { ...form })
}

const resetForm = () => {
  Object.keys(form).forEach((key) => (form[key] = ''))
}

watch(
  () => props.product,
  (p) => {
    if (!form) return

    if (p) {
      Object.assign(form, {
        id: p.id ?? null,
        name: p.name ?? '',
        sku: p.sku ?? '',
        slug: p.slug ?? '',
        category: p.category.id ?? '',
        brand: p.brand ?? '',
        cost_price: p.cost_price ?? '',
        price: p.price ?? '',
        is_active: p.is_active ?? false,
        unit_of_measure: p.unit_of_measure ?? '',
        track_inventory: p.track_inventory ?? false,
        description: p.description ?? '',
      })
    } else {
      resetForm()
    }
  },
  { immediate: true },
)
</script>
