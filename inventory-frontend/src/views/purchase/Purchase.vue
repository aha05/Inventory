<template>
  <div class="min-h-screen bg-gray-50">
    <!-- Page Header -->
    <div class="bg-white border-b border-gray-200">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between items-center py-6">
          <h1 class="text-2xl font-bold text-gray-900">Purchases</h1>

          <button
            @click="showAddPurchase = true"
            class="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-lg shadow-sm text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 transition-colors duration-200"
          >
            <Plus class="w-4 h-4 mr-2" />
            Add Purchase
          </button>

          <AddPurchaseModal
            :isOpen="showAddPurchase"
            @close="showAddPurchase = false"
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
              placeholder="Search purchase..."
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
                  Reference Number
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Supplier
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Status
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Order Date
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
        v-else-if="filteredPurchases.length === 0"
        class="bg-white rounded-lg shadow-sm border border-gray-200 p-12 text-center"
      >
        <Package class="w-16 h-16 text-gray-400 mx-auto mb-4" />
        <h3 class="text-lg font-medium text-gray-900 mb-2">No purchase found</h3>
        <p class="text-gray-500 mb-6">
          {{
            searchQuery
              ? 'Try adjusting your search terms.'
              : 'Get started by adding your first purchase.'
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
                  Reference Number
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Supplier
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Status
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Order Date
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
                v-for="purchase in paginatedPurchases"
                :key="purchase.id"
                class="hover:bg-gray-50 transition-colors duration-150"
              >
                <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                  {{ purchase.reference_number }}
                </td>

                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-700">
                  {{ getSupplierName(purchase.supplier) }}
                </td>

                <td class="px-6 py-4 whitespace-nowrap">
                  <span
                    :class="[
                      'inline-flex px-2 py-1 text-xs font-semibold rounded-full',
                      getStatusColor(purchase.status),
                    ]"
                  >
                    {{ purchase.status || '—' }}
                  </span>
                </td>

                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                  {{ formatDate(purchase.order_date) }}
                </td>

                <td class="px-6 py-4 whitespace-nowrap text-sm font-medium">
                  <div class="flex space-x-2">
                    <button
                      @click="editPurchase(purchase)"
                      class="text-blue-600 hover:text-blue-900 p-1 rounded hover:bg-blue-50 transition-colors duration-150"
                      title="Edit Purchase"
                    >
                      <Edit class="w-4 h-4" />
                    </button>
                    <button
                      @click="deletePurchase(purchase.id)"
                      class="text-red-600 hover:text-red-900 p-1 rounded hover:bg-red-50 transition-colors duration-150"
                      title="Delete Purchase"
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
            Showing {{ startIndex }} to {{ endIndex }} of {{ filteredPurchases.length }} results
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
            <span class="px-3 py-1 text-sm font-medium text-gray-700">
              Page {{ currentPage }} of {{ totalPages }}
            </span>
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
    <UpdatePurchaseModal
      :isOpen="showUpdatePurchase"
      :purchase="selectedPurchase"
      :onSave="updatePurchase"
      :backendErrors="backendErrors"
      @close="showUpdatePurchase = false"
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
import { PurchaseAPI, SupplierAPI } from '@/services/api.js'
import AddPurchaseModal from './AddPurchaseModal.vue'
import UpdatePurchaseModal from './UpdatePurchaseModal.vue'

/* -------------------- State -------------------- */
const loading = ref(true)
const searchQuery = ref('')
const sortBy = ref('date') // default to latest first
const currentPage = ref(1)
const rowsPerPage = ref(10)

const showAddPurchase = ref(false)
const showUpdatePurchase = ref(false)
const selectedPurchase = ref(null)
const backendErrors = ref(null)

const purchases = ref([])
const suppliers = ref([])

/* -------------------- Helpers -------------------- */
const supplierMap = computed(() => {
  const m = new Map()
  for (const s of suppliers.value) m.set(s.id, s.name ?? '—')
  return m
})

const getSupplierName = (id) => supplierMap.value.get(id) ?? '—'

const normalize = (v) => (v == null ? '' : String(v)).toLowerCase()

const formatDate = (d) => {
  if (!d) return '—'
  const date = new Date(d)
  return isNaN(date.getTime())
    ? '—'
    : date.toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' })
}

/* -------------------- Filter + Sort -------------------- */
const filteredPurchases = computed(() => {
  const q = normalize(searchQuery.value)
  const base = purchases.value.slice() // copy to avoid in-place sort mutations

  // Search
  const filtered = q
    ? base.filter((p) => {
        const ref = normalize(p.reference_number)
        const supplierName = normalize(getSupplierName(p.supplier))
        const status = normalize(p.status)
        return ref.includes(q) || supplierName.includes(q) || status.includes(q)
      })
    : base

  // Sort
  const collator = new Intl.Collator(undefined, { sensitivity: 'base', numeric: true })
  filtered.sort((a, b) => {
    if (sortBy.value === 'name') {
      return collator.compare(getSupplierName(a.supplier), getSupplierName(b.supplier))
    }
    if (sortBy.value === 'status') {
      return collator.compare(normalize(a.status), normalize(b.status))
    }
    if (sortBy.value === 'reference') {
      return collator.compare(normalize(a.reference_number), normalize(b.reference_number))
    }
    // date (latest first)
    const da = new Date(a.order_date).getTime() || 0
    const db = new Date(b.order_date).getTime() || 0
    return db - da
  })

  return filtered
})

/* -------------------- Pagination -------------------- */
const totalPages = computed(() => {
  const total = Math.ceil(filteredPurchases.value.length / rowsPerPage.value || 1)
  return Math.max(1, total)
})

const paginatedPurchases = computed(() => {
  const start = (currentPage.value - 1) * rowsPerPage.value
  const end = start + rowsPerPage.value
  return filteredPurchases.value.slice(start, end)
})

const startIndex = computed(() => {
  if (filteredPurchases.value.length === 0) return 0
  return (currentPage.value - 1) * rowsPerPage.value + 1
})

const endIndex = computed(() => {
  if (filteredPurchases.value.length === 0) return 0
  return Math.min(currentPage.value * rowsPerPage.value, filteredPurchases.value.length)
})

const goToPage = (page) => {
  const p = Math.min(Math.max(1, page), totalPages.value)
  currentPage.value = p
}

/* Reset / clamp pagination on changes */
watch([searchQuery, sortBy, rowsPerPage], () => (currentPage.value = 1))
watch(filteredPurchases, () => {
  if (currentPage.value > totalPages.value) currentPage.value = totalPages.value
})

/* -------------------- UI helpers -------------------- */
const getStatusColor = (status) => {
  switch ((status || '').toLowerCase()) {
    case 'received':
      return 'bg-green-100 text-green-800'
    case 'partial':
      return 'bg-blue-100 text-blue-800'
    case 'draft':
      return 'bg-yellow-100 text-yellow-800'
    default:
      return 'bg-gray-100 text-gray-800'
  }
}

/* -------------------- CRUD -------------------- */
const handleSave = async (formData) => {
  try {
    await PurchaseAPI.create(formData)
    backendErrors.value = null
    showAddPurchase.value = false
    await fetchPurchases()
  } catch (error) {
    if (error.response?.status === 400) backendErrors.value = error.response.data
    else console.error('Unexpected error:', error)
  }
}

const editPurchase = (purchase) => {
  selectedPurchase.value = { ...purchase }
  showUpdatePurchase.value = true
}

const updatePurchase = async (purchase) => {
  try {
    await PurchaseAPI.update(purchase.id, purchase)
    backendErrors.value = null
    showUpdatePurchase.value = false
    await fetchPurchases()
  } catch (error) {
    if (error.response?.status === 400) backendErrors.value = error.response.data
    else console.error('Unexpected error:', error)
  }
}

const deletePurchase = async (purchaseId) => {
  if (!confirm('Are you sure you want to delete this purchase?')) return
  try {
    await PurchaseAPI.delete(purchaseId)
    await fetchPurchases()
  } catch (error) {
    console.error('Failed to delete purchase:', error)
  }
}

/* -------------------- Data fetch -------------------- */
const fetchPurchases = async () => {
  const res = await PurchaseAPI.list()
  purchases.value = res.data?.results ?? []
}

const fetchSuppliers = async () => {
  const res = await SupplierAPI.list()
  suppliers.value = res.data?.results ?? []
}

onMounted(async () => {
  try {
    await Promise.all([fetchPurchases(), fetchSuppliers()])
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
/* (Optional) any component-scoped styles */
</style>
