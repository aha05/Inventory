<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <!-- Page Title -->
    <h1 class="text-xl text-gray-900 mb-6">Inventory Reports</h1>

    <!-- Filters -->
    <div class="bg-white p-4 rounded-lg shadow-sm border border-gray-200 mb-6">
      <div class="grid grid-cols-1 sm:grid-cols-4 gap-4">
        <input
          v-model="startDate"
          type="date"
          class="w-full px-3 py-2 border text-sm border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-300 focus:border-blue-500 transition"
        />
        <input
          v-model="endDate"
          type="date"
          class="w-full px-3 py-2 border text-sm border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-300 focus:border-blue-500 transition"
        />
        <select
          v-model="reportType"
          class="w-full px-3 py-2 border text-sm border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-300 focus:border-blue-500 transition"
        >
          <option value="">Select Report</option>
          <option value="inventory">Inventory</option>
          <option value="sales">Sales</option>
          <option value="purchases">Purchases</option>
          <option value="movement">Movement</option>
          <option value="pnl">Profit & Loss</option>
        </select>
        <button
          @click="generateReport"
          class="bg-blue-600 text-white px-4 py-2 rounded-lg text-sm font-medium hover:bg-blue-700 transition"
        >
          Generate Report
        </button>
      </div>
    </div>

    <!-- Loading -->
    <div v-if="loading" class="text-center py-12 text-gray-500">
      <span
        class="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600 inline-block"
      ></span>
      <p class="mt-2">Loading report...</p>
    </div>

    <!-- No Report Generated -->
    <div
      v-else-if="!reportGenerated"
      class="bg-white border border-gray-200 rounded-lg p-12 text-center text-gray-500"
    >
      <p class="text-lg font-semibold">No Report Generated</p>
      <p class="mt-2 text-sm">
        Select your filters and click <span class="font-medium">"Generate Report"</span> to view
        your data.
      </p>
    </div>

    <!-- Report Table or P&L -->
    <div v-else>
      <!-- Dynamic Table for Inventory, Sales, Purchases, Movement -->
      <div v-if="tableReports.includes(selectedReport)">
        <div class="bg-white rounded-lg shadow-sm border border-gray-200 overflow-hidden mb-6">
          <!-- Header -->
          <div
            class="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 p-4"
          >
            <h2 class="text-lg font-semibold capitalize">{{ selectedReport }} Report</h2>
            <div class="flex items-center gap-2 mt-2 sm:mt-0">
              <button
                @click="exportCSV"
                class="flex items-center gap-1 bg-gray-50 shadow-sm hover:bg-green-700 hover:text-white px-3 py-1 rounded text-sm font-medium"
              >
                <Download class="w-4 h-4" /> CSV
              </button>
              <button
                @click="exportPDF"
                class="flex items-center gap-1 bg-gray-50 shadow-sm hover:bg-red-700 hover:text-white px-3 py-1 rounded text-sm font-medium"
              >
                <Download class="w-4 h-4" /> PDF
              </button>
            </div>
          </div>

          <!-- Search -->
          <div class="flex-1 relative px-5 mt-1 mb-3">
            <Search
              class="absolute left-7 top-1/2 transform -translate-y-1/2 text-gray-400 w-4 h-4"
            />
            <Input
              v-model="searchQuery"
              type="text"
              placeholder="Search..."
              class="shadow-sm pl-8 pr-4"
            />
          </div>

          <!-- Table -->
          <table class="text-sm min-w-full divide-y divide-gray-200 mx-5">
            <thead class="bg-gray-50">
              <tr>
                <th
                  v-for="col in tableColumns[selectedReport]"
                  :key="col.key"
                  class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase"
                >
                  {{ col.label }}
                </th>
              </tr>
            </thead>
            <tbody class="bg-white divide-y divide-gray-200">
              <tr v-for="item in paginatedRows" :key="item.id || item.sku">
                <td v-for="col in tableColumns[selectedReport]" :key="col.key" class="px-6 py-4">
                  {{ item[col.key] }}
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <!-- Pagination -->
        <div
          v-if="paginatedRows.length > 0"
          class="bg-white rounded-lg px-4 py-3 shadow-sm border border-gray-200 flex flex-col sm:flex-row justify-between items-center gap-4 mt-6"
        >
          <div class="flex items-center gap-2">
            <label class="text-sm text-gray-700">Rows per page:</label>
            <select
              v-model="rowsPerPage"
              @change="currentPage = 1"
              class="border border-gray-300 rounded px-2 py-1 text-sm"
            >
              <option v-for="size in [5, 10, 25, 50]" :key="size" :value="size">{{ size }}</option>
            </select>
          </div>
          <div class="text-sm text-gray-500">
            Showing {{ startIndex + 1 }} to {{ endIndex }} of {{ totalRows }} results
          </div>
          <div class="flex items-center gap-2">
            <button
              @click="goToPage(1)"
              :disabled="currentPage === 1"
              class="px-3 py-1 text-sm font-medium text-gray-500 bg-white border border-gray-300 rounded-md hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed"
            >
              <ChevronsLeft class="w-4 h-4" />
            </button>
            <button
              @click="prevPage"
              :disabled="currentPage === 1"
              class="px-3 py-1 text-sm font-medium text-gray-500 bg-white border border-gray-300 rounded-md hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed"
            >
              <ChevronLeft class="w-4 h-4" />
            </button>
            <span class="px-3 py-1 text-sm font-medium text-gray-700"
              >Page {{ currentPage }} of {{ totalPages }}</span
            >
            <button
              @click="nextPage"
              :disabled="currentPage === totalPages"
              class="px-3 py-1 text-sm font-medium text-gray-500 bg-white border border-gray-300 rounded-md hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed"
            >
              <ChevronRight class="w-4 h-4" />
            </button>
            <button
              @click="goToPage(totalPages)"
              :disabled="currentPage === totalPages"
              class="px-3 py-1 text-sm font-medium text-gray-500 bg-white border border-gray-300 rounded-md hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed"
            >
              <ChevronsRight class="w-4 h-4" />
            </button>
          </div>
        </div>
      </div>

      <!-- Profit & Loss -->
      <div v-else-if="selectedReport === 'pnl'">
        <h2 class="text-lg font-semibold mb-4">Profit & Loss Report</h2>
        <div class="grid grid-cols-1 sm:grid-cols-4 gap-4 mb-6">
          <div
            v-for="(value, label) in pnlData"
            :key="label"
            class="bg-white p-4 rounded-lg shadow text-center"
          >
            <p class="text-sm text-gray-500">{{ label.replace(/([A-Z])/g, ' $1') }}</p>
            <p class="text-xl font-bold">${{ value }}</p>
          </div>
        </div>
        <div class="bg-white p-6 rounded-lg shadow text-center text-gray-500">
          <PnlChart :pnl-data="pnlData" />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import {
  Search,
  Download,
  ChevronLeft,
  ChevronRight,
  ChevronsLeft,
  ChevronsRight,
} from 'lucide-vue-next'
import { Input } from '@/components/ui'
import PnlChart from './PnlChart.vue'
import { ReportsAPI } from '@/services/api'

// State
const startDate = ref('')
const endDate = ref('')
const reportType = ref('')
const selectedReport = ref('') // locked at generation
const loading = ref(false)
const searchQuery = ref('')
const reportGenerated = ref(false)
const currentPage = ref(1)
const rowsPerPage = ref(5)

// Define which reports are tables
const tableReports = ['inventory', 'sales', 'purchases', 'movement']

// Dummy Data
const inventories = ref([])
const sales = ref([])
const purchases = ref([])
const movements = ref([])

const pnls = ref(null)

// derive pnlData dynamically
const pnlData = computed(() => ({
  sales: pnls.value?.total_sales || 0, // fallback 0 if null
  purchases: pnls.value?.total_purchases || 0,
  gross: pnls.value?.gross_profit || 0,
  net: pnls.value?.net_profit || 0,
}))

const fetchData = async () => {
  const inventoryRes = await ReportsAPI.inventory()
  inventories.value = inventoryRes.data

  const salesRes = await ReportsAPI.sales()
  sales.value = salesRes.data

  const purchasesRes = await ReportsAPI.purchases()
  purchases.value = purchasesRes.data

  const movementsRes = await ReportsAPI.movement()
  movements.value = movementsRes.data

  const nplRes = await ReportsAPI.pnl()
  pnls.value = nplRes.data
}
fetchData()

// Table Columns
const tableColumns = {
  inventory: [
    { key: 'product', label: 'Product' },
    { key: 'sku', label: 'SKU' },
    { key: 'category', label: 'Category' },
    { key: 'warehouse', label: 'Warehouse' },
    { key: 'quantity', label: 'Quantity' },
    { key: 'last_movement_date', label: 'Movement Date' },
    { key: 'stock_ages', label: 'Stock Ages' },
  ],
  sales: [
    { key: 'product', label: 'Product' },
    { key: 'customer', label: 'Customer' },
    { key: 'date', label: 'Date' },
    { key: 'quantity_sold', label: 'Qty Sold' },
    { key: 'unit_price', label: 'Price' },
    { key: 'total_sales', label: 'Total Sales' },
  ],
  purchases: [
    { key: 'supplier', label: 'Supplier' },
    { key: 'product', label: 'Product' },
    { key: 'date', label: 'Date' },
    { key: 'quantity_purchased', label: 'Qty' },
    { key: 'unit_cost', label: 'Cost' },
    { key: 'total_cost', label: 'Total Cost' },
  ],
  movement: [
    { key: 'product', label: 'Product' },
    { key: 'movement_type', label: 'Type' },
    { key: 'from_warehouse', label: 'From Warehouse' },
    { key: 'to_warehouse', label: 'To Warehouse' },
    { key: 'quantity', label: 'Qty' },
    { key: 'reference_number', label: 'Reference' },
    { key: 'movement_date', label: 'Date' },
  ],
}

// Filtered Rows
const filteredRows = computed(() => {
  const query = searchQuery.value.toLowerCase()
  if (selectedReport.value === 'inventory')
    return inventories.value.filter(
      (i) => i.product.toLowerCase().includes(query) || i.sku.toLowerCase().includes(query),
    )
  if (selectedReport.value === 'sales')
    return sales.value.filter((i) => i.product.toLowerCase().includes(query))
  if (selectedReport.value === 'purchases')
    return purchases.value.filter(
      (i) => i.product.toLowerCase().includes(query) || i.supplier.toLowerCase().includes(query),
    )
  if (selectedReport.value === 'movement')
    return movements.value.filter((i) => i.product.toLowerCase().includes(query))
  return []
})

// Pagination
const totalRows = computed(() => filteredRows.value.length)
const totalPages = computed(() => Math.ceil(totalRows.value / rowsPerPage.value))
const startIndex = computed(() => (currentPage.value - 1) * rowsPerPage.value)
const endIndex = computed(() => Math.min(startIndex.value + rowsPerPage.value, totalRows.value))
const paginatedRows = computed(() => filteredRows.value.slice(startIndex.value, endIndex.value))

const prevPage = () => {
  if (currentPage.value > 1) currentPage.value--
}
const nextPage = () => {
  if (currentPage.value < totalPages.value) currentPage.value++
}
const goToPage = (page) => {
  currentPage.value = Math.min(Math.max(1, page), totalPages.value)
}

// Actions
const generateReport = () => {
  if (!reportType.value) return
  loading.value = true
  reportGenerated.value = false
  setTimeout(() => {
    loading.value = false
    reportGenerated.value = true
    selectedReport.value = reportType.value // lock the report type
    currentPage.value = 1
  }, 800)
}

const exportCSV = () => {
  if (!filteredRows.value.length) return
  const headers = tableColumns[selectedReport.value].map((c) => c.key)
  const csv = [
    headers.join(','),
    ...filteredRows.value.map((r) => headers.map((h) => r[h]).join(',')),
  ].join('\n')
  const blob = new Blob([csv], { type: 'text/csv' })
  const link = document.createElement('a')
  link.href = URL.createObjectURL(blob)
  link.download = `${selectedReport.value}-report.csv`
  link.click()
}

const exportPDF = () => alert('PDF export not implemented 🚀')
</script>
