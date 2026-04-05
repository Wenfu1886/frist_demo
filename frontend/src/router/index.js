import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '@/stores/user'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/Login.vue')
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('@/views/Register.vue')
  },
  {
    path: '/',
    component: () => import('@/views/Layout.vue'),
    children: [
      {
        path: '',
        redirect: '/home'
      },
      {
        path: 'home',
        name: 'Home',
        component: () => import('@/views/Home.vue')
      },
      {
        path: 'baby',
        name: 'Baby',
        component: () => import('@/views/Baby.vue')
      },
      {
        path: 'growth',
        name: 'Growth',
        component: () => import('@/views/Growth.vue')
      },
      {
        path: 'feeding',
        name: 'Feeding',
        component: () => import('@/views/Feeding.vue')
      },
      {
        path: 'diary',
        name: 'Diary',
        component: () => import('@/views/Diary.vue')
      },
      {
        path: 'community',
        name: 'Community',
        component: () => import('@/views/Community.vue')
      },
      {
        path: 'profile',
        name: 'Profile',
        component: () => import('@/views/Profile.vue')
      }
    ],
    meta: { requiresAuth: true }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const userStore = useUserStore()
  if (to.meta.requiresAuth && !userStore.token) {
    next('/login')
  } else if ((to.path === '/login' || to.path === '/register') && userStore.token) {
    next('/home')
  } else {
    next()
  }
})

export default router
