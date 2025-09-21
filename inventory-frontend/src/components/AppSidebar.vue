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
    <nav class="mt-6 px-3 space-y-1 overflow-y-auto">
      <div v-for="item in sidebarItems" :key="item.name">
        <!-- Normal Link -->
        <router-link
          v-if="!item.children"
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

        <!-- Dropdown -->
        <div v-else>
          <button
            @click="toggleDropdown(item.name)"
            class="w-full flex items-center justify-between px-3 py-3 text-sm font-medium rounded-lg transition-all duration-200 text-gray-600 hover:bg-gray-50 hover:text-gray-900"
          >
            <div class="flex items-center">
              <component :is="item.icon" class="w-5 h-5 mr-3 text-gray-400" />
              {{ item.name }}
            </div>
            <svg
              :class="[
                'w-4 h-4 transition-transform',
                openDropdown === item.name ? 'rotate-90' : '',
              ]"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path
                stroke-linecap="round"
                stroke-linejoin="round"
                stroke-width="2"
                d="M9 5l7 7-7 7"
              />
            </svg>
          </button>

          <!-- Dropdown children -->
          <div v-show="openDropdown === item.name" class="ml-8 mt-1 space-y-1">
            <router-link
              v-for="child in item.children"
              :key="child.to"
              :to="child.to"
              class="block px-3 py-2 text-sm rounded-lg transition-all duration-200"
              :class="
                isActive(child.to)
                  ? 'bg-blue-50 text-blue-700 border-l-4 border-blue-700 shadow-sm'
                  : 'text-gray-600 hover:bg-gray-50 hover:text-gray-900'
              "
            >
              {{ child.name }}
            </router-link>
          </div>
        </div>
      </div>
    </nav>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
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
const openDropdown = ref<string | null>(null)

const isActive = (path?: string) => path && route.path === path

const toggleDropdown = (name: string) => {
  openDropdown.value = openDropdown.value === name ? null : name
}

const sidebarItems = [
  { name: 'Dashboard', to: '/', icon: LayoutDashboard },
  { name: 'Products', to: '/products', icon: Package },
  { name: 'Categories', to: '/categories', icon: FolderOpen },
  { name: 'Warehouses', to: '/warehouses', icon: Warehouse },
  {
    name: 'Purchases',
    icon: ShoppingCart,
    children: [
      { name: 'All Purchases', to: '/purchases' },
      { name: 'Purchase Items', to: '/purchaseitems' },
      { name: 'Supplier', to: '/suppliers' },
    ],
  },
  {
    name: 'Sales',
    icon: ShoppingBag,
    children: [
      { name: 'All Sales', to: '/sales' },
      { name: 'Sales Items', to: '/salesitems' },
      { name: 'Customers', to: '/customers' },
    ],
  },

  { name: 'Reports', to: '/reports', icon: FileText },
  { name: 'Users', to: '/users', icon: Users },
  { name: 'Settings', to: '/settings', icon: Settings },
]
</script>
