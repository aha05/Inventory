<template>
  <input
    :id="id"
    :type="type"
    :placeholder="placeholder"
    :value="modelValue"
    :disabled="disabled"
    @input="$emit('update:modelValue', $event.target.value)"
    :class="[
      'w-full px-3 py-2 border border-gray-300 text-sm rounded-md focus:outline-none focus:ring-2 focus:ring-blue-300 focus:border-blue-500 transition',
      className,
    ]"
  />
</template>

<script setup>
defineProps({
  id: String,
  modelValue: [String, Number],
  placeholder: String,
  type: { type: String, default: 'text' },
  disabled: { type: Boolean, default: false },
  className: { type: String, default: '' },
})
defineEmits(['update:modelValue'])
</script>
