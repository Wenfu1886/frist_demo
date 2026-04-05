import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { getUserInfo, login, register } from '@/api/user'
import { ElMessage } from 'element-plus'

export const useUserStore = defineStore('user', () => {
  const token = ref(localStorage.getItem('token') || '')
  const userInfo = ref(null)
  const babies = ref([])

  const defaultAvatar = 'https://api.dicebear.com/7.x/avataaars/svg?seed=user&backgroundColor=c0aede'

  const isLoggedIn = computed(() => !!token.value)

  async function loginAction(form) {
    try {
      const res = await login(form)
      token.value = res.data.token
      localStorage.setItem('token', res.data.token)
      await fetchUserInfo()
      ElMessage.success('登录成功')
      return true
    } catch (error) {
      ElMessage.error(error.message || '登录失败')
      return false
    }
  }

  async function registerAction(form) {
    try {
      await register(form)
      ElMessage.success('注册成功，请登录')
      return true
    } catch (error) {
      ElMessage.error(error.message || '注册失败')
      return false
    }
  }

  async function fetchUserInfo() {
    try {
      const res = await getUserInfo()
      userInfo.value = res.data.userInfo
      babies.value = res.data.babies || []
    } catch (error) {
      console.error('获取用户信息失败', error)
    }
  }

  function logout() {
    token.value = ''
    userInfo.value = null
    babies.value = []
    localStorage.removeItem('token')
  }

  return {
    token,
    userInfo,
    babies,
    isLoggedIn,
    loginAction,
    registerAction,
    fetchUserInfo,
    logout
  }
})
