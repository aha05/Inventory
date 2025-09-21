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
        <!-- Email -->
        <div>
          <label for="email" class="block text-sm font-medium text-gray-700 mb-1">Email</label>
          <div class="relative">
            <Mail class="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" />
            <input
              id="email"
              type="email"
              placeholder="Enter your email"
              v-model="email"
              :class="[
                'pl-10 w-full h-12 border rounded-lg bg-white text-gray-900 focus:ring-2 focus:border-blue-500 focus:ring-blue-500 outline-none',
                errors.email
                  ? 'border-red-500 focus:ring-red-500 focus:border-red-500'
                  : 'border-gray-300',
              ]"
            />
          </div>
          <p v-if="errors.email" class="text-sm text-red-600 mt-1">{{ errors.email }}</p>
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
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { Mail, Lock, Package } from 'lucide-vue-next'

const router = useRouter()
const email = ref('')
const password = ref('')
const rememberMe = ref(false)
const errors = reactive<{ email?: string; password?: string }>({})

function validateForm() {
  errors.email = ''
  errors.password = ''

  if (!email.value) {
    errors.email = 'Email is required'
  } else if (!/\S+@\S+\.\S+/.test(email.value)) {
    errors.email = 'Please enter a valid email address'
  }

  if (!password.value) {
    errors.password = 'Password is required'
  } else if (password.value.length < 6) {
    errors.password = 'Password must be at least 6 characters'
  }

  return !errors.email && !errors.password
}

function handleSubmit() {
  if (validateForm()) {
    console.log('Login attempt:', {
      email: email.value,
      password: password.value,
      rememberMe: rememberMe.value,
    })
    router.push('/')
  }
}
</script>
