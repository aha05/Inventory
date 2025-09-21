<template>
  <div
    v-if="isOpen"
    class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black bg-opacity-25 backdrop-blur-sm transition"
    @click.self="close"
  >
    <div class="bg-white rounded-lg shadow-xl w-full max-w-2xl max-h-[90vh] overflow-y-auto">
      <!-- Header -->
      <div class="flex items-center justify-between p-6 pb-0 border-gray-200">
        <h2 class="text-xl font-semibold text-gray-900">Reorder Product</h2>
        <button @click="close" class="text-gray-500 hover:text-gray-800 focus:outline-none">
          <XIcon class="w-4 h-4" />
        </button>
      </div>

      <!-- Form -->
      <form ref="formEl" @submit.prevent="submit" class="p-6">
        <div class="space-y-6">
          <!-- Product name & SKU -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <Label forId="product_name" mainText="Product Name" noteText="*" />
              <Input
                v-model="form.product_name"
                id="product_name"
                placeholder="Enter product name"
                :class="[
                  errors.product_name &&
                    'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                ]"
              />
              <p v-if="errors.product_name" class="text-red-600 text-sm mt-1">
                {{ errors.product_name }}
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

          <!-- Purchase order & Price -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <Label forId="purchase_order" mainText="Purchase order" noteText="*" />
              <select
                v-model="form.purchase_order"
                id="purchase_order"
                class="w-full px-3 py-2 border text-sm border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-300 focus:border-blue-500 transition"
                :class="[
                  errors.purchase_order &&
                    'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                ]"
              >
                <option value="">Select Purchase Order</option>
                <option v-for="purchase in purchases" :key="purchase.id" :value="purchase.id">
                  {{ purchase.display_name }}
                </option>
              </select>
              <p v-if="errors.purchase_order" class="text-red-600 text-sm mt-1">
                {{ errors.purchase_order }}
              </p>
            </div>
            <div>
              <Label forId="purchasePrice" mainText="Purchase Price" noteText="*" />
              <div class="relative">
                <span class="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-500"
                  >$</span
                >
                <Input
                  v-model="form.unit_price"
                  id="purchasePrice"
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

          <!-- Purchase & Unit of Measure -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <Label forId="quantity_ordered" mainText="Quantity Ordered" noteText="*" />

              <Input
                v-model="form.quantity_ordered"
                id="quantity_ordered"
                type="number"
                min="0"
                step="0.01"
                placeholder="0.00"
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
                type="number"
                min="0"
                step="0.01"
                placeholder="0.00"
                :class="[
                  errors.quantity_received &&
                    'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                ]"
              />
              <p v-if="errors.quantity_received" class="text-red-600 text-sm mt-1">
                {{ errors.quantity_received }}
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
            Save Product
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
import { CategoryAPI, PurchaseAPI, UnitOfMeasureAPI } from '@/services/api.js'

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
const purchases = ref([])
const fetchData = async () => {
  // Fetch Categories
  const categoryRes = await CategoryAPI.list()
  categories.value = categoryRes.data.results

  // Fetch Unit of Measure
  const unitOfMeasureRes = await UnitOfMeasureAPI.list()
  unitOfMeasures.value = unitOfMeasureRes.data.results
  console.log(unitOfMeasureRes)

  // Fetch Purchase
  const purchasesRes = await PurchaseAPI.list()
  purchases.value = purchasesRes.data.results
  console.log(purchasesRes)
}
fetchData()

// Emits
const emit = defineEmits(['close', 'save'])

// Form data
const form = reactive({
  product_name: '',
  sku: '',
  slug: '',
  category: '',
  purchase_order: '',
  quantity_ordered: '',
  quantity_received: '',
  unit_price: '',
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
        product_name: p.name ?? '',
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
