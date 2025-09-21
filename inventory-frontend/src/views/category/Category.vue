<template>
  <div class="min-h-screen bg-gray-50">
    <!-- Page Header -->
    <div class="bg-white border-b border-gray-200">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between items-center py-6">
          <div>
            <h1 class="text-2xl font-bold text-gray-900">Categories</h1>
          </div>

          <button
            @click="showAddCategory = true"
            class="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-lg shadow-sm text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 transition-colors duration-200"
          >
            <Plus class="w-4 h-4 mr-2" />
            Add Category
          </button>

          <AddCategoryModal
            :isOpen="showAddCategory"
            @save="handleSave"
            :backendErrors="backendErrors"
            @close="showAddCategory = false"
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
              placeholder="Search categories..."
              class="w-50 pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-colors duration-200"
            />
          </div>

          <!-- Sort Dropdown -->
          <div class="sm:w-48">
            <select
              v-model="sortBy"
              class="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-colors duration-200"
            >
              <option value="name">Sort by Name</option>
              <option value="slug">Sort by Slug</option>
              <option value="description">Sort by Description</option>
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
                  Category
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Slug
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Description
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
                  <div class="h-4 bg-gray-200 rounded w-20"></div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="h-4 bg-gray-200 rounded w-24"></div>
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
        v-else-if="filteredCategory.length === 0"
        class="bg-white rounded-lg shadow-sm border border-gray-200 p-12 text-center"
      >
        <Package class="w-16 h-16 text-gray-400 mx-auto mb-4" />
        <h3 class="text-lg font-medium text-gray-900 mb-2">No categories found</h3>
        <p class="text-gray-500 mb-6">
          {{
            searchQuery || selectedCategory
              ? 'Try adjusting your search or filter criteria.'
              : 'Get started by adding your first category to the inventory.'
          }}
        </p>
        <button
          @click="showAddCategory = true"
          class="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-lg shadow-sm text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 transition-colors duration-200"
        >
          <Plus class="w-4 h-4 mr-2" />
          Add Category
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
                  Category
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Slug
                </th>
                <th
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                >
                  Description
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
                v-for="cat in paginatedCategories"
                :key="cat.id"
                class="hover:bg-gray-50 transition-colors duration-150"
              >
                <td class="px-6 py-4 whitespace-nowrap">
                  <div class="text-sm font-medium text-gray-900">{{ cat.name }}</div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500 font-mono">
                  {{ cat.slug }}
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                  {{ cat?.description }}
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm font-medium">
                  <div class="flex space-x-2">
                    <button
                      @click="editCategory(cat)"
                      class="text-blue-600 hover:text-blue-900 p-1 rounded hover:bg-blue-50 transition-colors duration-150"
                      title="Edit Category"
                    >
                      <Edit class="w-4 h-4" />
                    </button>
                    <button
                      @click="deleteCategory(cat.id)"
                      class="text-red-600 hover:text-red-900 p-1 rounded hover:bg-red-50 transition-colors duration-150"
                      title="Delete Category"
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
        v-if="filteredCategory.length > 0"
        class="bg-white rounded-lg shadow-sm border border-gray-200 px-4 py-3 mt-6"
      >
        <div class="flex flex-col sm:flex-row items-center justify-between gap-4">
          <!-- Rows per page -->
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
            Showing {{ startIndex }} to {{ endIndex }} of {{ filteredCategory.length }} results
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

    <UpdateCategoryModal
      :isOpen="showUpdateCategory"
      :category="category"
      :onSave="updateCategory"
      :backendErrors="backendErrors"
      @close="showUpdateCategory = false"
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
import AddCategoryModal from './AddCategoryModal.vue'
import UpdateCategoryModal from './UpdateCategoryModal.vue'
import { CategoryAPI } from '@/services/api.js'

// ----------------------------
// Reactive Data
// ----------------------------
const loading = ref(true)
const searchQuery = ref('')
const selectedCategory = ref('')
const sortBy = ref('name')
const viewMode = ref('table')
const currentPage = ref(1)
const rowsPerPage = ref(10)
const showAddCategory = ref(false)
const showUpdateCategory = ref(false)
const category = ref(null)
const categories = ref([])
const backendErrors = ref(null)

// ----------------------------
// Computed Properties
// ----------------------------
const filteredCategory = computed(() => {
  let filtered = categories.value
  if (searchQuery.value) {
    const q = searchQuery.value.toLowerCase()
    filtered = filtered.filter(
      (c) =>
        c.name.toLowerCase().includes(q) ||
        c.slug.toLowerCase().includes(q) ||
        (c.description && c.description.toLowerCase().includes(q)),
    )
  }
  if (selectedCategory.value) {
    filtered = filtered.filter((c) => c.name === selectedCategory.value)
  }
  filtered.sort((a, b) => {
    switch (sortBy.value) {
      case 'name':
        return a.name.localeCompare(b.name)
      case 'slug':
        return a.slug.localeCompare(b.slug)
      case 'description':
        return (a.description || '').localeCompare(b.description || '')
      default:
        return 0
    }
  })
  return filtered
})

const totalPages = computed(() => Math.ceil(filteredCategory.value.length / rowsPerPage.value))
const paginatedCategories = computed(() => {
  const start = (currentPage.value - 1) * rowsPerPage.value
  const end = start + rowsPerPage.value
  return filteredCategory.value.slice(start, end)
})
const startIndex = computed(() =>
  filteredCategory.value.length === 0 ? 0 : (currentPage.value - 1) * rowsPerPage.value + 1,
)
const endIndex = computed(() =>
  Math.min(currentPage.value * rowsPerPage.value, filteredCategory.value.length),
)

// ----------------------------
// Methods
// ----------------------------
const handleSave = async (data) => {
  try {
    await CategoryAPI.create(data)
    backendErrors.value = null
    showAddCategory.value = false
    fetchCategories()
  } catch (error) {
    if (error.response?.status === 400) {
      backendErrors.value = error.response.data
    } else {
      console.error('Unexpected error:', error)
    }
  }
}

const editCategory = (cat) => {
  category.value = cat
  showUpdateCategory.value = true
}
const updateCategory = async (category) => {
  try {
    await CategoryAPI.update(category.id, category)
    backendErrors.value = null
    showUpdateCategory.value = false
  } catch (error) {
    console.log(error.response.data)
    if (error.response?.status === 400) {
      backendErrors.value = error.response.data
    } else {
      console.error('Unexpected error:', error)
    }
  }
}
const deleteCategory = (id) => {
  if (confirm('Are you sure?')) {
    CategoryAPI.delete(id)
      .then(() => {
        fetchCategories() // Reloads the page
      })
      .catch((error) => {
        console.error('Failed to delete product:', error)
      })
  }
}
const goToPage = (page) => {
  if (page >= 1 && page <= totalPages.value) currentPage.value = page
}
const resetPagination = () => {
  currentPage.value = 1
}

// ----------------------------
// API
// ----------------------------
const fetchCategories = async () => {
  loading.value = true
  try {
    const res = await CategoryAPI.list()
    categories.value = res.data.results
  } catch (err) {
    console.error('Fetch error:', err)
  } finally {
    loading.value = false
  }
}

// ----------------------------
// Lifecycle & Watchers
// ----------------------------
onMounted(fetchCategories)
watch([searchQuery, selectedCategory, sortBy], resetPagination)
</script>

<style scoped>
.aspect-w-16 {
  position: relative;
  padding-bottom: 75%;
}
.aspect-w-16 > img {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
}
</style>
