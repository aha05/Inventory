<template>
  <div
    v-if="isOpen"
    class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black bg-opacity-25 backdrop-blur-sm transition"
    @click.self="close"
  >
    <div
      class="bg-white rounded-lg shadow-xl w-full max-w-2xl max-h-[90vh] overflow-y-auto relative"
    >
      <!-- Header -->
      <div class="flex items-center justify-between p-6 pb-0 border-gray-200">
        <h2 class="text-xl font-semibold text-gray-900">Update Purchase Item</h2>
        <button @click="close" class="text-gray-500 hover:text-gray-800 focus:outline-none">
          <XIcon class="w-4 h-4" />
        </button>
      </div>

      <!-- Form -->
      <form ref="formEl" @submit.prevent="submit" class="p-6">
        <div class="space-y-6">
          <!-- Global error -->
          <div
            v-if="errors.error"
            class="flex items-center bg-red-100 border p-2 rounded ring-1 ring-red-100 border-red-300 transition"
          >
            <AlertCircle class="w-5 h-5 text-red-600 mr-2" />
            <p class="text-red-700 text-sm">
              {{ errors.error }}
            </p>
          </div>

          <Input v-model="form.id" id="id" type="hidden" />

          <!-- Purchase order + Product -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
            <!-- Purchase Order -->
            <div>
              <Label forId="purchase_order" mainText="Purchase Order" noteText="*" />
              <select
                v-model="form.purchase_order"
                id="purchase_order"
                class="w-full px-3 py-2 border text-sm border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-300 focus:border-blue-500 transition"
                :class="[
                  errors.purchase_order &&
                    'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                ]"
              >
                <option value="">Select purchases</option>
                <option v-for="purchase in purchases" :key="purchase.id" :value="purchase.id">
                  {{ purchase.display_name }}
                </option>
              </select>
              <p v-if="errors.purchase_order" class="text-red-600 text-sm mt-1">
                {{ errors.purchase_order }}
              </p>
            </div>

            <!-- Product (Searchable) -->
            <div class="relative">
              <Label forId="product" mainText="Product" noteText="*" />
              <input
                type="text"
                v-model="productSearch"
                placeholder="Search product..."
                @focus="showProductDropdown = true"
                @input="showProductDropdown = true"
                @blur="hideProductDropdown"
                id="product"
                class="w-full px-3 py-2 border text-sm border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-300 focus:border-blue-500 transition"
                :class="[
                  errors.product &&
                    'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                ]"
              />
              <!-- Dropdown -->
              <ul
                v-if="showProductDropdown && filteredProducts.length"
                class="absolute z-50 w-full bg-white border border-gray-300 rounded-md mt-1 max-h-40 overflow-y-auto shadow-lg"
              >
                <li
                  v-for="product in filteredProducts"
                  :key="product.id"
                  @mousedown.prevent="selectProduct(product)"
                  class="px-3 py-2 cursor-pointer hover:bg-blue-100 text-sm"
                >
                  {{ product.name }}
                </li>
              </ul>
              <p v-if="errors.product" class="text-red-600 text-sm mt-1">
                {{ errors.product }}
              </p>
            </div>
          </div>

          <!-- Quantity fields -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
            <div>
              <Label forId="quantity_ordered" mainText="Quantity Ordered" noteText="*" />
              <Input
                v-model="form.quantity_ordered"
                id="quantity_ordered"
                placeholder="Enter quantity ordered"
                :class="[
                  errors.quantity_ordered &&
                    'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                ]"
              />
              <p v-if="errors.quantity_ordered" class="text-red-600 text-sm mt-1">
                {{ errors.quantity_ordered }}
              </p>
            </div>
            <div>
              <Label forId="quantity_received" mainText="Quantity Received" noteText="*" />
              <Input
                v-model="form.quantity_received"
                id="quantity_received"
                placeholder="Enter quantity received"
                :class="[
                  errors.quantity_received &&
                    'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                ]"
              />
              <p
                v-if="errors.quantity_received || errors.non_field_errors"
                class="text-red-600 text-sm mt-1"
              >
                {{ errors.quantity_received || errors.non_field_errors }}
              </p>
            </div>
          </div>

          <!-- Price -->
          <div class="w-76">
            <Label forId="price" mainText="Price" noteText="*" />
            <div class="relative">
              <span class="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-500"
                >$</span
              >
              <Input
                v-model="form.unit_price"
                id="price"
                type="number"
                min="0"
                step="0.01"
                placeholder="0.00"
                class="pl-6"
                :class="[
                  errors.unit_price &&
                    'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                ]"
              />
            </div>
            <p v-if="errors.unit_price" class="text-red-600 text-sm mt-1">
              {{ errors.unit_price }}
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
import { watch, nextTick, ref, reactive, computed } from 'vue'
import { XIcon, AlertCircle } from 'lucide-vue-next'
import { Input, Label } from '@/components/ui'
import { SupplierAPI, PurchaseAPI, ProductAPI } from '@/services/api.js'

// Props
const props = defineProps({
  isOpen: { type: Boolean, required: true },
  purchase: Object,
  backendErrors: { type: Object, default: () => ({}) },
})

const errors = reactive({})
const clearErrors = () => {
  for (const key in errors) delete errors[key]
}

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

const purchases = ref([])
const products = ref([])
const suppliers = ref([])

const fetchData = async () => {
  const supplierRes = await SupplierAPI.list()
  suppliers.value = supplierRes.data.results
  const purchaseRes = await PurchaseAPI.list()
  purchases.value = purchaseRes?.data.results ?? []
  const productRes = await ProductAPI.list()
  products.value = productRes?.data ?? []
}
fetchData()

const emit = defineEmits(['close', 'save'])

// Form data
const form = reactive({
  id: null,
  purchase_order: '',
  product: '',
  quantity_ordered: '',
  quantity_received: '',
  unit_price: '',
})

// Product search state
const productSearch = ref('')
const showProductDropdown = ref(false)

const filteredProducts = computed(() =>
  products.value.filter((p) => p.name.toLowerCase().includes(productSearch.value.toLowerCase())),
)

function selectProduct(product) {
  form.product = product.id
  productSearch.value = product.name
  showProductDropdown.value = false
}

function hideProductDropdown() {
  setTimeout(() => {
    showProductDropdown.value = false
  }, 200)
}

// Keep productSearch synced with form.product (when editing existing)
watch(
  () => form.product,
  (newVal) => {
    const selected = products.value.find((p) => p.id === newVal)
    productSearch.value = selected ? selected.name : ''
  },
  { immediate: true },
)

const close = () => {
  clearErrors()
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
  () => props.purchase,
  (p) => {
    if (!form) return
    if (p) {
      Object.assign(form, {
        id: p.id ?? null,
        purchase_order: p.purchase_order ?? '',
        product: p.product ?? '',
        quantity_ordered: p.quantity_ordered ?? '',
        quantity_received: p.quantity_received ?? '',
        unit_price: p.unit_price ?? '',
      })
    } else {
      resetForm()
    }
  },
  { immediate: true },
)
</script>
