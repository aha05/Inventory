<template>
  <section class="h-fit rounded-2xl shadow bg-white">
    <header
      class="flex flex-row items-center justify-between space-y-0 border-b border-gray-200 px-6 py-4"
    >
      <h2 class="text-xl font-semibold flex items-center gap-2 text-gray-900">
        <AlertTriangleIcon class="h-5 w-5 text-orange-500" />
        Low Stock Alerts
      </h2>
      <div>
        <button
          type="button"
          class="me-3 bg-transparent py-2 text-sm font-medium text-blue-500 hover:text-blue-700 transition"
        >
          Restock</button
        ><span
          class="inline-block rounded-full bg-red-100 px-2 py-0.5 text-xs font-semibold text-red-700"
        >
          {{ lowStockItems.length }} items
        </span>
      </div>
    </header>

    <div class="space-y-4 px-6 py-4">
      <div v-if="criticalItems.length > 0" class="space-y-3">
        <h4 class="text-sm font-medium text-red-600 flex items-center gap-1">
          <AlertTriangleIcon class="h-4 w-4" />
          Critical ({{ criticalItems.length }})
        </h4>

        <div
          v-for="item in criticalItems"
          :key="item.id"
          class="flex items-center justify-between p-3 bg-red-50 rounded-lg border border-red-200"
        >
          <div class="flex items-center gap-3">
            <PackageIcon class="h-4 w-4 text-red-500" />
            <div>
              <p class="font-medium text-sm text-gray-900">{{ item.name }}</p>
              <p class="text-xs text-gray-500">{{ item.category }}</p>
            </div>
          </div>
          <div class="text-right">
            <p class="text-sm font-semibold text-red-600">{{ item.currentStock }} left</p>
            <p class="text-xs text-gray-500">Min: {{ item.minThreshold }}</p>
          </div>
        </div>
      </div>

      <div v-if="warningItems.length > 0" class="space-y-3">
        <h4 class="text-sm font-medium text-orange-600 flex items-center gap-1">
          <AlertTriangleIcon class="h-4 w-4" />
          Warning ({{ warningItems.length }})
        </h4>

        <div
          v-for="item in warningItems"
          :key="item.id"
          class="flex items-center justify-between p-3 bg-orange-50 rounded-lg border border-orange-200"
        >
          <div class="flex items-center gap-3">
            <PackageIcon class="h-4 w-4 text-orange-500" />
            <div>
              <p class="font-medium text-sm text-gray-900">{{ item.name }}</p>
              <p class="text-xs text-gray-500">{{ item.category }}</p>
            </div>
          </div>
          <div class="text-right">
            <p class="text-sm font-semibold text-orange-600">{{ item.currentStock }} left</p>
            <p class="text-xs text-gray-500">Min: {{ item.minThreshold }}</p>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, computed } from 'vue'
import { AlertTriangle as AlertTriangleIcon, Package as PackageIcon } from 'lucide-vue-next'

const lowStockItems = ref([
  {
    id: '1',
    name: 'Wireless Headphones',
    currentStock: 3,
    minThreshold: 10,
    category: 'Electronics',
  },
  {
    id: '2',
    name: 'Coffee Beans - Premium Blend',
    currentStock: 5,
    minThreshold: 20,
    category: 'Food & Beverage',
  },
  {
    id: '3',
    name: 'Notebook Set',
    currentStock: 2,
    minThreshold: 15,
    category: 'Office Supplies',
  },
  {
    id: '4',
    name: 'USB-C Cable',
    currentStock: 1,
    minThreshold: 25,
    category: 'Electronics',
  },
])

const criticalItems = computed(() => lowStockItems.value.filter((item) => item.currentStock <= 2))

const warningItems = computed(() =>
  lowStockItems.value.filter(
    (item) => item.currentStock > 2 && item.currentStock < item.minThreshold,
  ),
)
</script>
