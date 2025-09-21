import { createRouter, createWebHistory } from 'vue-router'
import Dashboard from '../views/Dashboard.vue'
import DefaultLayout from '@/layouts/DefaultLayout.vue'
import BlankLayout from '@/layouts/BlankLayout.vue'


const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      component: DefaultLayout,
      children: [
        { path: '', name: 'home', component: Dashboard }
      ]
    },
    {
      path: '/products',
      component: DefaultLayout,
      children: [
        { path: '', name: 'products', component: () => import('../views/product/Product.vue') }
      ]
    },
    {
      path: '/categories',
      component: DefaultLayout,
      children: [
        { path: '', name: 'categories', component: () => import('../views/category/Category.vue') }
      ]
    },
    {
      path: '/warehouses',
      component: DefaultLayout,
      children: [
        { path: '', name: 'warehouses', component: () => import('../views/warehouse/Warehouse.vue') }
      ]
    },
    {
      path: '/purchases',
      component: DefaultLayout,
      children: [
        { path: '', name: 'purchases', component: () => import('../views/purchase/Purchase.vue') }
      ]
    },
    {
      path: '/purchaseitems',
      component: DefaultLayout,
      children: [
        { path: '', name: 'purchaseitems', component: () => import('../views/purchase/purchase_items/PurchaseItems.vue') }
      ]
    },
    {
      path: '/suppliers',
      component: DefaultLayout,
      children: [
        { path: '', name: 'suppliers', component: () => import('../views/purchase/supplier/Suppliers.vue') }
      ]
    },
    {
      path: '/sales',
      component: DefaultLayout,
      children: [
        { path: '', name: 'sales', component: () => import('../views/sales/Sales.vue') }
      ]
    },
    {
      path: '/salesitems',
      component: DefaultLayout,
      children: [
        { path: '', name: 'salesitems', component: () => import('../views/sales/sales_items/SalesItems.vue') }
      ]
    },
    {
      path: '/customers',
      component: DefaultLayout,
      children: [
        { path: '', name: 'customers', component: () => import('../views/sales/customer/Customer.vue') }
      ]
    },
    {
      path: '/reports',
      component: DefaultLayout,
      children: [
        { path: '', name: 'reports', component: () => import('../views/report/Report.vue') }
      ]
    },
    {
      path: '/users',
      component: DefaultLayout,
      children: [
        { path: '', name: 'users', component: () => import('../views/users/Users.vue') }
      ]
    },
    {
      path: '/settings',
      component: DefaultLayout,
      children: [
        { path: '', name: 'settings', component: () => import('../views/Settings.vue') }
      ]
    },
    {
      path: '/login',
      component: BlankLayout,
      children: [
        { path: '', name: 'login', component: () => import('../views/Login.vue') }
      ]
    },
  ],
})

export default router
