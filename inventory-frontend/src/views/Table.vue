<template>
  <div class="w-full">
    <div class="rounded-md border">
      <div class="overflow-x-auto">
        <table class="w-full">
          <thead>
            <tr class="border-b bg-gray-50">
              <th class="h-12 px-4 text-left font-medium text-gray-500">Product</th>
              <th class="h-12 px-4 text-left font-medium text-gray-500">SKU</th>
              <th class="h-12 px-4 text-left font-medium text-gray-500">Category</th>
              <th class="h-12 px-4 text-left font-medium text-gray-500">Price</th>
              <th class="h-12 px-4 text-left font-medium text-gray-500">Stock</th>
              <th class="h-12 px-4 text-left font-medium text-gray-500">Status</th>
              <th class="h-12 px-4 text-left font-medium text-gray-500">Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr
              v-for="product in products"
              :key="product.id"
              class="border-b transition-colors hover:bg-gray-50"
            >
              <!-- Product -->
              <td class="p-4">
                <div class="flex items-center gap-3">
                  <img
                    :src="product.thumbnail || '/placeholder.svg'"
                    :alt="product.name"
                    class="h-10 w-10 rounded-md object-cover"
                  />
                  <div class="font-medium">{{ product.name }}</div>
                </div>
              </td>

              <!-- SKU -->
              <td class="p-4 font-mono text-sm text-gray-500">{{ product.sku }}</td>

              <!-- Category -->
              <td class="p-4">{{ product.category }}</td>

              <!-- Price -->
              <td class="p-4 font-medium">{{ formatPrice(product.price) }}</td>

              <!-- Stock -->
              <td class="p-4">
                <span
                  :class="[product.stock === 0 ? 'text-red-600' : 'text-gray-900', 'font-medium']"
                >
                  {{ product.stock }}
                </span>
              </td>

              <!-- Status -->
              <td class="p-4">
                <span
                  :class="[
                    'px-2 py-1 text-xs font-semibold rounded-full',
                    statusClass(product.status),
                  ]"
                >
                  {{ product.status }}
                </span>
              </td>

              <!-- Actions Dropdown -->
              <td class="p-4 text-right">
                <Menu as="div" class="relative inline-block text-left">
                  <MenuButton
                    class="inline-flex items-center justify-center h-8 w-8 rounded-full hover:bg-gray-100 focus:outline-none"
                  >
                    <MoreVertical class="h-4 w-4" />
                  </MenuButton>

                  <Transition
                    enter="transition ease-out duration-100"
                    enter-from="transform opacity-0 scale-95"
                    enter-to="transform opacity-100 scale-100"
                    leave="transition ease-in duration-75"
                    leave-from="transform opacity-100 scale-100"
                    leave-to="transform opacity-0 scale-95"
                  >
                    <MenuItems
                      class="absolute right-0 mt-2 w-40 z-50 origin-top-right bg-white border border-gray-200 rounded-md shadow-lg focus:outline-none"
                    >
                      <div class="py-1">
                        <MenuItem>
                          <button
                            @click="$emit('edit', product)"
                            class="w-full flex items-center px-4 py-2 text-sm text-gray-700 hover:bg-gray-100"
                          >
                            <Edit class="mr-2 h-4 w-4" /> Edit
                          </button>
                        </MenuItem>
                        <MenuItem>
                          <button
                            @click="$emit('reorder', product)"
                            class="w-full flex items-center px-4 py-2 text-sm text-gray-700 hover:bg-gray-100"
                          >
                            <Move class="mr-2 h-4 w-4" /> Reorder
                          </button>
                        </MenuItem>
                        <MenuItem>
                          <button
                            @click="$emit('delete', product)"
                            class="w-full flex items-center px-4 py-2 text-sm text-red-600 hover:bg-red-50"
                          >
                            <Trash2 class="mr-2 h-4 w-4" /> Delete
                          </button>
                        </MenuItem>
                      </div>
                    </MenuItems>
                  </Transition>
                </Menu>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { Menu, MenuButton, MenuItems, MenuItem, Transition } from '@headlessui/vue'
import { MoreVertical, Edit, Move, Trash2 } from 'lucide-vue-next'

const props = defineProps({
  products: {
    type: Array,
    default: () => [
      {
        id: '1',
        name: 'Wireless Headphones',
        thumbnail: '/wireless-headphones.png',
        sku: 'WH-001',
        category: 'Electronics',
        price: 99.99,
        stock: 25,
        status: 'Active',
      },
      {
        id: '2',
        name: 'Coffee Mug',
        thumbnail: '/simple-coffee-mug.png',
        sku: 'CM-002',
        category: 'Kitchen',
        price: 14.99,
        stock: 0,
        status: 'Inactive',
      },
      {
        id: '3',
        name: 'Notebook Set',
        thumbnail: '/notebook-set.png',
        sku: 'NB-003',
        category: 'Stationery',
        price: 24.99,
        stock: 12,
        status: 'Draft',
      },
      {
        id: '4',
        name: 'Bluetooth Speaker',
        thumbnail: '/bluetooth-speaker.png',
        sku: 'BS-004',
        category: 'Electronics',
        price: 79.99,
        stock: 8,
        status: 'Active',
      },
      {
        id: '5',
        name: 'Desk Lamp',
        thumbnail: '/modern-desk-lamp.png',
        sku: 'DL-005',
        category: 'Furniture',
        price: 45.99,
        stock: 15,
        status: 'Active',
      },
    ],
  },
})

/** Format price as USD */
const formatPrice = (price) => {
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
  }).format(price)
}

/** Badge classes by status */
const statusClass = (status) => {
  return {
    Active: 'bg-green-100 text-green-800',
    Draft: 'bg-gray-100 text-gray-800',
    Inactive: 'bg-red-100 text-red-800',
  }[status]
}
</script>
