<template>
  <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
    <div
      v-for="(kpi, index) in kpiData"
      :key="index"
      class="bg-white rounded-lg shadow-sm hover:shadow-lg transition-shadow duration-200 p-4"
    >
      <!-- Card Header -->
      <div class="flex flex-row items-center justify-between pb-2">
        <h3 class="text-sm font-medium text-gray-600">{{ kpi.title }}</h3>
        <component :is="kpi.icon" :class="['h-5 w-5', getIconColor(kpi.color)]" />
      </div>

      <!-- Card Content -->
      <div>
        <div class="text-2xl font-bold text-gray-900 mb-1">
          {{ kpi.value }}
        </div>
        <div class="flex items-center text-xs">
          <span :class="['flex items-center font-medium', getChangeColor(kpi.changeType)]">
            <component :is="getChangeIcon(kpi.changeType)" class="w-3 h-3" />
            <span class="ml-1">{{ kpi.change }}</span>
          </span>
          <span class="text-gray-500 ml-1">{{ kpi.description }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { TrendingUp, TrendingDown, Minus } from 'lucide-vue-next'

// Props for dynamic data
defineProps({
  kpiData: {
    type: Array,
    required: true,
  },
})

const getChangeIcon = (changeType) => {
  switch (changeType) {
    case 'increase':
      return TrendingUp
    case 'decrease':
      return TrendingDown
    default:
      return Minus
  }
}

const getChangeColor = (changeType) => {
  switch (changeType) {
    case 'increase':
      return 'text-green-600'
    case 'decrease':
      return 'text-red-600'
    case 'warning':
      return 'text-amber-600'
    default:
      return 'text-gray-600'
  }
}

const getIconColor = (color) => {
  switch (color) {
    case 'blue':
      return 'text-blue-600'
    case 'amber':
      return 'text-amber-500'
    case 'green':
      return 'text-green-600'
    case 'red':
      return 'text-red-500'
    default:
      return 'text-gray-400'
  }
}
</script>
