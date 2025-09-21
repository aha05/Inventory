<template>
  <div
    v-if="isOpen"
    class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black bg-opacity-25 backdrop-blur-sm transition"
    @click.self="close"
  >
    <div class="bg-white rounded-lg shadow-xl w-full max-w-2xl max-h-[90vh] overflow-y-auto">
      <!-- Header -->
      <div class="flex items-center justify-between p-6 pb-0 border-gray-200">
        <h2 class="text-xl font-semibold text-gray-900">Update Supplier</h2>
        <button @click="close" class="text-gray-500 hover:text-gray-800 focus:outline-none">
          <XIcon class="w-4 h-4" />
        </button>
      </div>

      <!-- Form -->
      <form ref="formEl" @submit.prevent="submit" class="p-6">
        <div class="space-y-6">
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <Label forId="name" mainText="Supplier Name" noteText="*" />
              <Input
                v-model="form.name"
                id="name"
                placeholder="Enter supplier name"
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
              <Label forId="contact_person" mainText="Contact Person" noteText="*" />
              <Input
                v-model="form.contact_person"
                id="contact_person"
                placeholder="Enter contact person"
                :class="[
                  errors.contact_person &&
                    'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                ]"
              />
              <p v-if="errors.contact_person" class="text-red-600 text-sm mt-1">
                {{ errors.contact_person }}
              </p>
            </div>
          </div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <Label forId="phone" mainText="Phone" noteText="*" />
              <Input
                v-model="form.phone"
                id="phone"
                placeholder="Enter phone number"
                :class="[
                  errors.phone &&
                    'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                ]"
              />
              <p v-if="errors.phone" class="text-red-600 text-sm mt-1">
                {{ errors.phone }}
              </p>
            </div>
            <div>
              <Label forId="email" mainText="Email" noteText="*" />
              <Input
                v-model="form.email"
                id="email"
                placeholder="Enter email"
                :class="[
                  errors.email &&
                    'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
                ]"
              />
              <p v-if="errors.email" class="text-red-600 text-sm mt-1">
                {{ errors.email }}
              </p>
            </div>
          </div>
          <div class="w-76">
            <Label forId="address" mainText="Address" noteText="*" />
            <Input
              v-model="form.address"
              id="address"
              placeholder="Enter address"
              :class="[
                errors.address &&
                  'border-red-500 focus:outline-none focus:ring-2 focus:ring-red-300 focus:border-red-500 transition',
              ]"
            />
            <p v-if="errors.address" class="text-red-600 text-sm mt-1">
              {{ errors.address }}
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
import { Input, Label } from '@/components/ui'
import { SupplierAPI } from '@/services/api.js'

// Props
const props = defineProps({
  isOpen: { type: Boolean, required: true },
  supplier: Object,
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
  name: '',
  contact_person: '',
  phone: '',
  email: '',
  address: '',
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
  () => props.supplier,
  (p) => {
    if (!form) return

    if (p) {
      Object.assign(form, {
        id: p.id ?? null,
        name: p.name ?? '',
        contact_person: p.contact_person ?? '',
        phone: p.phone ?? '',
        email: p.email ?? '',
        address: p.address ?? '',
      })
    } else {
      resetForm()
    }
  },
  { immediate: true },
)
</script>
