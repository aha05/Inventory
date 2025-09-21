<template>
  <div class="bg-white rounded-2xl shadow-sm hover:shadow-md transition-all duration-300">
    <!-- Card Header -->
    <div class="px-6 py-4 border-b border-gray-100 flex items-center justify-between">
      <h2 class="text-lg font-semibold text-gray-800">Sales by Product Category</h2>
      <span class="text-sm font-normal text-gray-500">Last 30 days</span>
    </div>

    <!-- Chart -->
    <div class="p-6">
      <div class="h-80">
        <LineChart :data="salesData" :options="chartOptions" />
      </div>
    </div>
  </div>
</template>

<script setup>
import {
  Chart as ChartJS,
  Title,
  Tooltip,
  Legend,
  LineElement,
  PointElement,
  LinearScale,
  CategoryScale,
  Filler,
} from 'chart.js'
import { Line as LineChart } from 'vue-chartjs'

// Register Chart.js components
ChartJS.register(
  Title,
  Tooltip,
  Legend,
  LineElement,
  PointElement,
  LinearScale,
  CategoryScale,
  Filler,
)

// Chart Data with gradient + shadow
const salesData = {
  labels: ['Electronics', 'Clothing', 'Books', 'Home & Garden', 'Sports', 'Beauty'],
  datasets: [
    {
      label: 'Sales ($)',
      data: [45000, 32000, 18000, 29000, 15000, 22000],
      fill: true,
      borderColor: 'rgba(59, 130, 246, 1)', // Tailwind blue-500
      backgroundColor: (context) => {
        const chart = context.chart
        const { ctx, chartArea } = chart
        if (!chartArea) return null
        const gradient = ctx.createLinearGradient(0, chartArea.top, 0, chartArea.bottom)
        gradient.addColorStop(0, 'rgba(59, 130, 246, 0.3)') // blue-500 transparent
        gradient.addColorStop(1, 'rgba(59, 130, 246, 0.05)') // fade
        return gradient
      },
      borderWidth: 3,
      tension: 0.4,
      pointBackgroundColor: '#fff',
      pointBorderColor: 'rgba(59, 130, 246, 1)',
      pointHoverBackgroundColor: 'rgba(59, 130, 246, 1)',
      pointHoverBorderColor: '#fff',
      pointRadius: 5,
      pointHoverRadius: 7,
    },
  ],
}

// Chart Options
const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      display: false,
    },
    tooltip: {
      backgroundColor: 'rgba(0, 0, 0, 0.8)',
      titleColor: 'white',
      bodyColor: 'white',
      cornerRadius: 8,
      padding: 12,
      callbacks: {
        label: (context) => {
          return `Sales: $${context.parsed.y.toLocaleString()}`
        },
      },
    },
  },
  scales: {
    x: {
      grid: {
        display: false,
      },
      ticks: {
        color: '#6B7280',
        font: { size: 12, weight: '500' },
      },
    },
    y: {
      beginAtZero: true,
      grid: {
        color: 'rgba(107, 114, 128, 0.05)',
        drawBorder: false,
      },
      ticks: {
        color: '#6B7280',
        font: { size: 12 },
        callback: (value) => '$' + value.toLocaleString(),
      },
    },
  },
}
</script>
