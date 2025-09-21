<template>
  <div class="w-full h-64">
    <Bar :data="chartData" :options="chartOptions" />
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'
import {
  Chart as ChartJS,
  Title,
  Tooltip,
  Legend,
  BarElement,
  CategoryScale,
  LinearScale,
} from 'chart.js'
import { Bar } from 'vue-chartjs'

ChartJS.register(Title, Tooltip, Legend, BarElement, CategoryScale, LinearScale)

// ✅ Dummy monthly data
const pnlData = ref([
  { month: 'Jan', revenue: 12000, expenses: 8000, profit: 4000 },
  { month: 'Feb', revenue: 15000, expenses: 9000, profit: 6000 },
  { month: 'Mar', revenue: 14000, expenses: 7000, profit: 7000 },
  { month: 'Apr', revenue: 16000, expenses: 10000, profit: 6000 },
  { month: 'May', revenue: 18000, expenses: 12000, profit: 6000 },
])

// ✅ Chart Data
const chartData = computed(() => ({
  labels: pnlData.value.map((item) => item.month),
  datasets: [
    {
      label: 'Revenue',
      data: pnlData.value.map((item) => item.revenue),
      backgroundColor: '#3B82F6', // blue-500
    },
    {
      label: 'Expenses',
      data: pnlData.value.map((item) => item.expenses),
      backgroundColor: '#60A5FA', // blue-400
    },
    {
      label: 'Profit',
      data: pnlData.value.map((item) => item.profit),
      backgroundColor: '#93C5FD', // blue-300
    },
  ],
}))

// ✅ Chart Options
const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: { display: true, position: 'bottom' }, // ✅ labels on bottom
    title: { display: true, text: 'Monthly Revenue, Expenses & Profit' },
  },
  scales: {
    x: {
      grid: { display: false },
      ticks: { display: true },
    },
    y: {
      grid: { display: false },
      ticks: {
        display: true,
        maxTicksLimit: 5, // ✅ max 5 ticks
      },
    },
  },
}
</script>
