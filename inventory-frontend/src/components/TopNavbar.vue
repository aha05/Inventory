<template>
  <header class="bg-white shadow-sm border-b border-gray-200 sticky top-0 z-30">
    <div class="flex items-center justify-between h-16 px-6">
      <!-- Left Section -->
      <div class="flex items-center">
        <button @click="onMenuClick" class="lg:hidden p-2 hover:bg-gray-100 rounded-md">
          <Menu class="w-5 h-5 text-gray-700" />
        </button>
        <div class="ml-4 lg:ml-0">
          <h2 class="text-lg font-semibold text-gray-800">{{ activeTab }}</h2>
          <p class="text-sm text-gray-600">Welcome back, Admin</p>
        </div>
      </div>

      <!-- Right Section -->
      <div class="flex items-center space-x-4">
        <!-- Notifications -->
        <div class="relative">
          <NotificationDropdown />
        </div>

        <!-- User Dropdown -->
        <div class="relative" ref="dropdownRef">
          <button
            @click="toggleDropdown"
            class="flex items-center space-x-2 p-2 rounded-lg hover:bg-gray-100 focus:outline-none"
          >
            <img
              src="https://ui-avatars.com/api/?name=John+Doe"
              alt="Admin"
              class="w-8 h-8 rounded-full"
            />

            <div class="hidden md:block text-left">
              <p class="text-sm font-medium text-gray-700">John Doe</p>
              <p class="text-xs text-gray-500">Administrator</p>
            </div>
            <ChevronDown class="w-4 h-4 text-gray-400" />
          </button>

          <!-- Dropdown Menu -->
          <div
            v-if="dropdownOpen"
            class="absolute right-0 mt-2 w-56 bg-white border border-gray-200 rounded-lg shadow-lg z-50"
          >
            <div class="px-4 py-2 text-sm font-semibold text-gray-700">My Account</div>
            <hr class="mx-2 text-gray-300" />
            <ul class="py-1 text-sm text-gray-700">
              <li>
                <a href="#" class="flex items-center px-4 py-2 hover:bg-gray-100">
                  <User class="mr-2 h-4 w-4" /> Profile
                </a>
              </li>
              <li>
                <a href="#" class="flex items-center px-4 py-2 hover:bg-gray-100">
                  <Settings class="mr-2 h-4 w-4" /> Settings
                </a>
              </li>
              <li>
                <a href="#" class="flex items-center px-4 py-2 hover:bg-gray-100">
                  <HelpCircle class="mr-2 h-4 w-4" /> Support
                </a>
              </li>
            </ul>
            <hr class="mx-2 text-gray-300" />
            <a
              href="#"
              v-on:click="logoutUser()"
              class="block px-4 py-2 text-sm text-red-600 hover:bg-gray-100 flex items-center"
            >
              <LogOut class="mr-2 h-4 w-4" /> Log out
            </a>
          </div>
        </div>
      </div>
    </div>
  </header>
</template>

<script setup>
import { ref, defineProps, onMounted, onBeforeUnmount } from 'vue'
import {logoutUser} from '@/services/api.js'
import {
  Bell,
  Menu,
  Search,
  ChevronDown,
  User,
  Settings,
  LogOut,
  HelpCircle,
} from 'lucide-vue-next'
import NotificationDropdown from '@/components/NotificationDropdown.vue'

defineProps({
  onMenuClick: Function,
  activeTab: String,
})

const dropdownOpen = ref(false)
const notifications = ref(3)
const dropdownRef = ref(null)

const toggleDropdown = () => {
  dropdownOpen.value = !dropdownOpen.value
}

const handleClickOutside = (e) => {
  if (dropdownRef.value && !dropdownRef.value.contains(e.target)) {
    dropdownOpen.value = false
  }
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
})

onBeforeUnmount(() => {
  document.removeEventListener('click', handleClickOutside)
})
</script>
