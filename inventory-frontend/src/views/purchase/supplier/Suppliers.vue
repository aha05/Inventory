<template>
  <div class="min-h-screen bg-gray-50">
    <!-- Page Header -->
    <div class="bg-white border-b border-gray-200">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between items-center py-6">
          <h1 class="text-2xl font-bold text-gray-900">Suppliers</h1>

          <button
            @click="showAddSupplier = true"
            class="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-lg shadow-sm text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 transition-colors duration-200"
          >
            <Plus class="w-4 h-4 mr-2" />
            Add Supplier
          </button>

          <AddSuppliersModal
            :isOpen="showAddSupplier"
            @close="showAddSupplier = false"
            :backendErrors="backendErrors"
            @save="handleSave"
          />
        </div>
      </div>
    </div>

    <!-- Main Content -->
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <!-- Toolbar -->
      <div class="bg-white rounded-lg shadow-sm border border-gray-200 p-4 mb-6">
        <div class="flex flex-col sm:flex-row gap-4">
          <!-- Search -->
          <div class="flex-1 relative">
            <Search class="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400 w-4 h-4" />
            <input
              v-model="searchQuery"
              type="text"
              placeholder="Search supplier..."
              class="w-70 pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-colors duration-200"
            />
          </div>

          <!-- Sort -->
          <div class="sm:w-48">
            <select
              v-model="sortBy"
              class="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-colors duration-200"
            >
              <option value="name">Sort by Supplier</option>
              <option value="reference">Sort by Reference</option>
              <option value="status">Sort by Status</option>
              <option value="date">Sort by Date</option>
            </select>
          </div>
        </div>
      </div>

      <!-- Loading State -->
      <div v-if="loading" class="bg-white rounded-lg shadow-sm border border-gray-200">
        <div class="overflow-hidden">
          <table class="min-w-full divide-y divide-gray-200">
            <thead class="bg-gray-50">
              <tr>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Name
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Contact Person
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Phone
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Email
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Address
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Actions
                </th>
              </tr>
            </thead>
            <tbody class="bg-white divide-y divide-gray-200">
              <tr v-for="i in rowsPerPage" :key="i" class="animate-pulse">
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="h-4 bg-gray-200 rounded w-32"></div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="h-4 bg-gray-200 rounded w-24"></div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="h-4 bg-gray-200 rounded w-20"></div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="h-4 bg-gray-200 rounded w-28"></div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="flex space-x-2">
                    <div class="w-8 h-8 bg-gray-200 rounded"></div>
                    <div class="w-8 h-8 bg-gray-200 rounded"></div>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Empty State -->
      <div
        v-else-if="filteredSuppliers.length === 0"
        class="bg-white rounded-lg shadow-sm border border-gray-200 p-12 text-center"
      >
        <Package class="w-16 h-16 text-gray-400 mx-auto mb-4" />
        <h3 class="text-lg font-medium text-gray-900 mb-2">No supplier found</h3>
        <p class="text-gray-500 mb-6">
          {{
            searchQuery
              ? 'Try adjusting your search terms.'
              : 'Get started by adding your first supplier.'
          }}
        </p>
      </div>

      <!-- Table View -->
      <div v-else class="bg-white rounded-lg shadow-sm border border-gray-200 overflow-hidden">
        <div class="overflow-x-auto">
          <table class="min-w-full divide-y divide-gray-200">
            <thead class="bg-gray-50">
              <tr>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Name
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Contact Person
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Phone
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Email
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Address
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Actions
                </th>
              </tr>
            </thead>
            <tbody class="bg-white divide-y divide-gray-200">
              <tr
                v-for="supplier in paginatedSuppliers"
                :key="supplier.id"
                class="hover:bg-gray-50 transition-colors duration-150"
              >
                <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                  {{ supplier.name }}
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-700">
                  {{ supplier.contact_person }}
                </td>
                <td class="px-6 py-4 whitespace-nowrap">{{ supplier.phone }}</td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                  {{ supplier.email }}
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                  {{ supplier.address }}
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm font-medium">
                  <div class="flex space-x-2">
                    <button
                      @click="editSupplier(supplier)"
                      class="text-blue-600 hover:text-blue-900 p-1 rounded hover:bg-blue-50 transition-colors duration-150"
                      title="Edit Supplier"
                    >
                      <Edit class="w-4 h-4" />
                    </button>
                    <button
                      @click="deleteSupplier(supplier.id)"
                      class="text-red-600 hover:text-red-900 p-1 rounded hover:bg-red-50 transition-colors duration-150"
                      title="Delete Supplier"
                    >
                      <Trash2 class="w-4 h-4" />
                    </button>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Pagination -->
      <div class="bg-white rounded-lg shadow-sm border border-gray-200 px-4 py-3 mt-6">
        <div class="flex flex-col sm:flex-row items-center justify-between gap-4">
          <!-- Rows per page -->
          <div class="flex items-center space-x-2">
            <label for="rows-per-page" class="text-sm text-gray-700">Rows per page:</label>
            <select
              id="rows-per-page"
              v-model.number="rowsPerPage"
              @change="currentPage = 1"
              class="border border-gray-300 rounded px-2 py-1 text-sm focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            >
              <option :value="10">10</option>
              <option :value="25">25</option>
              <option :value="50">50</option>
            </select>
          </div>

          <!-- Results info -->
          <div class="text-sm text-gray-500">
            Showing {{ startIndex }} to {{ endIndex }} of {{ filteredSuppliers.length }} results
          </div>

          <!-- Controls -->
          <div class="flex items-center space-x-2">
            <button
              @click="goToPage(1)"
              :disabled="currentPage === 1"
              class="px-3 py-1 text-sm font-medium text-gray-500 bg-white border border-gray-300 rounded-md hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed transition-colors duration-150"
              title="First Page"
            >
              <ChevronsLeft class="w-4 h-4" />
            </button>
            <button
              @click="goToPage(currentPage - 1)"
              :disabled="currentPage === 1"
              class="px-3 py-1 text-sm font-medium text-gray-500 bg-white border border-gray-300 rounded-md hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed transition-colors duration-150"
              title="Previous Page"
            >
              <ChevronLeft class="w-4 h-4" />
            </button>
            <span class="px-3 py-1 text-sm font-medium text-gray-700"
              >Page {{ currentPage }} of {{ totalPages }}</span
            >
            <button
              @click="goToPage(currentPage + 1)"
              :disabled="currentPage === totalPages"
              class="px-3 py-1 text-sm font-medium text-gray-500 bg-white border border-gray-300 rounded-md hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed transition-colors duration-150"
              title="Next Page"
            >
              <ChevronRight class="w-4 h-4" />
            </button>
            <button
              @click="goToPage(totalPages)"
              :disabled="currentPage === totalPages"
              class="px-3 py-1 text-sm font-medium text-gray-500 bg-white border border-gray-300 rounded-md hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed transition-colors duration-150"
              title="Last Page"
            >
              <ChevronsRight class="w-4 h-4" />
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Update Modal -->
    <UpdateSuppliersModal
      :isOpen="showUpdateSupplier"
      :supplier="selectedSupplier"
      :onSave="updateSupplier"
      :backendErrors="backendErrors"
      @close="showUpdateSupplier = false"
    />
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import {
  Plus,
  Search,
  Edit,
  Trash2,
  Package,
  ChevronLeft,
  ChevronRight,
  ChevronsLeft,
  ChevronsRight,
} from 'lucide-vue-next'
import { SupplierAPI } from '@/services/api.js'
import UpdateSuppliersModal from './UpdateSuppliersModal.vue'
import AddSuppliersModal from './AddSuppliersModal.vue'

/* -------------------- State -------------------- */
const loading = ref(true)
const searchQuery = ref('')
const sortBy = ref('date')
const currentPage = ref(1)
const rowsPerPage = ref(10)

const showAddSupplier = ref(false)
const showUpdateSupplier = ref(false)
const selectedSupplier = ref(null)
const backendErrors = ref(null)

const suppliers = ref([])

/* -------------------- Helpers -------------------- */
const normalize = (v) => (v == null ? '' : String(v)).toLowerCase()

/* -------------------- Filter + Sort -------------------- */
const filteredSuppliers = computed(() => {
  const q = normalize(searchQuery.value)
  const base = suppliers.value.slice()

  // Search
  const filtered = q
    ? base.filter(
        (p) =>
          normalize(p.name).includes(q) ||
          normalize(p.contact_person).includes(q) ||
          normalize(p.phone).includes(q) ||
          normalize(p.email).includes(q) ||
          normalize(p.address).includes(q),
      )
    : base

  // Sort
  const collator = new Intl.Collator(undefined, { sensitivity: 'base', numeric: true })
  filtered.sort((a, b) => {
    if (sortBy.value === 'name') return collator.compare(normalize(a.name), normalize(b.name))
    if (sortBy.value === 'status') return collator.compare(normalize(a.status), normalize(b.status))
    if (sortBy.value === 'reference')
      return collator.compare(normalize(a.reference_number), normalize(b.reference_number))
    // default: date (latest first)
    const da = new Date(a.order_date).getTime() || 0
    const db = new Date(b.order_date).getTime() || 0
    return db - da
  })

  return filtered
})

/* -------------------- Pagination -------------------- */
const totalPages = computed(() =>
  Math.max(1, Math.ceil(filteredSuppliers.value.length / rowsPerPage.value || 1)),
)

const startIndex = computed(() =>
  filteredSuppliers.value.length === 0 ? 0 : (currentPage.value - 1) * rowsPerPage.value + 1,
)

const endIndex = computed(() =>
  filteredSuppliers.value.length === 0
    ? 0
    : Math.min(currentPage.value * rowsPerPage.value, filteredSuppliers.value.length),
)

const paginatedSuppliers = computed(() => {
  const start = (currentPage.value - 1) * rowsPerPage.value
  return filteredSuppliers.value.slice(start, start + rowsPerPage.value)
})

const goToPage = (page) => {
  currentPage.value = Math.min(Math.max(1, page), totalPages.value)
}

watch([searchQuery, sortBy, rowsPerPage], () => (currentPage.value = 1))
watch(filteredSuppliers, () => {
  if (currentPage.value > totalPages.value) currentPage.value = totalPages.value
})

/* -------------------- CRUD -------------------- */
const handleSave = async (formData) => {
  try {
    await SupplierAPI.create(formData)
    backendErrors.value = null
    showAddSupplier.value = false
    await fetchSuppliers()
  } catch (error) {
    if (error.response?.status === 400) backendErrors.value = error.response.data
    else console.error('Unexpected error:', error)
  }
}

const editSupplier = (supplier) => {
  selectedSupplier.value = { ...supplier }
  showUpdateSupplier.value = true
}

const updateSupplier = async (supplier) => {
  try {
    await SupplierAPI.update(supplier.id, supplier)
    backendErrors.value = null
    showUpdateSupplier.value = false
    await fetchSuppliers()
  } catch (error) {
    if (error.response?.status === 400) backendErrors.value = error.response.data
    else console.error('Unexpected error:', error)
  }
}

const deleteSupplier = async (supplierId) => {
  if (!confirm('Are you sure you want to delete this supplier?')) return
  try {
    await SupplierAPI.delete(supplierId)
    await fetchSuppliers()
  } catch (error) {
    console.error('Failed to delete supplier:', error)
  }
}

/* -------------------- Data fetch -------------------- */
const fetchSuppliers = async () => {
  const res = await SupplierAPI.list()
  suppliers.value = res.data?.results ?? []
}

onMounted(async () => {
  try {
    await fetchSuppliers()
  } finally {
    loading.value = false
  }
})
</script>
