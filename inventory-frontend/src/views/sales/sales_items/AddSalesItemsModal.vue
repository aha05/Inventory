<template>
  <div
    v-if="isOpen"
    class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/25 backdrop-blur-sm transition"
    @click.self="close"
  >
    <div class="bg-white rounded-lg shadow-xl w-full max-w-2xl max-h-[90vh] overflow-y-auto">
      <!-- Header -->
      <div class="flex items-center justify-between p-6 pb-0 border-gray-200">
        <h2 class="text-xl font-semibold text-gray-900">Add New Purchase Item</h2>
        <button @click="close" class="text-gray-500 hover:text-gray-800 focus:outline-none">
          <XIcon class="w-4 h-4" />
        </button>
      </div>

      <!-- Form -->
      <form ref="formEl" @submit.prevent="submit" class="p-6">
        <div class="space-y-6">
          <!-- Purchase Order + Product -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
            <!-- Purchase Order -->
            <div>
              <Label forId="purchase_order" mainText="Purchase Order" noteText="*" />
              <select
                v-model="form.purchase_order"
                id="purchase_order"
                class="w-full px-3 py-2 border text-sm border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-300 focus:border-blue-500 transition"
                :class="[errors.purchase_order && 'border-red-500 focus:ring-red-300']"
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

            <!-- Product (searchable) -->
            <div class="relative w-full">
              <Label forId="product" mainText="Product" noteText="*" />

              <input
                ref="searchInputRef"
                id="product"
                type="text"
                v-model="search"
                placeholder="Search product..."
                @focus="onFocus"
                @blur="onBlur"
                @input="onInput"
                @keydown.down.prevent="move(1)"
                @keydown.up.prevent="move(-1)"
                @keydown.enter.prevent="chooseHighlighted"
                class="w-full px-3 py-2 border text-sm border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-300 focus:border-blue-500 transition"
                :class="[errors.product && 'border-red-500 focus:ring-red-300']"
              />

              <ul
                v-if="shouldShowDropdown"
                class="absolute z-10 w-full bg-white border border-gray-300 rounded-md mt-1 max-h-40 overflow-y-auto shadow-lg"
              >
                <li
                  v-for="(product, i) in filteredProducts"
                  :key="product.id"
                  @mousedown.prevent="selectProduct(product)"
                  class="px-3 py-2 cursor-pointer text-sm"
                  :class="i === highlightedIndex ? 'bg-blue-100' : 'hover:bg-blue-50'"
                >
                  {{ product.name }}
                </li>
              </ul>

              <p v-if="errors.product" class="text-red-600 text-sm mt-1">
                {{ errors.product }}
              </p>
            </div>
          </div>

          <!-- Quantity Ordered + Quantity Received -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
            <div>
              <Label forId="quantity_ordered" mainText="Quantity Ordered" noteText="*" />
              <Input
                v-model="form.quantity_ordered"
                id="quantity_ordered"
                placeholder="Enter quantity ordered"
                :class="[errors.quantity_ordered && 'border-red-500 focus:ring-red-300']"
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
                :class="[errors.quantity_received && 'border-red-500 focus:ring-red-300']"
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
              <span class="absolute left-3 top-1/2 -translate-y-1/2 text-gray-500">$</span>
              <Input
                v-model="form.unit_price"
                id="price"
                type="number"
                min="0"
                step="0.01"
                placeholder="0.00"
                class="pl-6"
                :class="[errors.unit_price && 'border-red-500 focus:ring-red-300']"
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
import { XIcon } from 'lucide-vue-next'
import { Label, Input } from '@/components/ui'
import { SupplierAPI, PurchaseAPI, ProductAPI } from '@/services/api.js'

const props = defineProps({
  isOpen: { type: Boolean, required: true },
  backendErrors: { type: Object, default: () => ({}) },
})

const emit = defineEmits(['close', 'save'])

/* -------------------- Errors -------------------- */
const errors = reactive({})
const clearErrors = () => {
  for (const k in errors) delete errors[k]
}
const formEl = ref(null)

/* -------------------- Form -------------------- */
const form = reactive({
  purchase_order: '',
  product: '',
  quantity_ordered: '',
  quantity_received: '',
  unit_price: '',
})

/* -------------------- Data -------------------- */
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

/* -------------------- Watch backend errors -------------------- */
watch(
  () => props.backendErrors,
  async (newErrors) => {
    clearErrors()
    if (newErrors && Object.keys(newErrors).length) {
      for (const key in newErrors) errors[key] = newErrors[key][0] || 'Invalid input'
      await nextTick()
      const firstKey = Object.keys(newErrors)[0]
      const el = formEl.value?.querySelector(`#${firstKey}`)
      if (el) {
        el.scrollIntoView({ behavior: 'smooth', block: 'center' })
        el.focus()
      }
    } else {
      resetForm()
    }
  },
)

/* -------------------- Searchable Product -------------------- */
const search = ref('')
const isFocused = ref(false)
const showDropdown = ref(false) // explicit open/close gate
const highlightedIndex = ref(-1)
const searchInputRef = ref(null)

const filteredProducts = computed(() => {
  const term = search.value.toLowerCase()
  // Show all when empty; adjust if you prefer otherwise
  return products.value.filter((p) => p.name.toLowerCase().includes(term))
})

const shouldShowDropdown = computed(
  () => isFocused.value && showDropdown.value && filteredProducts.value.length > 0,
)

function onFocus() {
  isFocused.value = true
  showDropdown.value = true
}

function onBlur() {
  // delay so clicks on items still register before closing
  setTimeout(() => {
    isFocused.value = false
    showDropdown.value = false
    highlightedIndex.value = -1
  }, 120)
}

function onInput() {
  // <-- THIS is the key fix: reopen while typing even if already focused
  showDropdown.value = true
  highlightedIndex.value = 0
}

function move(delta) {
  if (!shouldShowDropdown.value) return
  const max = filteredProducts.value.length - 1
  if (highlightedIndex.value < 0) highlightedIndex.value = 0
  else highlightedIndex.value = Math.max(0, Math.min(max, highlightedIndex.value + delta))
}

function chooseHighlighted() {
  const item = filteredProducts.value[highlightedIndex.value]
  if (item) selectProduct(item)
}

function selectProduct(product) {
  form.product = product.id
  search.value = product.name
  showDropdown.value = false
  highlightedIndex.value = -1
  // Optional: blur to fully close; comment out if you want to keep focus
  searchInputRef.value?.blur()
}

function resetForm() {
  Object.keys(form).forEach((k) => (form[k] = ''))
  search.value = ''
  highlightedIndex.value = -1
  showDropdown.value = false
}

/* -------------------- Modal controls -------------------- */
const close = () => {
  clearErrors()
  emit('close')
}

const submit = () => {
  clearErrors()
  emit('save', { ...form })
}
</script>
