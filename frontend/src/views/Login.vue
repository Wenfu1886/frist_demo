<template>
  <div class="login-container">
    <div class="decoration">
      <div class="cloud cloud-1"></div>
      <div class="cloud cloud-2"></div>
      <div class="cloud cloud-3"></div>
      <div class="star star-1">⭐</div>
      <div class="star star-2">⭐</div>
      <div class="balloon balloon-1">🎈</div>
      <div class="balloon balloon-2">🎈</div>
    </div>

    <div class="login-wrapper">
      <div class="login-header">
        <div class="logo-icon">👶</div>
        <h1>育儿助手</h1>
        <p>记录宝宝成长每一刻</p>
      </div>

      <el-card class="login-card" shadow="hover">
        <div class="card-decoration">
          <span class="dot dot-1"></span>
          <span class="dot dot-2"></span>
          <span class="dot dot-3"></span>
        </div>

        <el-form :model="form" :rules="rules" ref="formRef" label-position="top">
          <el-form-item label="用户名" prop="username">
            <el-input
              v-model="form.username"
              placeholder="请输入用户名"
              size="large"
              :prefix-icon="User"
            />
          </el-form-item>
          <el-form-item label="密码" prop="password">
            <el-input
              v-model="form.password"
              type="password"
              placeholder="请输入密码"
              size="large"
              show-password
              :prefix-icon="Lock"
            />
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="handleLogin" :loading="loading" class="login-btn">
              <span v-if="!loading">🎉 登录</span>
              <span v-else>登录中...</span>
            </el-button>
          </el-form-item>
        </el-form>

        <div class="footer">
          <span>还没有账号？</span>
          <router-link to="/register" class="register-link">
            <el-icon><Plus /></el-icon> 立即注册
          </router-link>
        </div>
      </el-card>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { User, Lock, Plus } from '@element-plus/icons-vue'

const router = useRouter()
const userStore = useUserStore()
const formRef = ref(null)
const loading = ref(false)

const form = reactive({
  username: '',
  password: ''
})

const rules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }]
}

const handleLogin = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return

  loading.value = true
  const success = await userStore.loginAction(form)
  loading.value = false

  if (success) {
    router.push('/home')
  }
}
</script>

<style scoped>
.login-container {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 50%, #ffecd2 100%);
  position: relative;
  overflow: hidden;
}

.decoration {
  position: absolute;
  width: 100%;
  height: 100%;
  pointer-events: none;
}

.cloud {
  position: absolute;
  background: rgba(255, 255, 255, 0.8);
  border-radius: 50px;
}

.cloud::before,
.cloud::after {
  content: '';
  position: absolute;
  background: inherit;
  border-radius: 50%;
}

.cloud-1 {
  width: 100px;
  height: 40px;
  top: 10%;
  left: 10%;
  animation: float 6s ease-in-out infinite;
}

.cloud-1::before {
  width: 50px;
  height: 50px;
  top: -25px;
  left: 15px;
}

.cloud-1::after {
  width: 35px;
  height: 35px;
  top: -18px;
  left: 50px;
}

.cloud-2 {
  width: 80px;
  height: 32px;
  top: 20%;
  right: 15%;
  animation: float 8s ease-in-out infinite 1s;
}

.cloud-2::before {
  width: 40px;
  height: 40px;
  top: -20px;
  left: 10px;
}

.cloud-2::after {
  width: 28px;
  height: 28px;
  top: -14px;
  left: 40px;
}

.cloud-3 {
  width: 120px;
  height: 45px;
  bottom: 30%;
  left: 5%;
  animation: float 7s ease-in-out infinite 2s;
}

.cloud-3::before {
  width: 55px;
  height: 55px;
  top: -28px;
  left: 20px;
}

.cloud-3::after {
  width: 40px;
  height: 40px;
  top: -20px;
  left: 60px;
}

@keyframes float {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-15px); }
}

.star {
  position: absolute;
  font-size: 24px;
  animation: twinkle 2s ease-in-out infinite;
}

.star-1 {
  top: 15%;
  right: 20%;
  animation-delay: 0s;
}

.star-2 {
  top: 25%;
  left: 15%;
  animation-delay: 0.5s;
}

@keyframes twinkle {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.5; transform: scale(0.8); }
}

.balloon {
  position: absolute;
  font-size: 40px;
  animation: sway 3s ease-in-out infinite;
}

.balloon-1 {
  top: 30%;
  right: 10%;
}

.balloon-2 {
  bottom: 20%;
  left: 8%;
  animation-delay: 1s;
}

@keyframes sway {
  0%, 100% { transform: rotate(-5deg); }
  50% { transform: rotate(5deg); }
}

.login-wrapper {
  position: relative;
  z-index: 10;
  text-align: center;
}

.login-header {
  margin-bottom: 30px;
}

.logo-icon {
  font-size: 60px;
  margin-bottom: 10px;
  animation: bounce 2s ease-in-out infinite;
}

@keyframes bounce {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-10px); }
}

.login-header h1 {
  font-size: 36px;
  color: #ff6b6b;
  margin: 0;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.1);
}

.login-header p {
  color: #ff8e72;
  font-size: 16px;
  margin-top: 8px;
}

.login-card {
  width: 400px;
  border-radius: 24px;
  border: none;
  background: rgba(255, 255, 255, 0.95);
  position: relative;
  overflow: visible;
}

.card-decoration {
  position: absolute;
  top: -10px;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  gap: 8px;
}

.dot {
  width: 20px;
  height: 20px;
  border-radius: 50%;
}

.dot-1 { background: #ff6b6b; }
.dot-2 { background: #ffd93d; }
.dot-3 { background: #6bcb77; }

.login-card :deep(.el-card__body) {
  padding: 40px 30px 30px;
}

.login-card :deep(.el-form-item__label) {
  color: #666;
  font-weight: 500;
}

.login-btn {
  width: 100%;
  height: 48px;
  font-size: 18px;
  border-radius: 24px;
  background: linear-gradient(135deg, #ff6b6b 0%, #ff8e72 100%);
  border: none;
  margin-top: 10px;
}

.login-btn:hover {
  background: linear-gradient(135deg, #ff5252 0%, #ff6b6b 100%);
}

.footer {
  margin-top: 20px;
  color: #999;
  font-size: 14px;
}

.register-link {
  color: #ff6b6b;
  text-decoration: none;
  margin-left: 8px;
  font-weight: 500;
  display: inline-flex;
  align-items: center;
  gap: 4px;
}

.register-link:hover {
  color: #ff5252;
  text-decoration: underline;
}
</style>
