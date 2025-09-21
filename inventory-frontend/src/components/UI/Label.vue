<template>
  <label :for="forId" class="block text-sm font-medium text-gray-700 mb-2">
    <span
      ><slot name="main">{{ mainText }}</slot></span
    >
    <span class="text-sm text-red-500"
      ><slot name="note">{{" " + noteText }}</slot></span
    >
  </label>
</template>

<script setup>
defineProps({
  forId: String,
  mainText: { type: String, default: '' },
  noteText: { type: String, default: '' },
})
</script>
