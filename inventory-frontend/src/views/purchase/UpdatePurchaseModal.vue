<template>
  <div
    v-if="isOpen"
    class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black bg-opacity-25 backdrop-blur-sm transition"
    @click.self="close"
  >
    <div class="bg-white rounded-lg shadow-xl w-100 max-w-2xl max-h-[90vh] overflow-y-auto">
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
          <div>
            <Label forId="supplier" mainText="Supplier" noteText="*" />
            <select
              v-model="form.supplier"
              id="supplier"
              class="w-full px-3 py-2 border text-sm border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-300 focus:border-blue-500 transition"
              :class="[
                errors.supplier &&
                  'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
              ]"
            >
              <option value="">Select Supplier</option>
              <option v-for="supplier in suppliers" :key="supplier.id" :value="supplier.id">
                {{ supplier.name }}
              </option>
            </select>
            <p v-if="errors.supplier" class="text-red-600 text-sm mt-1">
              {{ errors.supplier }}
            </p>
          </div>
          <div>
            <Label forId="status" mainText="Status" noteText="*" />
            <select
              v-model="form.status"
              id="status"
              class="w-full px-3 py-2 border text-sm border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-300 focus:border-blue-500 transition"
              :class="[
                errors.status &&
                  'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
              ]"
            >
              <option value="">Select Status</option>
              <option value="draft">Draft</option>
              <option value="partial">Partial</option>
              <option value="received">Received</option>
            </select>
            <p v-if="errors.status" class="text-red-600 text-sm mt-1">
              {{ errors.status }}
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
import { XIcon, AlertCircle } from 'lucide-vue-next'
import { Input, Label } from '@/components/ui'
import { SupplierAPI } from '@/services/api.js'

// Props
const props = defineProps({
  isOpen: { type: Boolean, required: true },
  purchase: Object,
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

const suppliers = ref([])
const fetchData = async () => {
  // Fetch Categories
  const supplierRes = await SupplierAPI.list()
  suppliers.value = supplierRes.data.results
}
fetchData()

// Emits
const emit = defineEmits(['close', 'save'])

// Form data
const form = reactive({
  id: null,
  supplier: '',
  status: '',
})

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
        supplier: p.supplier ?? '',
        status: p.status ?? '',
      })
    } else {
      resetForm()
    }
  },
  { immediate: true },
)
</script>
