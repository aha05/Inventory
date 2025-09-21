<script setup>
import { ref, provide, onMounted, onBeforeUnmount } from 'vue'

const props = defineProps({
  modelValue: [String, Number],
})

const emit = defineEmits(['update:modelValue'])

const isOpen = ref(false)
const selectedValue = ref(props.modelValue || '')

function toggleOpen() {
  isOpen.value = !isOpen.value
}

function selectValue(value) {
  selectedValue.value = value
  emit('update:modelValue', value)
  isOpen.value = false
}

provide('selectContext', {
  isOpen,
  selectedValue,
  toggleOpen,
  selectValue,
})

const selectRef = ref(null)

function handleClickOutside(event) {
  if (selectRef.value && !selectRef.value.contains(event.target)) {
    isOpen.value = false
  }
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
})

onBeforeUnmount(() => {
  document.removeEventListener('click', handleClickOutside)
})
</script>

<template>
  <div ref="selectRef" class="relative inline-block w-full">
    <slot />
  </div>
</template>
