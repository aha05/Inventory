<template>
  <div class="relative" data-dropdown>
    <!-- Bell Icon Button -->
    <button
      ref="notificationButton"
      @click="toggleDropdown"
      class="relative p-2 text-gray-400 hover:text-gray-600 hover:bg-gray-100 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
      aria-haspopup="true"
      :aria-expanded="isOpen"
      aria-label="Notifications"
    >
      <BellIcon class="w-6 h-6" />
      <span
        v-if="unreadCount > 0"
        class="absolute -top-1 -right-1 bg-red-500 text-white text-xs font-bold rounded-full h-5 w-5 flex items-center justify-center"
      >
        {{ unreadCount > 99 ? '99+' : unreadCount }}
      </span>
    </button>

    <!-- Dropdown -->
    <transition
      enter-active-class="transition ease-out duration-200"
      enter-from-class="opacity-0 scale-95"
      enter-to-class="opacity-100 scale-100"
      leave-active-class="transition ease-in duration-150"
      leave-from-class="opacity-100 scale-100"
      leave-to-class="opacity-0 scale-95"
    >
      <div
        v-if="isOpen"
        ref="dropdownPanel"
        class="absolute right-0 mt-2 w-80 sm:w-96 bg-white rounded-xl shadow-lg border border-gray-200 z-50"
        role="menu"
        aria-orientation="vertical"
      >
        <!-- Header -->
        <div class="px-4 py-3 border-b border-gray-100 flex items-center justify-between">
          <h3 class="text-lg font-semibold text-gray-900">Notifications</h3>
          <button
            @click="markAllAsRead"
            class="text-sm text-blue-600 hover:text-blue-800 font-medium focus:outline-none"
            :disabled="unreadCount === 0"
            :class="{ 'opacity-50 cursor-not-allowed': unreadCount === 0 }"
          >
            Mark all as read
          </button>
        </div>

        <!-- Notification List -->
        <div class="max-h-96 overflow-y-auto">
          <div v-if="notifications.length === 0" class="px-4 py-8 text-center text-gray-500">
            <BellIcon class="w-12 h-12 mx-auto mb-3 text-gray-300" />
            <p class="text-sm">No notifications yet</p>
          </div>

          <div v-else>
            <div
              v-for="notification in visibleNotifications"
              :key="notification.id"
              @click="markAsRead(notification.id)"
              class="px-4 py-3 cursor-pointer transition-colors duration-200 border-b border-gray-50 last:border-b-0 hover:bg-gray-50"
              :class="{
                'bg-blue-50 border-l-4 border-l-blue-500': !notification.read,
                'bg-white': notification.read
              }"
              role="menuitem"
              tabindex="0"
              @keydown.enter="markAsRead(notification.id)"
              @keydown.space.prevent="markAsRead(notification.id)"
            >
              <div class="flex items-start space-x-3">
                <!-- Icon -->
                <div
                  class="w-8 h-8 rounded-full flex items-center justify-center flex-shrink-0"
                  :class="getIconBgColor(notification.type)"
                >
                  <component :is="getIcon(notification.type)" class="w-4 h-4" :class="getIconColor(notification.type)" />
                </div>

                <!-- Content -->
                <div class="flex-1 min-w-0">
                  <p class="text-sm text-gray-900" :class="{ 'font-semibold': !notification.read }">
                    {{ notification.title }}
                  </p>
                  <p class="text-sm text-gray-600 mt-1 leading-relaxed">{{ notification.message }}</p>
                  <p class="text-xs text-gray-400 mt-2">{{ formatTimestamp(notification.timestamp) }}</p>
                </div>

                <!-- Unread Indicator -->
                <div
                  v-if="!notification.read"
                  class="w-2 h-2 bg-blue-500 rounded-full flex-shrink-0 mt-1"
                  aria-label="Unread notification"
                ></div>
              </div>
            </div>
          </div>
        </div>

        <!-- Footer -->
        <div class="px-4 py-3 border-t border-gray-100 bg-gray-50 rounded-b-xl">
          <button
            @click="toggleShowAll"
            v-if="notifications.length > maxVisible"
            class="w-full text-sm text-blue-600 hover:text-blue-800 font-medium text-center focus:outline-none"
          >
            {{ showAll ? 'Show less' : 'Show all notifications' }}
          </button>
        </div>
      </div>
    </transition>

    <!-- Backdrop -->
    <div
      v-if="isOpen"
      @click="closeDropdown"
      class="fixed inset-0 z-40"
      aria-hidden="true"
    ></div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, nextTick } from 'vue'
import {
  Bell as BellIcon,
  CheckCircle as CheckCircleIcon,
  AlertTriangle as AlertTriangleIcon,
  Info as InfoIcon,
  User as UserIcon
} from 'lucide-vue-next'

// Refs and State
const isOpen = ref(false)
const showAll = ref(false)
const maxVisible = 3
const notificationButton = ref(null)
const dropdownPanel = ref(null)

const notifications = ref([
  {
    id: 1,
    type: 'success',
    title: 'Payment Successful',
    message: 'Your payment of $299.00 has been processed.',
    timestamp: new Date(Date.now() - 5 * 60 * 1000),
    read: false
  },
  {
    id: 2,
    type: 'warning',
    title: 'Storage Almost Full',
    message: 'Your storage is 85% full. Consider upgrading.',
    timestamp: new Date(Date.now() - 2 * 60 * 60 * 1000),
    read: false
  },
  {
    id: 3,
    type: 'info',
    title: 'Update Available',
    message: 'A system update is ready to install.',
    timestamp: new Date(Date.now() - 24 * 60 * 60 * 1000),
    read: true
  },
  {
    id: 4,
    type: 'user',
    title: 'New User Joined',
    message: 'A new user has joined your team.',
    timestamp: new Date(Date.now() - 48 * 60 * 60 * 1000),
    read: true
  },
  {
    id: 5,
    type: 'success',
    title: 'Backup Complete',
    message: 'Your backup was completed successfully.',
    timestamp: new Date(Date.now() - 72 * 60 * 60 * 1000),
    read: true
  }
])

// Computed properties
const unreadCount = computed(() => notifications.value.filter(n => !n.read).length)

const visibleNotifications = computed(() => {
  return showAll.value ? notifications.value : notifications.value.slice(0, maxVisible)
})

// Methods
const toggleDropdown = () => { isOpen.value = !isOpen.value }
const closeDropdown = () => { isOpen.value = false }
const toggleShowAll = () => { showAll.value = !showAll.value }

const markAsRead = (id) => {
  const n = notifications.value.find(n => n.id === id)
  if (n && !n.read) n.read = true
}

const markAllAsRead = () => {
  notifications.value.forEach(n => n.read = true)
}

const getIcon = (type) => ({
  success: CheckCircleIcon,
  warning: AlertTriangleIcon,
  info: InfoIcon,
  user: UserIcon
})[type] || InfoIcon

const getIconColor = (type) => ({
  success: 'text-green-600',
  warning: 'text-yellow-600',
  info: 'text-blue-600',
  user: 'text-purple-600'
})[type] || 'text-gray-600'

const getIconBgColor = (type) => ({
  success: 'bg-green-100',
  warning: 'bg-yellow-100',
  info: 'bg-blue-100',
  user: 'bg-purple-100'
})[type] || 'bg-gray-100'

const formatTimestamp = (timestamp) => {
  const now = new Date()
  const diff = now - timestamp
  const minutes = Math.floor(diff / (1000 * 60))
  const hours = Math.floor(diff / (1000 * 60 * 60))
  const days = Math.floor(diff / (1000 * 60 * 60 * 24))

  if (minutes < 1) return 'Just now'
  if (minutes < 60) return `${minutes}m ago`
  if (hours < 24) return `${hours}h ago`
  if (days < 7) return `${days}d ago`
  return timestamp.toLocaleDateString()
}

// Handle escape/click-outside
const handleEscape = (e) => {
  if (e.key === 'Escape') closeDropdown()
}

const handleClickOutside = (e) => {
  if (
    isOpen.value &&
    !dropdownPanel.value?.contains(e.target) &&
    !notificationButton.value?.contains(e.target)
  ) {
    closeDropdown()
  }
}

onMounted(() => {
  document.addEventListener('keydown', handleEscape)
  document.addEventListener('click', handleClickOutside)
})

onUnmounted(() => {
  document.removeEventListener('keydown', handleEscape)
  document.removeEventListener('click', handleClickOutside)
})
</script>

<style scoped>
.overflow-y-auto::-webkit-scrollbar {
  width: 6px;
}
.overflow-y-auto::-webkit-scrollbar-track {
  background: #f1f5f9;
}
.overflow-y-auto::-webkit-scrollbar-thumb {
  background: #cbd5e1;
  border-radius: 3px;
}
.overflow-y-auto::-webkit-scrollbar-thumb:hover {
  background: #94a3b8;
}
</style>
