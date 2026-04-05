<template>
  <el-container class="layout-container">
    <el-aside width="220px" class="aside">
      <div class="logo">
        <span class="logo-icon">👶</span>
        <span class="logo-text">育儿助手</span>
      </div>
      <el-menu
        :default-active="$route.path"
        router
        class="menu"
        background-color="#ff6b6b"
        text-color="#fff"
        active-text-color="#ffd93d"
      >
        <el-menu-item index="/home">
          <el-icon><House /></el-icon>
          <span>🏠 首页</span>
        </el-menu-item>
        <el-menu-item index="/baby">
          <el-icon><User /></el-icon>
          <span>👶 宝宝管理</span>
        </el-menu-item>
        <el-menu-item index="/growth">
          <el-icon><TrendCharts /></el-icon>
          <span>📈 成长记录</span>
        </el-menu-item>
        <el-menu-item index="/feeding">
          <el-icon><Food /></el-icon>
          <span>🍼 喂养管理</span>
        </el-menu-item>
        <el-menu-item index="/diary">
          <el-icon><Notebook /></el-icon>
          <span>📔 育儿日记</span>
        </el-menu-item>
        <el-menu-item index="/community">
          <el-icon><ChatDotRound /></el-icon>
          <span>💬 社区交流</span>
        </el-menu-item>
        <el-menu-item index="/profile">
          <el-icon><Setting /></el-icon>
          <span>⚙️ 个人设置</span>
        </el-menu-item>
      </el-menu>

      <div class="sidebar-footer">
        <div class="decoration-icons">
          <span>🌟</span>
          <span>🎈</span>
          <span>🌈</span>
        </div>
      </div>
    </el-aside>

    <el-container>
      <el-header class="header">
        <div class="header-left">
          <el-breadcrumb separator="→">
            <el-breadcrumb-item :to="{ path: '/home' }">🏠 首页</el-breadcrumb-item>
            <el-breadcrumb-item v-if="$route.meta.title">{{ $route.meta.title }}</el-breadcrumb-item>
          </el-breadcrumb>
        </div>
        <div class="header-right">
          <el-dropdown @command="handleCommand">
            <span class="user-info">
              <el-avatar :size="36" :src="avatarUrl" style="margin-right: 8px; border: 2px solid #fff;">
                {{ userStore.userInfo?.username?.[0] || '用户' }}
              </el-avatar>
              <span class="username">{{ userStore.userInfo?.username || '用户' }}</span>
              <el-icon class="el-icon--right"><ArrowDown /></el-icon>
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="profile">👤 个人设置</el-dropdown-item>
                <el-dropdown-item command="logout" divided>🚪 退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </el-header>

      <el-main class="main">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { House, User, TrendCharts, Food, Notebook, ChatDotRound, Setting, ArrowDown } from '@element-plus/icons-vue'

const router = useRouter()
const userStore = useUserStore()

const defaultAvatar = 'https://api.dicebear.com/7.x/avataaars/svg?seed=user&backgroundColor=c0aede'

const avatarUrl = computed(() => {
  const avatar = userStore.userInfo?.avatar
  if (avatar && avatar.startsWith('/uploads/')) {
    return `http://localhost:8081${avatar}`
  }
  return avatar || defaultAvatar
})

onMounted(() => {
  if (userStore.token && !userStore.userInfo) {
    userStore.fetchUserInfo()
  }
})

const handleCommand = (command) => {
  if (command === 'logout') {
    userStore.logout()
    router.push('/login')
  } else if (command === 'profile') {
    router.push('/profile')
  }
}
</script>

<style scoped>
.layout-container {
  height: 100vh;
}

.aside {
  background: linear-gradient(180deg, #ff6b6b 0%, #ff8e72 100%);
  position: relative;
}

.logo {
  height: 70px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  background: rgba(255, 255, 255, 0.15);
}

.logo-icon {
  font-size: 32px;
  animation: bounce 2s ease-in-out infinite;
}

@keyframes bounce {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-5px); }
}

.logo-text {
  color: #fff;
  font-size: 20px;
  font-weight: bold;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.2);
}

.menu {
  border-right: none;
  background: transparent;
}

.menu :deep(.el-menu-item) {
  height: 56px;
  line-height: 56px;
  font-size: 15px;
  margin: 4px 8px;
  border-radius: 12px;
}

.menu :deep(.el-menu-item:hover) {
  background: rgba(255, 255, 255, 0.2);
}

.menu :deep(.el-menu-item.is-active) {
  background: rgba(255, 255, 255, 0.3);
}

.sidebar-footer {
  position: absolute;
  bottom: 20px;
  left: 0;
  right: 0;
  text-align: center;
}

.decoration-icons {
  display: flex;
  justify-content: center;
  gap: 15px;
  font-size: 24px;
  opacity: 0.7;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background-color: #fff;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
  padding: 0 24px;
}

.header-left {
  display: flex;
  align-items: center;
}

.header-right {
  display: flex;
  align-items: center;
}

.user-info {
  display: flex;
  align-items: center;
  cursor: pointer;
  padding: 8px 16px;
  border-radius: 20px;
  background: #f8f9fa;
  transition: all 0.2s;
}

.user-info:hover {
  background: #ffecd2;
}

.username {
  font-weight: 500;
  color: #666;
  margin-right: 4px;
}

.main {
  background-color: #f5f7fa;
  overflow-y: auto;
}
</style>
