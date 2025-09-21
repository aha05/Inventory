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
          <Input v-model="form.id" id="id" type="hidden" />
          <div>
            <Label forId="name" mainText="Warehouse Name" noteText="*" />
            <Input
              v-model="form.name"
              id="name"
              placeholder="Enter warehouse name"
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
            <Label forId="address" mainText="Warehouse Address" noteText="*" />
            <Input
              v-model="form.address"
              id="address"
              placeholder="Enter warehouse address"
              :class="[
                errors.address &&
                  'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
              ]"
            />
            <p v-if="errors.address" class="text-red-600 text-sm mt-1">
              {{ errors.address }}
            </p>
          </div>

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
import { Input, Label } from '@/components/ui'

// Props
const props = defineProps({
  isOpen: { type: Boolean, required: true },
  warehouse: Object,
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

// Emits
const emit = defineEmits(['close', 'save'])

// Form data
const form = reactive({
  id: null,
  name: '',
  address: '',
  is_active: false,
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
  () => props.warehouse,
  (w) => {
    if (!form) return

    if (w) {
      Object.assign(form, {
        id: w.id ?? null,
        name: w.name ?? '',
        address: w.address ?? '',
        is_active: w.is_active ?? false,
      })
    } else {
      resetForm()
    }
  },
  { immediate: true },
)
</script>
