<template>
  <div class="my-3 min-h-screen flex items-center justify-center bg-white px-4">
    <!-- Container -->
    <div class="w-full max-w-md bg-white rounded-2xl shadow-2xl border border-gray-200 p-8">
      <!-- Logo -->
      <div class="flex flex-col items-center space-y-4 mb-8">
        <div
          class="w-16 h-16 bg-gradient-to-br from-blue-600 to-indigo-600 rounded-2xl flex items-center justify-center shadow-lg"
        >
          <Package class="w-8 h-8 text-white" />
        </div>
        <div class="text-center">
          <h1 class="text-2xl font-bold text-gray-900">InventoryPro</h1>
          <p class="text-sm text-gray-600 mt-1">Sign in to your account</p>
        </div>
      </div>

      <!-- Form -->
      <form @submit.prevent="handleSubmit" class="space-y-5">
        <!-- Username -->
        <div>
          <label for="username" class="block text-sm font-medium text-gray-700 mb-1">Username</label>
          <div class="relative">
            <User class="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" />
            <input
              id="username"
              type="test"
              placeholder="Enter your username"
              v-model="username"
              :class="[
                'pl-10 w-full h-12 border rounded-lg bg-white text-gray-900 focus:ring-2 focus:border-blue-500 focus:ring-blue-500 outline-none',
                errors.username
                  ? 'border-red-500 focus:ring-red-500 focus:border-red-500'
                  : 'border-gray-300',
              ]"
            />
          </div>
          <p v-if="errors.username" class="text-sm text-red-600 mt-1">{{ errors.username }}</p>
        </div>

        <!-- Password -->
        <div>
          <label for="password" class="block text-sm font-medium text-gray-700 mb-1"
            >Password</label
          >
          <div class="relative">
            <Lock class="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" />
            <input
              id="password"
              type="password"
              placeholder="Enter your password"
              v-model="password"
              :class="[
                'pl-10 w-full h-12 border rounded-lg bg-white text-gray-900 focus:ring-2 focus:border-blue-500 focus:ring-blue-500 outline-none',
                errors.password
                  ? 'border-red-500 focus:ring-red-500 focus:border-red-500'
                  : 'border-gray-300',
              ]"
            />
          </div>
          <p v-if="errors.password" class="text-sm text-red-600 mt-1">{{ errors.password }}</p>
        </div>

        <!-- Remember Me / Forgot password -->
        <div class="flex items-center justify-between">
          <label class="flex items-center space-x-2 text-sm text-gray-600 cursor-pointer">
            <input type="checkbox" v-model="rememberMe" class="w-4 h-4 border-gray-300 rounded" />
            <span>Remember me</span>
          </label>
          <a href="#" class="text-sm text-blue-600 hover:text-blue-700 font-medium"
            >Forgot password?</a
          >
        </div>

        <!-- Submit Button -->
        <button
          type="submit"
          class="w-full h-12 bg-blue-600 hover:bg-blue-700 text-white font-medium rounded-lg transition-colors duration-200 shadow-lg hover:shadow-xl"
        >
          Sign In
        </button>

        <!-- Sign Up -->
        <!-- <p class="text-center text-sm text-gray-600 mt-4">
          Don't have an account?
          <a href="#" class="text-blue-600 hover:text-blue-700 font-medium">Sign up</a>
        </p> -->
      </form>
    </div>
  </div>
</template>

<script setup lang="ts">
import { loginUser } from '@/services/api.js'
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { User, Lock, Package } from 'lucide-vue-next'

const router = useRouter()
const username = ref('')
const password = ref('')
const rememberMe = ref(false)
const errors = reactive<{ username?: string; password?: string }>({})

function validateForm() {
  errors.username = ''
  errors.password = ''

  if (!username.value) {
    errors.username = 'Username is required'
  } else if (!/^[a-zA-Z0-9_]{3,20}$/.test(username.value)) {
    errors.username = 'Please enter a valid username address'
  }

  if (!password.value) {
    errors.password = 'Password is required'
  } else if (password.value.length < 4) {
    errors.password = 'Password must be at least 4 characters'
  }

  return !errors.username && !errors.password
}

async function handleSubmit() {
  if (validateForm()) {
    try {
      await loginUser({
        username: username.value,
        password: password.value
      })
      router.push('/')
    } catch (error) {
      console.error('Login failed', error)
    }
  }
}


</script>
