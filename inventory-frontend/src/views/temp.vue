<template>
  <div
    class="fixed inset-y-0 left-0 z-50 w-64 bg-white shadow-lg transform transition-transform duration-300 ease-in-out"
  >
    <!-- Sidebar Header -->
    <div class="flex items-center justify-between h-16 px-6 border-b border-gray-200">
      <div class="flex items-center">
        <div class="w-8 h-8 bg-blue-600 rounded-lg flex items-center justify-center">
          <Package class="w-5 h-5 text-white" />
        </div>
        <h1 class="ml-3 text-xl font-bold text-gray-800">InventoryPro</h1>
      </div>
    </div>

    <!-- Navigation -->
    <nav class="mt-6 px-3 space-y-1">
      <router-link
        v-for="item in sidebarItems"
        :key="item.to"
        :to="item.to"
        class="w-full flex items-center px-3 py-3 text-sm font-medium rounded-lg transition-all duration-200"
        :class="
          isActive(item.to)
            ? 'bg-blue-50 text-blue-700 border-l-4 border-blue-700 shadow-sm'
            : 'text-gray-600 hover:bg-gray-50 hover:text-gray-900'
        "
      >
        <component
          :is="item.icon"
          :class="['w-5 h-5 mr-3', isActive(item.to) ? 'text-blue-700' : 'text-gray-400']"
        />
        {{ item.name }}
      </router-link>
    </nav>
  </div>
</template>

<script setup lang="ts">
import { useRoute } from 'vue-router'
import {
  LayoutDashboard,
  Package,
  FolderOpen,
  Warehouse,
  ShoppingCart,
  ShoppingBag,
  FileText,
  Users,
  Settings,
} from 'lucide-vue-next'

const route = useRoute()

const isActive = (path) => route.path === path

const sidebarItems = [
  { name: 'Dashboard', to: '/', icon: LayoutDashboard },
  { name: 'Products', to: '/products', icon: Package },
  { name: 'Categories', to: '/categories', icon: FolderOpen },
  { name: 'Warehouses', to: '/warehouses', icon: Warehouse },
  { name: 'Purchases', to: '/purchases', icon: ShoppingCart },
  { name: 'Sales', to: '/sales', icon: ShoppingBag },
  { name: 'Reports', to: '/reports', icon: FileText },
  { name: 'Users', to: '/users', icon: Users },
  { name: 'Settings', to: '/settings', icon: Settings },
]
</script>
