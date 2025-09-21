<script setup>
import SalesChart from '@/components/SalesChart.vue'
import KPICards from '@/components/KPICards.vue'
import InventoryAlertCard from '@/components/InventoryAlertCard.vue'
import ProgressIndicators from '@/components/ProgressIndicators.vue'
import LowStockAlertCard from '@/components/LowStockAlertCard.vue'
import RecentActivityCard from '@/components/RecentActivityCard.vue'
import { Package, AlertTriangle, DollarSign } from 'lucide-vue-next'

const dashboardKPI = [
  {
    title: 'Total Products',
    value: '2,847',
    change: '+12%',
    changeType: 'increase',
    icon: Package,
    description: 'from last month',
    color: 'blue',
  },
  {
    title: 'Stock Alerts',
    value: '23',
    change: 'Critical',
    changeType: 'warning',
    icon: AlertTriangle,
    description: 'items need attention',
    color: 'amber',
  },
  {
    title: "Today's Sales",
    value: '$45,280',
    change: '+8.2%',
    changeType: 'increase',
    icon: DollarSign,
    description: 'from yesterday',
    color: 'green',
  },
  {
    title: 'Low Stock Items',
    value: '12',
    change: '-3',
    changeType: 'decrease',
    icon: Package,
    description: 'critical level',
    color: 'red',
  },
]
</script>

<template>
  <div class="p-10 overflow-y-hidden">
    <KPICards :kpiData="dashboardKPI" />
    <SalesChart />
    <div class="mt-8 flex flex-col md:flex-row gap-6 items-stretch">
      <ProgressIndicators />

      <div class="w-full flex flex-col gap-y-4">
        <InventoryAlertCard :alertCount="15" />
        <InventoryAlertCard :alertCount="10" />
        <InventoryAlertCard :alertCount="8" />
      </div>
    </div>
    <div class="mt-8"><LowStockAlertCard /></div>

    <div class="mt-8">
      <RecentActivityCard />
    </div>
  </div>
</template>
