<template>
  <div class="flex">
    <AppSidebar />
    <div class="flex-1 ml-64 bg-gray-100 min-h-screen">
      <TopNavbar />
      <RouterView />
    </div>
  </div>
</template>

<script>
import AppSidebar from '@/components/AppSidebar.vue'
import TopNavbar from '@/components/TopNavbar.vue'

export default {
  components: { AppSidebar, TopNavbar }
}
</script>
