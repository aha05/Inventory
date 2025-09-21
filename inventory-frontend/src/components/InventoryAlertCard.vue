<template>
  <div
    class="bg-white rounded-2xl shadow-md hover:shadow-lg transition-shadow duration-300 p-4 flex items-center justify-between"
  >
    <!-- Icon Section -->
    <div class="flex items-center justify-center w-12 h-12 rounded-full bg-red-100 text-red-600">
      <svg
        xmlns="http://www.w3.org/2000/svg"
        class="h-7 w-7"
        fill="none"
        viewBox="0 0 24 24"
        stroke="currentColor"
        stroke-width="2"
      >
        <path
          stroke-linecap="round"
          stroke-linejoin="round"
          d="M12 9v2m0 4h.01M5.07 19h13.86a1 1 0 00.9-1.45l-6.93-12a1 1 0 00-1.74 0l-6.93 12A1 1 0 005.07 19z"
        />
      </svg>
    </div>

    <!-- Text Section -->
    <div class="flex-1 ml-4">
      <h3 class="text-lg font-semibold text-gray-800">Inventory Alerts</h3>
      <p class="text-sm text-gray-500">Expired or soon-to-expire products</p>
    </div>

    <!-- Count Badge -->
    <div class="bg-red-500 text-white rounded-full mx-3 px-2 py-1 text-sm font-bold shadow-md">
      {{ alertCount }}
    </div>
  </div>
</template>

<script>
export default {
  name: 'InventoryAlertCard',
  props: {
    alertCount: {
      type: Number,
      default: 12, // Example value
    },
  },
}
</script>
