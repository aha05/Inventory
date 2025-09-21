<template>
  <div class="min-h-screen bg-gray-50">
    <!-- Page Header -->
    <div class="bg-white border-b border-gray-200">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between items-center py-6">
          <div>
            <h1 class="text-2xl font-bold text-gray-900">Sales</h1>
          </div>

          <button
            @click="showAddSales = true"
            class="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-lg shadow-sm text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 transition-colors duration-200"
          >
            <Plus class="w-4 h-4 mr-2" />
            Add Sales
          </button>

          <!-- Add Sales Modal (placeholder) -->
          <AddSalesModal
            :isOpen="showAddSales"
            :backendErrors="backendErrors"
            @close="showAddSales = false"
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
          <!-- Search Bar -->
          <div class="flex-1 relative">
            <Search
              class="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-4 h-4"
            />
            <input
              v-model="searchQuery"
              type="text"
              placeholder="Search products..."
              class="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-colors duration-200"
            />
          </div>

          <!-- Sort Dropdown -->
          <div class="sm:w-48">
            <select
              v-model="sortBy"
              class="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-colors duration-200"
            >
              <option value="name">Sort by Name</option>
              <option value="price">Sort by Price</option>
              <option value="stock">Sort by Stock</option>
              <option value="category">Sort by Category</option>
              <option value="sku">Sort by SKU</option>
            </select>
          </div>
        </div>
      </div>

      <!-- Loading State -->
      <div v-if="loading" class="bg-white rounded-lg shadow-sm border border-gray-200">
        <div v-if="viewMode === 'table'" class="overflow-hidden">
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
                  Customer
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
                  <div class="flex items-center">
                    <div class="w-10 h-10 bg-gray-200 rounded-lg"></div>
                    <div class="ml-4">
                      <div class="h-4 bg-gray-200 rounded w-32"></div>
                    </div>
                  </div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="h-4 bg-gray-200 rounded w-20"></div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="h-4 bg-gray-200 rounded w-24"></div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="h-4 bg-gray-200 rounded w-16"></div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="h-4 bg-gray-200 rounded w-12"></div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="h-6 bg-gray-200 rounded-full w-20"></div>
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
        <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6 p-6">
          <div
            v-for="i in rowsPerPage"
            :key="i"
            class="bg-white rounded-lg border border-gray-200 p-4 animate-pulse"
          >
            <div class="w-full h-48 bg-gray-200 rounded-lg mb-4"></div>
            <div class="h-4 bg-gray-200 rounded w-3/4 mb-2"></div>
            <div class="h-3 bg-gray-200 rounded w-1/2 mb-2"></div>
            <div class="h-3 bg-gray-200 rounded w-1/3 mb-4"></div>
            <div class="flex justify-between items-center">
              <div class="h-6 bg-gray-200 rounded w-16"></div>
              <div class="flex space-x-2">
                <div class="w-8 h-8 bg-gray-200 rounded"></div>
                <div class="w-8 h-8 bg-gray-200 rounded"></div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Empty State -->
      <div
        v-else-if="filteredProducts.length === 0"
        class="bg-white rounded-lg shadow-sm border border-gray-200 p-12 text-center"
      >
        <Package class="w-16 h-16 text-gray-400 mx-auto mb-4" />
        <h3 class="text-lg font-medium text-gray-900 mb-2">No sales found</h3>
        <p class="text-gray-500 mb-6">
          {{
            searchQuery || selectedCategory
              ? 'Try adjusting your search or filter criteria.'
              : 'Get started by adding your first product to the inventory.'
          }}
        </p>

        <button
          @click="showAddSales = true"
          class="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-lg shadow-sm text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 transition-colors duration-200"
        >
          <Plus class="w-4 h-4 mr-2" />
          Add Sales
        </button>
      </div>

      <!-- Table View -->
      <div
        v-else-if="viewMode === 'table'"
        class="bg-white rounded-lg shadow-sm border border-gray-200 overflow-hidden"
      >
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
                  Customer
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
                v-for="sale in sales"
                :key="sale.id"
                class="hover:bg-gray-50 transition-colors duration-150"
              >
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="flex items-center">
                    <div class="ml-4">
                      <div class="text-sm font-medium text-gray-900">
                        {{ sale.reference_number }}
                      </div>
                    </div>
                  </div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 font-mono">
                  {{ getCustomerName(sale.customer) }}
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                  <span
                    :class="[
                      'inline-flex px-2 py-1 text-xs font-semibold rounded-full',
                      getStatusColor(sale.status),
                    ]"
                  >
                    {{ sale.status }}
                  </span>
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                  {{ formatDate(sale.order_date) }}
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm font-medium">
                  <div class="flex space-x-2">
                    <button
                      @click="editSales(sale)"
                      class="text-blue-600 hover:text-blue-900 p-1 rounded hover:bg-blue-50 transition-colors duration-150"
                      title="Edit Product"
                    >
                      <Edit class="w-4 h-4" />
                    </button>
                    <button
                      @click="deleteSales(sale.id)"
                      class="text-red-600 hover:text-red-900 p-1 rounded hover:bg-red-50 transition-colors duration-150"
                      title="Delete Product"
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
      <div
        v-if="filteredProducts.length > 0"
        class="bg-white rounded-lg shadow-sm border border-gray-200 px-4 py-3 mt-6"
      >
        <div class="flex flex-col sm:flex-row items-center justify-between gap-4">
          <!-- Rows per page selector -->
          <div class="flex items-center space-x-2">
            <label for="rows-per-page" class="text-sm text-gray-700">Rows per page:</label>
            <select
              id="rows-per-page"
              v-model="rowsPerPage"
              @change="currentPage = 1"
              class="border border-gray-300 rounded px-2 py-1 text-sm focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            >
              <option :value="10">10</option>
              <option :value="25">25</option>
              <option :value="50">50</option>
            </select>
          </div>

          <!-- Results info -->
          <div class="flex items-center text-sm text-gray-500">
            Showing {{ startIndex }} to {{ endIndex }} of {{ filteredProducts.length }} results
          </div>

          <!-- Pagination controls -->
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
    <UpdateSalesModal
      :isOpen="showUpdateSales"
      :sale="selectedSales"
      :onSave="updateSales"
      :backendErrors="backendErrors"
      @close="showUpdateSales = false"
    />
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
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
import { CustomerAPI, SalesAPI } from '@/services/api.js'

// Reactive data
const loading = ref(true)
const searchQuery = ref('')
const selectedCategory = ref('')
const sortBy = ref('name')
const viewMode = ref('table')
const currentPage = ref(1)
const rowsPerPage = ref(10)
const showAddSales = ref(false)
const showUpdateSales = ref(false)
const selectedSales = ref(null)
const backendErrors = ref(null)

const sales = ref([])
const customers = ref([])

// Sample product data
const products = ref([
  {
    id: 1,
    name: 'Wireless Bluetooth Headphones',
    sku: 'WBH-001',
    category: 'Electronics',
    price: 99.99,
    stock: 45,
    status: 'Active',
    image: '/placeholder.svg?height=200&width=200',
  },
  {
    id: 2,
    name: 'Cotton T-Shirt',
    sku: 'CTS-002',
    category: 'Clothing',
    price: 24.99,
    stock: 0,
    status: 'Out of Stock',
    image: '/placeholder.svg?height=200&width=200',
  },
  {
    id: 3,
    name: 'JavaScript Programming Book',
    sku: 'JSB-003',
    category: 'Books',
    price: 39.99,
    stock: 12,
    status: 'Active',
    image: '/placeholder.svg?height=200&width=200',
  },
  {
    id: 4,
    name: 'Smart Home Speaker',
    sku: 'SHS-004',
    category: 'Electronics',
    price: 149.99,
    stock: 8,
    status: 'Low Stock',
    image: '/placeholder.svg?height=200&width=200',
  },
  {
    id: 5,
    name: 'Ceramic Coffee Mug',
    sku: 'CCM-005',
    category: 'Home',
    price: 14.99,
    stock: 67,
    status: 'Active',
    image: '/placeholder.svg?height=200&width=200',
  },
  {
    id: 6,
    name: 'Denim Jeans',
    sku: 'DJ-006',
    category: 'Clothing',
    price: 79.99,
    stock: 23,
    status: 'Active',
    image: '/placeholder.svg?height=200&width=200',
  },
  {
    id: 7,
    name: 'Smartphone Case',
    sku: 'SC-007',
    category: 'Electronics',
    price: 19.99,
    stock: 156,
    status: 'Active',
    image: '/placeholder.svg?height=200&width=200',
  },
  {
    id: 8,
    name: 'Cooking Recipe Book',
    sku: 'CRB-008',
    category: 'Books',
    price: 29.99,
    stock: 34,
    status: 'Active',
    image: '/placeholder.svg?height=200&width=200',
  },
  {
    id: 9,
    name: 'Yoga Mat',
    sku: 'YM-009',
    category: 'Sports',
    price: 49.99,
    stock: 18,
    status: 'Active',
    image: '/placeholder.svg?height=200&width=200',
  },
  {
    id: 10,
    name: 'LED Desk Lamp',
    sku: 'LDL-010',
    category: 'Home',
    price: 89.99,
    stock: 5,
    status: 'Low Stock',
    image: '/placeholder.svg?height=200&width=200',
  },
  {
    id: 11,
    name: 'Running Shoes',
    sku: 'RS-011',
    category: 'Sports',
    price: 129.99,
    stock: 42,
    status: 'Active',
    image: '/placeholder.svg?height=200&width=200',
  },
  {
    id: 12,
    name: 'Wireless Mouse',
    sku: 'WM-012',
    category: 'Electronics',
    price: 35.99,
    stock: 0,
    status: 'Out of Stock',
    image: '/placeholder.svg?height=200&width=200',
  },
])

const customersMap = computed(() => {
  const m = new Map()
  for (const s of customers.value) m.set(s.id, s.name ?? '—')
  return m
})

const getCustomerName = (id) => customersMap.value.get(id) ?? '—'

const formatDate = (d) => {
  if (!d) return '—'
  const date = new Date(d)
  return isNaN(date.getTime())
    ? '—'
    : date.toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' })
}

// Computed properties
const filteredProducts = computed(() => {
  let filtered = products.value

  // Filter by search query
  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase()
    filtered = filtered.filter(
      (product) =>
        product.name.toLowerCase().includes(query) ||
        product.sku.toLowerCase().includes(query) ||
        product.category.toLowerCase().includes(query),
    )
  }

  // Filter by category
  if (selectedCategory.value) {
    filtered = filtered.filter((product) => product.category === selectedCategory.value)
  }

  // Sort products
  filtered.sort((a, b) => {
    switch (sortBy.value) {
      case 'name':
        return a.name.localeCompare(b.name)
      case 'price':
        return a.price - b.price
      case 'stock':
        return a.stock - b.stock
      case 'category':
        return a.category.localeCompare(b.category)
      case 'sku':
        return a.sku.localeCompare(b.sku)
      default:
        return 0
    }
  })

  return filtered
})

const totalPages = computed(() => {
  return Math.ceil(filteredProducts.value.length / rowsPerPage.value)
})

const paginatedProducts = computed(() => {
  const start = (currentPage.value - 1) * rowsPerPage.value
  const end = start + rowsPerPage.value
  return filteredProducts.value.slice(start, end)
})

const startIndex = computed(() => {
  return (currentPage.value - 1) * rowsPerPage.value + 1
})

const endIndex = computed(() => {
  return Math.min(currentPage.value * rowsPerPage.value, filteredProducts.value.length)
})

// Methods
const getStatusColor = (status) => {
  switch (status) {
    case 'paid':
      return 'bg-green-100 text-green-800'
    case 'issued':
      return 'bg-yellow-100 text-yellow-800'
    case 'draft':
      return 'bg-blue-100 text-blue-800'
    default:
      return 'bg-gray-100 text-gray-800'
  }
}

const handleSave = async (formData) => {
  try {
    await SalesAPI.create(formData)
    backendErrors.value = null
    showAddSales.value = false
    await fetchData()
  } catch (error) {
    if (error.response?.status === 400) backendErrors.value = error.response.data
    else console.error('Unexpected error:', error)
  }
}

const editSales = (sale) => {
  selectedSales.value = { ...sale }
  showUpdateSales.value = true
}

const updateSales = async (sale) => {
  try {
    await SalesAPI.update(sale.id, sale)
    backendErrors.value = null
    showUpdateSales.value = false
    await fetchData()
  } catch (error) {
    if (error.response?.status === 400) backendErrors.value = error.response.data
    else console.error('Unexpected error:', error)
  }
}

const deleteSales = async (saleId) => {
  if (!confirm('Are you sure you want to delete this purchase?')) return
  try {
    await SalesAPI.delete(saleId)
    await fetchData()
  } catch (error) {
    console.error('Failed to delete purchase:', error)
  }
}

const goToPage = (page) => {
  if (page >= 1 && page <= totalPages.value) {
    currentPage.value = page
  }
}

// Watch for changes that should reset pagination
const resetPagination = () => {
  currentPage.value = 1
}

const fetchData = async () => {
  const SalesRes = await SalesAPI.list()
  sales.value = SalesRes.data?.results

  const CustomerRes = await CustomerAPI.list()
  customers.value = CustomerRes.data?.results
}

// Lifecycle
onMounted(() => {
  fetchData()
  setTimeout(() => {
    loading.value = false
  }, 1500)
})

// Watch for filter changes to reset pagination
import { watch } from 'vue'
import AddSalesModal from './AddSalesModal.vue'
import UpdateSalesModal from './UpdateSalesModal.vue'
watch([searchQuery, selectedCategory, sortBy], resetPagination)
</script>

<style scoped>
.aspect-w-16 {
  position: relative;
  padding-bottom: 75%; /* 16:12 aspect ratio */
}

.aspect-w-16 > img {
  position: absolute;
  height: 100%;
  width: 100%;
  top: 0;
  right: 0;
  bottom: 0;
  left: 0;
}
</style>
