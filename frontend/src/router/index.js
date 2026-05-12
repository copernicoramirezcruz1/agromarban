import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: () => import('@/views/public/Home.vue'),
  },
  {
    path: '/marketplace',
    name: 'Marketplace',
    component: () => import('@/views/public/Marketplace.vue'),
  },
  {
    path: '/product/:slug',
    name: 'ProductDetail',
    component: () => import('@/views/public/ProductDetail.vue'),
    props: true,
  },
  {
    path: '/category/:slug',
    name: 'CategoryProducts',
    component: () => import('@/views/public/Marketplace.vue'),
    props: true,
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/auth/Login.vue'),
    meta: { guest: true },
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('@/views/auth/Register.vue'),
    meta: { guest: true },
  },
  {
    path: '/cart',
    name: 'Cart',
    component: () => import('@/views/buyer/Cart.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/checkout',
    name: 'Checkout',
    component: () => import('@/views/buyer/Checkout.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/orders',
    name: 'Orders',
    component: () => import('@/views/buyer/Orders.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/orders/:id',
    name: 'OrderDetail',
    component: () => import('@/views/buyer/OrderDetail.vue'),
    meta: { requiresAuth: true },
    props: true,
  },
  {
    path: '/wishlist',
    name: 'Wishlist',
    component: () => import('@/views/buyer/Wishlist.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/profile',
    name: 'Profile',
    component: () => import('@/views/buyer/Profile.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/chat',
    name: 'Chat',
    component: () => import('@/views/chat/ChatView.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/vendor/dashboard',
    name: 'VendorDashboard',
    component: () => import('@/views/vendor/Dashboard.vue'),
    meta: { requiresAuth: true, requiresVendor: true },
  },
  {
    path: '/vendor/products',
    name: 'VendorProducts',
    component: () => import('@/views/vendor/Products.vue'),
    meta: { requiresAuth: true, requiresVendor: true },
  },
  {
    path: '/vendor/orders',
    name: 'VendorOrders',
    component: () => import('@/views/vendor/Orders.vue'),
    meta: { requiresAuth: true, requiresVendor: true },
  },
  {
    path: '/vendor/register',
    name: 'VendorRegister',
    component: () => import('@/views/vendor/Register.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/admin',
    name: 'AdminDashboard',
    component: () => import('@/views/admin/Dashboard.vue'),
    meta: { requiresAuth: true, requiresAdmin: true },
  },
  {
    path: '/admin/users',
    name: 'AdminUsers',
    component: () => import('@/views/admin/Users.vue'),
    meta: { requiresAuth: true, requiresAdmin: true },
  },
  {
    path: '/admin/vendors',
    name: 'AdminVendors',
    component: () => import('@/views/admin/Vendors.vue'),
    meta: { requiresAuth: true, requiresAdmin: true },
  },
  {
    path: '/admin/products',
    name: 'AdminProducts',
    component: () => import('@/views/admin/Products.vue'),
    meta: { requiresAuth: true, requiresAdmin: true },
  },
  {
    path: '/admin/orders',
    name: 'AdminOrders',
    component: () => import('@/views/admin/Orders.vue'),
    meta: { requiresAuth: true, requiresAdmin: true },
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'NotFound',
    component: () => import('@/views/public/NotFound.vue'),
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) return savedPosition
    return { top: 0 }
  },
})

router.beforeEach((to, from, next) => {
  const authStore = useAuthStore()

  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next({ name: 'Login', query: { redirect: to.fullPath } })
    return
  }

  if (to.meta.guest && authStore.isAuthenticated) {
    next({ name: 'Home' })
    return
  }

  if (to.meta.requiresAdmin && !authStore.isAdmin) {
    next({ name: 'Home' })
    return
  }

  if (to.meta.requiresVendor && !authStore.isVendor) {
    next({ name: 'Home' })
    return
  }

  next()
})

export default router
