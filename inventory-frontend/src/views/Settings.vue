<template>
  <div class="min-h-screen bg-background">
    <div class="container mx-auto px-6 py-8 max-w-4xl">
      <div class="mb-8">
        <h1 class="text-3xl font-bold text-foreground mb-2">Settings</h1>
        <p class="text-muted-foreground">Configure your inventory management system</p>
      </div>

      <div class="space-y-12">
        <!-- General Settings -->
        <section>
          <h2 class="text-xl font-semibold text-foreground mb-6 pb-2 border-b border-border">
            General Settings
          </h2>
          <div class="space-y-6">
            <div class="grid grid-cols-1 md:grid-cols-2 gap-x-8 gap-y-6">
              <div class="flex items-center justify-between">
                <label class="text-sm font-medium" for="company-name">Company Name</label>
                <input id="company-name" v-model="generalSettings.companyName" class="w-64" />
              </div>

              <div class="flex items-center justify-between">
                <label class="text-sm font-medium" for="company-email">Email</label>
                <input
                  id="company-email"
                  type="email"
                  v-model="generalSettings.email"
                  class="w-64"
                />
              </div>

              <div class="flex items-center justify-between">
                <label class="text-sm font-medium" for="company-phone">Phone</label>
                <input id="company-phone" v-model="generalSettings.phone" class="w-64" />
              </div>

              <div class="flex items-center justify-between">
                <label class="text-sm font-medium" for="currency">Currency</label>
                <select v-model="generalSettings.currency" class="w-64">
                  <option value="USD">USD - US Dollar</option>
                  <option value="EUR">EUR - Euro</option>
                  <option value="GBP">GBP - British Pound</option>
                  <option value="CAD">CAD - Canadian Dollar</option>
                </select>
              </div>

              <div class="flex items-center justify-between">
                <label class="text-sm font-medium" for="timezone">Timezone</label>
                <select v-model="generalSettings.timezone" class="w-64">
                  <option value="America/New_York">Eastern Time</option>
                  <option value="America/Chicago">Central Time</option>
                  <option value="America/Denver">Mountain Time</option>
                  <option value="America/Los_Angeles">Pacific Time</option>
                </select>
              </div>

              <div class="flex items-center justify-between">
                <label class="text-sm font-medium" for="language">Language</label>
                <select v-model="generalSettings.language" class="w-64">
                  <option value="English">English</option>
                  <option value="Spanish">Spanish</option>
                  <option value="French">French</option>
                  <option value="German">German</option>
                </select>
              </div>
            </div>

            <div class="flex items-start justify-between">
              <label class="text-sm font-medium pt-2" for="company-address">Address</label>
              <textarea
                id="company-address"
                v-model="generalSettings.address"
                rows="3"
                class="w-64"
              />
            </div>
          </div>
        </section>

        <!-- Inventory Settings -->
        <section>
          <h2 class="text-xl font-semibold text-foreground mb-6 pb-2 border-b border-border">
            Inventory Settings
          </h2>
          <div class="space-y-6">
            <div class="grid grid-cols-1 md:grid-cols-2 gap-x-8 gap-y-6">
              <div class="flex items-center justify-between">
                <div>
                  <label class="text-sm font-medium">Enable Stock Tracking</label>
                  <p class="text-xs text-muted-foreground">Track inventory levels automatically</p>
                </div>
                <input type="checkbox" v-model="inventorySettings.stockTracking" />
              </div>

              <div class="flex items-center justify-between">
                <div>
                  <label class="text-sm font-medium">Low Stock Alerts</label>
                  <p class="text-xs text-muted-foreground">Get notified when stock is low</p>
                </div>
                <input type="checkbox" v-model="inventorySettings.lowStockAlerts" />
              </div>

              <div class="flex items-center justify-between">
                <label class="text-sm font-medium" for="low-stock-threshold"
                  >Low Stock Threshold</label
                >
                <input
                  id="low-stock-threshold"
                  type="number"
                  v-model.number="inventorySettings.lowStockThreshold"
                  class="w-64"
                />
              </div>

              <div class="flex items-center justify-between">
                <label class="text-sm font-medium" for="default-unit">Default Unit</label>
                <select v-model="inventorySettings.defaultUnit" class="w-64">
                  <option v-for="unit in unitsOfMeasure" :key="unit" :value="unit">
                    {{ unit }}
                  </option>
                </select>
              </div>
            </div>
          </div>
        </section>

        <!-- Notifications -->
        <section>
          <h2 class="text-xl font-semibold text-foreground mb-6 pb-2 border-b border-border">
            Notifications
          </h2>
          <div class="space-y-6">
            <div class="grid grid-cols-1 md:grid-cols-2 gap-x-8 gap-y-6">
              <div class="flex items-center justify-between">
                <div>
                  <label class="text-sm font-medium">Email Notifications</label>
                  <p class="text-xs text-muted-foreground">Receive notifications via email</p>
                </div>
                <input type="checkbox" v-model="notifications.emailNotifications" />
              </div>

              <div class="flex items-center justify-between">
                <div>
                  <label class="text-sm font-medium">SMS Notifications</label>
                  <p class="text-xs text-muted-foreground">Receive notifications via SMS</p>
                </div>
                <input type="checkbox" v-model="notifications.smsNotifications" />
              </div>

              <div class="flex items-center justify-between">
                <div>
                  <label class="text-sm font-medium">Low Stock Alerts</label>
                  <p class="text-xs text-muted-foreground">Get notified when inventory is low</p>
                </div>
                <input type="checkbox" v-model="notifications.lowStockAlerts" />
              </div>
            </div>
          </div>
        </section>

        <!-- Product Settings -->
        <section>
          <h2 class="text-xl font-semibold text-foreground mb-6 pb-2 border-b border-border">
            Product Settings
          </h2>
          <div class="space-y-8">
            <div class="grid grid-cols-1 md:grid-cols-2 gap-x-8 gap-y-6">
              <div class="flex items-center justify-between">
                <div>
                  <label class="text-sm font-medium">Enable Barcodes</label>
                  <p class="text-xs text-muted-foreground">Use barcode scanning for products</p>
                </div>
                <input type="checkbox" v-model="productSettings.enableBarcodes" />
              </div>

              <div class="flex items-center justify-between">
                <div>
                  <label class="text-sm font-medium">Auto-generate SKU</label>
                  <p class="text-xs text-muted-foreground">Automatically create product SKUs</p>
                </div>
                <input type="checkbox" v-model="productSettings.autoGenerateSKU" />
              </div>
            </div>

            <!-- Manage Brands -->
            <div>
              <h3 class="text-lg font-medium text-foreground mb-4">Manage Brands</h3>
              <div class="flex gap-2 mb-2">
                <input
                  v-model="newBrand"
                  placeholder="Enter new brand name"
                  class="flex-1"
                  @keyup.enter="addBrand"
                />
                <button @click="addBrand" class="px-3 py-1 bg-gray-200 rounded">+</button>
              </div>
              <div class="flex flex-wrap gap-2">
                <span
                  v-for="brand in brands"
                  :key="brand"
                  class="px-3 py-1 bg-gray-200 rounded-full flex items-center gap-1"
                >
                  {{ brand }}
                  <button @click="removeBrand(brand)">x</button>
                </span>
              </div>
            </div>

            <!-- Manage Units -->
            <div>
              <h3 class="text-lg font-medium text-foreground mb-4">Manage Units of Measure</h3>
              <div class="flex gap-2 mb-2">
                <input
                  v-model="newUnit"
                  placeholder="Enter new unit of measure"
                  class="flex-1"
                  @keyup.enter="addUnit"
                />
                <button @click="addUnit" class="px-3 py-1 bg-gray-200 rounded">+</button>
              </div>
              <div class="flex flex-wrap gap-2">
                <span
                  v-for="unit in unitsOfMeasure"
                  :key="unit"
                  class="px-3 py-1 bg-gray-200 rounded-full flex items-center gap-1"
                >
                  {{ unit }}
                  <button @click="removeUnit(unit)">x</button>
                </span>
              </div>
            </div>
          </div>
        </section>

        <!-- Save Button -->
        <div class="flex justify-end pt-6 border-t border-border">
          <button @click="handleSaveSettings" class="bg-primary text-white px-6 py-2 rounded">
            Save All Settings
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const generalSettings = ref({
  companyName: 'Acme Corporation',
  email: 'info@acme.com',
  phone: '+1 (555) 123-4567',
  address: '123 Business St, City, State 12345',
  currency: 'USD',
  timezone: 'America/New_York',
  language: 'English',
})

const inventorySettings = ref({
  stockTracking: true,
  lowStockAlerts: true,
  lowStockThreshold: 10,
  defaultUnit: 'pieces',
})

const notifications = ref({
  emailNotifications: true,
  smsNotifications: false,
  lowStockAlerts: true,
})

const productSettings = ref({
  enableBarcodes: true,
  autoGenerateSKU: true,
})

const brands = ref(['Apple', 'Samsung', 'Nike', 'Adidas', 'Sony'])
const unitsOfMeasure = ref(['pieces', 'kg', 'liters', 'boxes', 'meters', 'pounds'])
const newBrand = ref('')
const newUnit = ref('')

const addBrand = () => {
  if (newBrand.value.trim() && !brands.value.includes(newBrand.value.trim())) {
    brands.value.push(newBrand.value.trim())
    newBrand.value = ''
  }
}
const removeBrand = (brand) => {
  brands.value = brands.value.filter((b) => b !== brand)
}

const addUnit = () => {
  if (newUnit.value.trim() && !unitsOfMeasure.value.includes(newUnit.value.trim())) {
    unitsOfMeasure.value.push(newUnit.value.trim())
    newUnit.value = ''
  }
}
const removeUnit = (unit) => {
  unitsOfMeasure.value = unitsOfMeasure.value.filter((u) => u !== unit)
}

const handleSaveSettings = () => {
  console.log('General:', generalSettings.value)
  console.log('Inventory:', inventorySettings.value)
  console.log('Notifications:', notifications.value)
  console.log('Product:', productSettings.value)
  console.log('Brands:', brands.value)
  console.log('Units of Measure:', unitsOfMeasure.value)
  alert('Settings saved successfully!')
}
</script>
