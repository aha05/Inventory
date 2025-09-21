// src/services/api.js
import axios from 'axios'

// Create an Axios instance
const api = axios.create({
    baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000', // Django backend API URL
    headers: {
        'Content-Type': 'application/json',
    },
})

// Example: Login
export const loginUser = (email, password) => {
    return api.post('/auth/login/', { email, password })
}


export const ProductAPI = {
    list: () => api.get('/product-stocks/'), // Get all products
    create: (product) => api.post('/products/', product), // Add product
    update: (id, product) => api.put(`/products/${id}/`, product), // Update product
    delete: (id) => api.delete(`/products/${id}/`), // Delete product
}

export const CategoryAPI = {
    list: () => api.get('/categories/'),
    create: (product) => api.post('/categories/', product),
    update: (id, product) => api.put(`/categories/${id}/`, product),
    delete: (id) => api.delete(`/categories/${id}/`),
}

export const UnitOfMeasureAPI = {
    list: () => api.get('/unit-of-measures/'),
    create: (unitOfMeasure) => api.post('/unit-of-measures/', unitOfMeasure),
    update: (id, unitOfMeasure) => api.put(`/unit-of-measures/${id}/`, unitOfMeasure),
    delete: (id) => api.delete(`/unit-of-measures/${id}/`),
}

export const BrandAPI = {
    list: () => api.get('/brands/'),
    create: (brand) => api.post('/brands/', brand),
    update: (id, brand) => api.put(`/brands/${id}/`, brand),
    delete: (id) => api.delete(`/brands/${id}/`),
}

export const WarehouseAPI = {
    list: () => api.get('/inventories/warehouses/'),
    create: (brand) => api.post('/inventories/warehouses/', brand),
    update: (id, brand) => api.put(`/inventories/warehouses/${id}/`, brand),
    delete: (id) => api.delete(`/inventories/warehouses/${id}/`),
}
export const PurchaseAPI = {
    list: () => api.get('/orders/purchases/'),
    create: (brand) => api.post('/orders/purchases/', brand),
    update: (id, brand) => api.put(`/orders/purchases/${id}/`, brand),
    delete: (id) => api.delete(`/orders/purchases/${id}/`),
}

export const PurchaseItemsAPI = {
    list: () => api.get('/orders/purchase-items/'),
    create: (brand) => api.post('/orders/purchase-items/', brand),
    update: (id, brand) => api.put(`/orders/purchase-items/${id}/`, brand),
    delete: (id) => api.delete(`/orders/purchase-items/${id}/`),
}

export const SupplierAPI = {
    list: () => api.get('/orders/suppliers/'),
    create: (brand) => api.post('/orders/suppliers/', brand),
    update: (id, brand) => api.put(`/orders/suppliers/${id}/`, brand),
    delete: (id) => api.delete(`/orders/suppliers/${id}/`),
}

export const SalesAPI = {
    list: () => api.get('/orders/sales/'),
    create: (sales) => api.post('/orders/sales/', sales),
    update: (id, sales) => api.put(`/orders/sales/${id}/`, sales),
    delete: (id) => api.delete(`/orders/sales/${id}/`),
}

export const SalesItemsAPI = {
    list: () => api.get('/orders/sales-items/'),
    create: (brand) => api.post('/orders/sales-items/', brand),
    update: (id, brand) => api.put(`/orders/sales-items/${id}/`, brand),
    delete: (id) => api.delete(`/orders/sales-items/${id}/`),
}

export const CustomerAPI = {
    list: () => api.get('/orders/customers/'),
    create: (brand) => api.post('/orders/customers/', brand),
    update: (id, brand) => api.put(`/orders/customers/${id}/`, brand),
    delete: (id) => api.delete(`/orders/customers/${id}/`),
}

export const ReportsAPI = {
    inventory: () => api.get('/reports/inventory/'),
    sales: () => api.get('/reports/sales/'),
    purchases: () => api.get('/reports/purchases/'),
    movement: () => api.get('/reports/movement/'),
    pnl: () => api.get('/reports/pnl/'),
    dashboard: () => api.get('/reports/pnl/'),

}


// Automatically attach token to headers if present
// api.interceptors.request.use((config) => {
//   const token = localStorage.getItem('token')
//   if (token) {
//     config.headers.Authorization = `Bearer ${token}`
//   }
//   return config
// })

export default api
