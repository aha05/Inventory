<template>
  <textarea
    :id="id"
    :placeholder="placeholder"
    :rows="rows"
    :disabled="disabled"
    :value="modelValue"
    @input="$emit('update:modelValue', $event.target.value)"
    class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-300 focus:border-blue-500 transition"
  ></textarea>
</template>

<script setup>
defineProps({
  id: String,
  modelValue: String,
  placeholder: { type: String, default: '' },
  rows: { type: Number, default: 4 },
  disabled: { type: Boolean, default: false },
})
defineEmits(['update:modelValue'])
</script>
