<template>
  <div class="bg-white rounded-2xl shadow-md p-6 space-y-4 w-full max-w-md">
    <h3 class="text-lg font-semibold text-gray-800 mb-4">Progress</h3>

    <div>
      <div class="flex justify-between mb-1 text-sm font-medium text-gray-700">
        <span>Sales Target</span>
        <span>75%</span>
      </div>
      <div class="w-full bg-gray-200 rounded-full h-2">
        <div class="bg-blue-600 h-2 rounded-full" style="width: 75%"></div>
      </div>
    </div>

    <div>
      <div class="flex justify-between mb-1 text-sm font-medium text-gray-700">
        <span>Stock Replenishment</span>
        <span>40%</span>
      </div>
      <div class="w-full bg-gray-200 rounded-full h-2">
        <div class="bg-green-600 h-2 rounded-full" style="width: 40%"></div>
      </div>
    </div>

    <div>
      <div class="flex justify-between mb-1 text-sm font-medium text-gray-700">
        <span>Stock Replenishment</span>
        <span>30%</span>
      </div>
      <div class="w-full bg-gray-200 rounded-full h-2">
        <div class="bg-yellow-400 h-2 rounded-full" style="width: 30%"></div>
      </div>
    </div>
    <div>
      <div class="flex justify-between mb-1 text-sm font-medium text-gray-700">
        <span>Stock Replenishment</span>
        <span>20%</span>
      </div>
      <div class="w-full bg-gray-200 rounded-full h-2">
        <div class="bg-red-600 h-2 rounded-full" style="width: 20%"></div>
      </div>
    </div>
  </div>
</template>

<script setup>
// You can pass these as props for dynamic values if needed
</script>
