// router/index.js
import { createRouter, createWebHistory } from 'vue-router'
import DefaultLayout from '@/layouts/DefaultLayout.vue'
import BlankLayout from '@/layouts/BlankLayout.vue'
import Dashboard from '../views/Dashboard.vue'

// Define routes
const routes = [
  {
    path: '/',
    component: DefaultLayout,
    children: [
      { path: '', name: 'home', component: Dashboard, meta: { requiresAuth: true } },
    ],
  },
  {
    path: '/products',
    component: DefaultLayout,
    children: [
      {
        path: '',
        name: 'products',
        component: () => import('../views/product/Product.vue'),
        meta: { requiresAuth: true },
      },
    ],
  },
  {
    path: '/categories',
    component: DefaultLayout,
    children: [
      {
        path: '',
        name: 'categories',
        component: () => import('../views/category/Category.vue'),
        meta: { requiresAuth: true },
      },
    ],
  },
  {
    path: '/warehouses',
    component: DefaultLayout,
    children: [
      {
        path: '',
        name: 'warehouses',
        component: () => import('../views/warehouse/Warehouse.vue'),
        meta: { requiresAuth: true },
      },
    ],
  },
  {
    path: '/purchases',
    component: DefaultLayout,
    children: [
      {
        path: '',
        name: 'purchases',
        component: () => import('../views/purchase/Purchase.vue'),
        meta: { requiresAuth: true },
      },
    ],
  },
  {
    path: '/purchaseitems',
    component: DefaultLayout,
    children: [
      {
        path: '',
        name: 'purchaseitems',
        component: () => import('../views/purchase/purchase_items/PurchaseItems.vue'),
        meta: { requiresAuth: true },
      },
    ],
  },
  {
    path: '/suppliers',
    component: DefaultLayout,
    children: [
      { path: '', name: 'suppliers', component: () => import('../views/purchase/supplier/Suppliers.vue'), meta: { requiresAuth: true } },
    ],
  },
  {
    path: '/sales',
    component: DefaultLayout,
    children: [
      { path: '', name: 'sales', component: () => import('../views/sales/Sales.vue'), meta: { requiresAuth: true } },
    ],
  },
  {
    path: '/salesitems',
    component: DefaultLayout,
    children: [
      { path: '', name: 'salesitems', component: () => import('../views/sales/sales_items/SalesItems.vue'), meta: { requiresAuth: true } },
    ],
  },
  {
    path: '/customers',
    component: DefaultLayout,
    children: [
      { path: '', name: 'customers', component: () => import('../views/sales/customer/Customer.vue'), meta: { requiresAuth: true } },
    ],
  },
  {
    path: '/reports',
    component: DefaultLayout,
    children: [
      { path: '', name: 'reports', component: () => import('../views/report/Report.vue'), meta: { requiresAuth: true } },
    ],
  },
  {
    path: '/users',
    component: DefaultLayout,
    children: [
      { path: '', name: 'users', component: () => import('../views/users/Users.vue'), meta: { requiresAuth: true } },
    ],
  },
  {
    path: '/settings',
    component: DefaultLayout,
    children: [
      { path: '', name: 'settings', component: () => import('../views/Settings.vue'), meta: { requiresAuth: true } },
    ],
  },
  {
    path: '/login',
    component: BlankLayout,
    children: [
      { path: '', name: 'login', component: () => import('../views/Login.vue') },
    ],
  },
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
})

router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('access_token')

  if (to.meta.requiresAuth && !token) {
    next({ name: 'login' })
  } else if (to.name === 'login' && token) {
    next({ name: 'home' })
  } else {
    next()
  }
})

export default router
