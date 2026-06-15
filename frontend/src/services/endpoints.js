import api from './api'

export const authService = {
  login: (credentials) => api.post('/auth/login/', credentials),
  register: (data) => api.post('/auth/register/', data),
  getProfile: () => api.get('/auth/me/'),
  updateProfile: (data) => api.put('/auth/profile/', data),
  changePassword: (data) => api.put('/auth/change-password/', data),
}

export const productService = {
  list: (params) => api.get('/products/', { params }),
  get: (slug) => api.get(`/products/${slug}/`),
  create: (data) => api.post('/products/', data, {
    headers: { 'Content-Type': 'multipart/form-data' },
  }),
  update: (slug, data) => api.patch(`/products/${slug}/`, data, {
    headers: { 'Content-Type': 'multipart/form-data' },
  }),
  delete: (slug) => api.delete(`/products/${slug}/`),
  featured: () => api.get('/products/featured/'),
  myProducts: () => api.get('/products/my_products/'),
  related: (slug) => api.get(`/products/${slug}/related/`),
  approve: (slug) => api.post(`/products/${slug}/approve/`),
  reject: (slug, data) => api.post(`/products/${slug}/reject/`, data),
}

export const categoryService = {
  list: () => api.get('/products/categories/'),
  get: (slug) => api.get(`/products/categories/${slug}/`),
  products: (slug) => api.get(`/products/categories/${slug}/products/`),
}

export const cartService = {
  get: () => api.get('/orders/cart/'),
  add: (data) => api.post('/orders/cart/add/', data),
  updateItem: (data) => api.put('/orders/cart/update_item/', data),
  remove: (data) => api.delete('/orders/cart/remove/', { data }),
  clear: () => api.delete('/orders/cart/clear/'),
}

export const orderService = {
  list: (params) => api.get('/orders/', { params }),
  get: (id) => api.get(`/orders/${id}/`),
  create: (data) => api.post('/orders/', data),
  updateStatus: (id, data) => api.post(`/orders/${id}/update_status/`, data),
  vendorOrders: () => api.get('/orders/vendor_orders/'),
}

export const paymentService = {
  create: (data) => api.post('/payments/create_payment/', data),
  get: (id) => api.get(`/payments/${id}/`),
  uploadReceipt: (id, data) => api.post(`/payments/${id}/upload_receipt/`, data, {
    headers: { 'Content-Type': 'multipart/form-data' },
  }),
  verify: (id, data) => api.post(`/payments/${id}/verify/`, data),
  byOrder: (orderId) => api.get('/payments/by_order/', { params: { order_id: orderId } }),
}

export const reviewService = {
  list: (params) => api.get('/reviews/', { params }),
  create: (data) => api.post('/reviews/', data, {
    headers: { 'Content-Type': 'multipart/form-data' },
  }),
  helpful: (id) => api.post(`/reviews/${id}/helpful/`),
}

export const vendorService = {
  list: (params) => api.get('/vendors/', { params }),
  get: (id) => api.get(`/vendors/${id}/`),
  register: (data) => api.post('/vendors/register/', data, {
    headers: { 'Content-Type': 'multipart/form-data' },
  }),
  myProfile: () => api.get('/vendors/my_profile/'),
  updateProfile: (data) => api.put('/vendors/update_profile/', data),
  approve: (id) => api.post(`/vendors/${id}/approve/`),
  reject: (id, data) => api.post(`/vendors/${id}/reject/`, data),
  pending: () => api.get('/vendors/pending/'),
}

export const chatService = {
  conversations: () => api.get('/chat/'),
  createConversation: (data) => api.post('/chat/', data),
  messages: (id, params) => api.get(`/chat/${id}/messages/`, { params }),
  sendMessage: (id, data) => api.post(`/chat/${id}/send_message/`, data),
  markRead: (id) => api.post(`/chat/${id}/mark_read/`),
}

export const notificationService = {
  list: () => api.get('/notifications/'),
  markRead: (id) => api.post(`/notifications/${id}/mark_read/`),
  markAllRead: () => api.post('/notifications/mark_all_read/'),
  unreadCount: () => api.get('/notifications/unread_count/'),
}

export const wishlistService = {
  list: () => api.get('/products/wishlist/'),
  toggle: (productId) => api.post('/products/wishlist/toggle/', { product_id: productId }),
}

export const analyticsService = {
  dashboard: () => api.get('/analytics/dashboard/'),
  vendorStats: () => api.get('/analytics/vendor_stats/'),
  exportOrders: () => api.get('/analytics/export_orders/', { responseType: 'blob' }),
}

export const adminService = {
  users: (params) => api.get('/auth/admin/users/', { params }),
  userDetail: (id) => api.get(`/auth/admin/users/${id}/`),
  updateUser: (id, data) => api.put(`/auth/admin/users/${id}/`, data),
  blockUser: (id) => api.post(`/auth/admin/users/${id}/block/`),
}
