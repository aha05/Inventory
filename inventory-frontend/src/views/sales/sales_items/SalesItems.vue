<template>
  <div class="min-h-screen bg-gray-50">
    <!-- Page Header -->
    <div class="bg-white border-b border-gray-200">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between items-center py-6">
          <div>
            <h1 class="text-2xl font-bold text-gray-900">Sales Items</h1>
          </div>

          <button
            @click="showAddProduct = true"
            class="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-lg shadow-sm text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 transition-colors duration-200"
          >
            <Plus class="w-4 h-4 mr-2" />
            Add Sales Item
          </button>

          <!-- Add Product Modal (placeholder) -->
          <AddSalesItemsModal
            :isOpen="showAddSalesItem"
            @close="showAddSalesItem = false"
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
              placeholder="Search sales items..."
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
                  Sales Order
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Product
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Quantity
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Price
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Total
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
                    <div class="ml-4">
                      <div class="h-4 bg-gray-200 rounded w-32"></div>
                    </div>
                  </div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="h-4 bg-gray-200 rounded w-24"></div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="h-4 bg-gray-200 rounded w-16"></div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="h-4 bg-gray-200 rounded w-16"></div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="h-4 bg-gray-200 rounded w-12"></div>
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
        <h3 class="text-lg font-medium text-gray-900 mb-2">No Item found</h3>
        <p class="text-gray-500 mb-6">
          {{
            searchQuery || selectedCategory
              ? 'Try adjusting your search or filter criteria.'
              : 'Get started by adding your first product to the inventory.'
          }}
        </p>

        <button
          @click="showAddProduct = true"
          class="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-lg shadow-sm text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 transition-colors duration-200"
        >
          <Plus class="w-4 h-4 mr-2" />
          Add Sales Item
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
                  Sales Order
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Product
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Quantity
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Price
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Total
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
                v-for="salesItem in salesItems"
                :key="salesItem.id"
                class="hover:bg-gray-50 transition-colors duration-150"
              >
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="flex items-center">
                    <div class="ml-4">
                      <div class="text-sm font-medium text-gray-900">
                        {{ salesItem.sales_order }}
                      </div>
                    </div>
                  </div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 font-mono">
                  {{ salesItem.product_name }}
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                  {{ salesItem.quantity }}
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                  ${{ salesItem.unit_price }}
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                  ${{ salesItem.subtotal }}
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm font-medium">
                  <div class="flex space-x-2">
                    <button
                      @click="editSalesItem(salesItem)"
                      class="text-blue-600 hover:text-blue-900 p-1 rounded hover:bg-blue-50 transition-colors duration-150"
                      title="Edit Product"
                    >
                      <Edit class="w-4 h-4" />
                    </button>
                    <button
                      @click="deleteSalesItem(salesItem.id)"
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
    <UpdatePurchaseModal
      :isOpen="showUpdateSalesItem"
      :salesItem="selectedSalesItem"
      :onSave="updateSalesItem"
      :backendErrors="backendErrors"
      @close="showUpdateSalesItem = false"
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

// Reactive data
const loading = ref(true)
const searchQuery = ref('')
const selectedCategory = ref('')
const selectedSalesItem = ref(null)
const sortBy = ref('name')
const viewMode = ref('table')
const currentPage = ref(1)
const rowsPerPage = ref(10)
const showAddSalesItem = ref(false)
const showUpdateSalesItem = ref(false)
const backendErrors = ref(null)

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

const handleSave = (data) => {
  console.log('Product saved:', data)
}

const editSalesItem = (salesItem) => {
  selectedSalesItem.value = { ...salesItem }
  showUpdateSalesItem.value = true
}

const updateSalesItem = (salesItem) => {
  console.log('Updated!', salesItem)
}

const deleteSalesItem = (productId) => {
  if (confirm('Are you sure you want to delete this product?')) {
    products.value = products.value.filter((p) => p.id !== productId)
    // Adjust current page if necessary
    if (paginatedProducts.value.length === 0 && currentPage.value > 1) {
      currentPage.value = currentPage.value - 1
    }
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

const salesItems = ref([])
const fetchData = async () => {
  const salesItemsRes = await SalesItemsAPI.list()
  salesItems.value = salesItemsRes.data?.results ?? []
  console.log('salesItems', salesItems)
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
import { SalesItemsAPI } from '@/services/api'
import AddSalesItemsModal from './AddSalesItemsModal.vue'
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
