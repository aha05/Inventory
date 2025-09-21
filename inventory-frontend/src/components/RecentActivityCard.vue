<template>
  <section class="h-fit rounded-2xl shadow bg-white">
    <header
      class="flex flex-row items-center justify-between space-y-0 border-b border-gray-200 px-6 py-4"
    >
      <h2 class="text-xl font-semibold flex items-center gap-2 text-gray-900">
        <ActivityIcon class="h-5 w-5 text-blue-500" />
        Recent Activity
      </h2>
      <div>
        <button
          type="button"
          class="me-3 bg-transparent border-gray-300 rounded-md py-2 text-sm font-small text-blue-500 hover:text-blue-700 transition"
        >
          View All
        </button>
        <span
          class="inline-block rounded-full bg-gray-100 px-2 py-0.5 text-xs font-small text-gray-500"
        >
          Last 24h
        </span>
      </div>
    </header>

    <div class="space-y-4 px-6 py-4">
      <div class="space-y-3">
        <article
          v-for="activity in recentActivities"
          :key="activity.id"
          class="flex items-start gap-3 p-3 rounded-lg border border-gray-300 bg-white hover:bg-gray-50 transition-colors"
        >
          <div class="flex-shrink-0 p-2 rounded-full bg-gray-100">
            <component :is="getActivityIcon(activity.type)" class="h-4 w-4" />
          </div>

          <div class="flex-1 min-w-0">
            <div class="flex items-center justify-between gap-2">
              <p class="font-medium text-sm text-gray-900 truncate">{{ activity.title }}</p>
              <span v-if="activity.amount" class="text-sm font-semibold text-green-600">
                ${{ activity.amount }}
              </span>
            </div>

            <p class="text-xs text-gray-500 mt-1">{{ activity.description }}</p>

            <div class="flex items-center justify-between mt-2">
              <div class="flex items-center gap-1 text-xs text-gray-400">
                <ClockIcon class="h-3 w-3" />
                {{ activity.timestamp }}
              </div>

              <span
                v-if="activity.status"
                :class="[
                  'inline-block rounded-full px-2 py-0.5 text-xs font-semibold',
                  getStatusColor(activity.status),
                ]"
              >
                {{ activity.status }}
              </span>
            </div>
          </div>
        </article>
      </div>
    </div>
  </section>
</template>

<script setup>
import {
  Activity as ActivityIcon,
  ShoppingCart,
  Package,
  TrendingUp,
  User,
  Clock as ClockIcon,
} from 'lucide-vue-next'
import { ref } from 'vue'

const recentActivities = ref([
  {
    id: '1',
    type: 'order',
    title: 'New Order #1234',
    description: 'Customer ordered 3 items',
    timestamp: '2 minutes ago',
    status: 'processing',
    amount: 149.99,
  },
  {
    id: '2',
    type: 'restock',
    title: 'Inventory Restocked',
    description: 'Added 50 units of Wireless Headphones',
    timestamp: '15 minutes ago',
    status: 'completed',
  },
  {
    id: '3',
    type: 'sale',
    title: 'Sale Completed',
    description: 'Premium Coffee Beans sold',
    timestamp: '1 hour ago',
    status: 'completed',
    amount: 24.99,
  },
  {
    id: '4',
    type: 'user',
    title: 'New User Registration',
    description: 'Sarah Johnson joined',
    timestamp: '2 hours ago',
    status: 'completed',
  },
  {
    id: '5',
    type: 'order',
    title: 'Order #1233 Shipped',
    description: 'Package sent to customer',
    timestamp: '3 hours ago',
    status: 'completed',
    amount: 89.5,
  },
])

function getActivityIcon(type) {
  switch (type) {
    case 'order':
      return ShoppingCart
    case 'restock':
      return Package
    case 'sale':
      return TrendingUp
    case 'user':
      return User
    default:
      return ActivityIcon
  }
}

function getStatusColor(status) {
  switch (status) {
    case 'completed':
      return 'bg-green-100 text-green-800'
    case 'processing':
      return 'bg-blue-100 text-blue-800'
    case 'pending':
      return 'bg-yellow-100 text-yellow-800'
    default:
      return 'bg-gray-100 text-gray-800'
  }
}
</script>
