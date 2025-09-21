<template>
  <div class="min-h-screen bg-gray-50">
    <!-- Page Header -->
    <div class="bg-white border-b border-gray-200">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between items-center py-6">
          <div>
            <h1 class="text-2xl font-bold text-gray-900">Warehouses</h1>
          </div>

          <button
            @click="showAddWarehouse = true"
            class="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-lg shadow-sm text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 transition-colors duration-200"
          >
            <Plus class="w-4 h-4 mr-2" />
            Add Warehouse
          </button>

          <AddWarehouseModal
            :isOpen="showAddWarehouse"
            @close="showAddWarehouse = false"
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
          <!-- Search Bar -->
          <div class="flex-1 relative">
            <Search
              class="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-4 h-4"
            />
            <input
              v-model="searchQuery"
              type="text"
              placeholder="Search warehouses..."
              class="w-70 pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-colors duration-200"
            />
          </div>

          <!-- Sort Dropdown -->
          <div class="sm:w-48">
            <select
              v-model="sortBy"
              class="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-colors duration-200"
            >
              <option value="name">Sort by Name</option>
              <option value="code">Sort by Code</option>
              <option value="address">Sort by Address</option>
              <option value="status">Sort by Status</option>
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
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Code</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">name</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Address</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Status</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Last Update</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Actions</th>
              </tr>
            </thead>
            <tbody class="bg-white divide-y divide-gray-200">
              <tr v-for="i in rowsPerPage" :key="i" class="animate-pulse">
                <td class="px-6 py-4 whitespace-nowrap"><div class="w-10 h-10 bg-gray-200 rounded-lg"></div></td>
                <td class="px-6 py-4 whitespace-nowrap"><div class="h-4 bg-gray-200 rounded w-20"></div></td>
                <td class="px-6 py-4 whitespace-nowrap"><div class="h-4 bg-gray-200 rounded w-24"></div></td>
                <td class="px-6 py-4 whitespace-nowrap"><div class="h-4 bg-gray-200 rounded w-16"></div></td>
                <td class="px-6 py-4 whitespace-nowrap"><div class="h-4 bg-gray-200 rounded w-12"></div></td>
                <td class="px-6 py-4 whitespace-nowrap"><div class="flex space-x-2"><div class="w-8 h-8 bg-gray-200 rounded"></div><div class="w-8 h-8 bg-gray-200 rounded"></div></div></td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Empty State -->
      <div v-if="!loading && paginatedWarehouses.length === 0" class="bg-white rounded-lg shadow-sm border border-gray-200 p-12 text-center">
        <Package class="w-16 h-16 text-gray-400 mx-auto mb-4" />
        <h3 class="text-lg font-medium text-gray-900 mb-2">No warehouse found</h3>
        <p class="text-gray-500 mb-6">
          {{ searchQuery ? 'Try adjusting your search or filter criteria.' : 'Get started by adding your first warehouse.' }}
        </p>
        <button @click="showAddWarehouse = true" class="px-4 py-2 rounded-lg shadow-sm text-white bg-blue-600 hover:bg-blue-700">
          <Plus class="w-4 h-4 mr-2 inline" /> Add Warehouse
        </button>
      </div>

      <!-- Table View -->
      <div v-else-if="viewMode === 'table'" class="bg-white rounded-lg shadow-sm border border-gray-200 overflow-hidden">
        <div class="overflow-x-auto">
          <table class="min-w-full divide-y divide-gray-200">
            <thead class="bg-gray-50">
              <tr>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Code</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Name</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Address</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Status</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Last Update</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Actions</th>
              </tr>
            </thead>
            <tbody class="bg-white divide-y divide-gray-200">
              <tr
                v-for="warehouse in paginatedWarehouses"
                :key="warehouse.id"
                class="hover:bg-gray-50 transition-colors duration-150"
              >
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="text-sm font-medium text-gray-900">{{ warehouse.code }}</div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 font-mono">
                  {{ warehouse.name }}
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                  {{ warehouse.address }}
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                  <span
                    :class="warehouse.is_active
                      ? 'px-2 py-1 rounded-full text-xs font-semibold bg-green-100 text-green-800'
                      : 'px-2 py-1 rounded-full text-xs font-semibold bg-red-100 text-red-800'"
                  >
                    {{ warehouse.is_active ? 'Active' : 'Inactive' }}
                  </span>
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                  {{ new Date(warehouse.updated_at).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }) }}
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm font-medium">
                  <div class="flex space-x-2">
                    <button @click="editWarehouse(warehouse)" class="text-blue-600 hover:text-blue-900 p-1 rounded hover:bg-blue-50">
                      <Edit class="w-4 h-4" />
                    </button>
                    <button @click="deleteWarehouse(warehouse.id)" class="text-red-600 hover:text-red-900 p-1 rounded hover:bg-red-50">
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
      <div v-if="filteredWarehouse.length > 0" class="bg-white rounded-lg shadow-sm border border-gray-200 px-4 py-3 mt-6">
        <div class="flex flex-col sm:flex-row items-center justify-between gap-4">
          <div class="flex items-center space-x-2">
            <label for="rows-per-page" class="text-sm text-gray-700">Rows per page:</label>
            <select
              id="rows-per-page"
              v-model="rowsPerPage"
              @change="currentPage = 1"
              class="border border-gray-300 rounded px-2 py-1 text-sm focus:ring-2 focus:ring-blue-500"
            >
              <option :value="10">10</option>
              <option :value="25">25</option>
              <option :value="50">50</option>
            </select>
          </div>

          <div class="flex items-center text-sm text-gray-500">
            Showing {{ startIndex }} to {{ endIndex }} of {{ filteredWarehouse.length }} results
          </div>

          <div class="flex items-center space-x-2">
            <button @click="goToPage(1)" :disabled="currentPage === 1" class="px-3 py-1 text-sm font-medium text-gray-500 bg-white border rounded-md disabled:opacity-50">
              <ChevronsLeft class="w-4 h-4" />
            </button>
            <button @click="goToPage(currentPage - 1)" :disabled="currentPage === 1" class="px-3 py-1 text-sm font-medium text-gray-500 bg-white border rounded-md disabled:opacity-50">
              <ChevronLeft class="w-4 h-4" />
            </button>
            <span class="px-3 py-1 text-sm font-medium text-gray-700">Page {{ currentPage }} of {{ totalPages }}</span>
            <button @click="goToPage(currentPage + 1)" :disabled="currentPage === totalPages" class="px-3 py-1 text-sm font-medium text-gray-500 bg-white border rounded-md disabled:opacity-50">
              <ChevronRight class="w-4 h-4" />
            </button>
            <button @click="goToPage(totalPages)" :disabled="currentPage === totalPages" class="px-3 py-1 text-sm font-medium text-gray-500 bg-white border rounded-md disabled:opacity-50">
              <ChevronsRight class="w-4 h-4" />
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>

  <UpdateWarehouseModal
    :isOpen="showUpdateWarehouse"
    :warehouse="selectedWarehouse"
    :onSave="updateWarehouse"
    :backendErrors="backendErrors"
    @close="showUpdateWarehouse = false"
  />
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { Plus, Search, Edit, Trash2, Package, ChevronLeft, ChevronRight, ChevronsLeft, ChevronsRight } from 'lucide-vue-next'
import { WarehouseAPI } from '@/services/api.js'
import AddWarehouseModal from './AddWarehouseModal.vue'
import UpdateWarehouseModal from './UpdateWarehouseModal.vue'

const loading = ref(true)
const searchQuery = ref('')
const sortBy = ref('name')
const viewMode = ref('table')
const currentPage = ref(1)
const rowsPerPage = ref(10)
const showAddWarehouse = ref(false)
const showUpdateWarehouse = ref(false)
const selectedWarehouse = ref(null)
const warehouses = ref([])
const backendErrors = ref(null)

const filteredWarehouse = computed(() => {
  let filtered = warehouses.value

  if (searchQuery.value) {
    const q = searchQuery.value.toLowerCase()
    filtered = filtered.filter(
      (w) =>
        w.code.toLowerCase().includes(q) ||
        w.name.toLowerCase().includes(q) ||
        w.address.toLowerCase().includes(q) ||
        (w.is_active ? 'active' : 'inactive').includes(q),
    )
  }

  filtered = [...filtered].sort((a, b) => {
    switch (sortBy.value) {
      case 'name': return a.name.localeCompare(b.name)
      case 'code': return a.code.localeCompare(b.code)
      case 'address': return a.address.localeCompare(b.address)
      case 'status': return String(a.is_active).localeCompare(String(b.is_active))
      default: return 0
    }
  })

  return filtered
})

const totalPages = computed(() => Math.ceil(filteredWarehouse.value.length / rowsPerPage.value) || 1)
const startIndex = computed(() => (currentPage.value - 1) * rowsPerPage.value + 1)
const endIndex = computed(() => Math.min(currentPage.value * rowsPerPage.value, filteredWarehouse.value.length))
const paginatedWarehouses = computed(() => {
  const start = (currentPage.value - 1) * rowsPerPage.value
  return filteredWarehouse.value.slice(start, start + rowsPerPage.value)
})

const handleSave = async (formData) => {
  try {
    await WarehouseAPI.create(formData)
    backendErrors.value = null
    showAddWarehouse.value = false
    fetchData()
  } catch (error) {
    if (error.response?.status === 400) backendErrors.value = error.response.data
    else console.error('Unexpected error:', error)
  }
}

const editWarehouse = (warehouse) => {
  selectedWarehouse.value = warehouse
  showUpdateWarehouse.value = true
}

const updateWarehouse = async (warehouse) => {
  try {
    await WarehouseAPI.update(warehouse.id, warehouse)
    backendErrors.value = null
    showUpdateWarehouse.value = false
    fetchData()
  } catch (error) {
    if (error.response?.status === 400) backendErrors.value = error.response.data
    else console.error('Unexpected error:', error)
  }
}

const deleteWarehouse = async (warehouseId) => {
  if (confirm('Are you sure you want to delete this warehouse?')) {
    await WarehouseAPI.delete(warehouseId)
    fetchData()
  }
}

const goToPage = (page) => {
  if (page >= 1 && page <= totalPages.value) currentPage.value = page
}

const resetPagination = () => {
  currentPage.value = 1
}

const fetchData = async () => {
  const res = await WarehouseAPI.list()
  warehouses.value = res.data.results
}

onMounted(() => {
  fetchData()
  setTimeout(() => { loading.value = false }, 1500)
})

watch([searchQuery, sortBy], resetPagination)
</script>
