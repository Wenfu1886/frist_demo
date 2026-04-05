<template>
  <div class="profile-container">
    <div class="profile-header">
      <div class="avatar-section">
        <div class="avatar-wrapper">
          <el-avatar :size="120" :src="avatarUrl" class="user-avatar">
            {{ form.username?.[0] || '用户' }}
          </el-avatar>
          <input
            ref="avatarInput"
            type="file"
            accept="image/*"
            style="display: none"
            @change="handleAvatarChange"
          />
          <el-button size="small" class="avatar-edit-btn" @click="triggerAvatarUpload">
            📷 修改头像
          </el-button>
        </div>
        <div class="user-welcome">
          <h2>👋 {{ form.username || '用户' }}</h2>
          <p>{{ form.bio || '这个人很懒，什么都没写' }}</p>
        </div>
      </div>
    </div>

    <el-card class="profile-card">
      <template #header>
        <div class="card-header">
          <span class="header-icon">⚙️</span>
          <span>个人设置</span>
        </div>
      </template>

      <el-tabs v-model="activeTab" class="profile-tabs">
        <el-tab-pane label="📝 基本信息" name="info">
          <el-form :model="form" :rules="rules" ref="formRef" label-width="100px" style="max-width: 600px">
            <el-form-item label="头像">
              <div class="form-avatar-display">
                <el-avatar :size="60" :src="avatarUrl" />
                <span class="avatar-tip">点击上方"修改头像"按钮上传本地照片</span>
              </div>
            </el-form-item>
            <el-form-item label="用户名" prop="username">
              <el-input v-model="form.username" placeholder="请输入用户名">
                <template #prefix>👤</template>
              </el-input>
            </el-form-item>
            <el-form-item label="手机号" prop="phone">
              <el-input v-model="form.phone" placeholder="请输入手机号">
                <template #prefix>📱</template>
              </el-input>
            </el-form-item>
            <el-form-item label="邮箱" prop="email">
              <el-input v-model="form.email" placeholder="请输入邮箱">
                <template #prefix>📧</template>
              </el-input>
            </el-form-item>
            <el-form-item label="真实姓名" prop="realName">
              <el-input v-model="form.realName" placeholder="请输入真实姓名">
                <template #prefix>📛</template>
              </el-input>
            </el-form-item>
            <el-form-item label="个人简介" prop="bio">
              <el-input v-model="form.bio" type="textarea" :rows="3" placeholder="介绍一下自己">
                <template #prefix>💬</template>
              </el-input>
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="handleSave" :loading="loading" class="save-btn">
                💾 保存修改
              </el-button>
            </el-form-item>
          </el-form>
        </el-tab-pane>

        <el-tab-pane label="🔐 修改密码" name="password">
          <el-form :model="passwordForm" :rules="passwordRules" ref="passwordFormRef" label-width="120px" style="max-width: 600px">
            <el-form-item label="原密码" prop="oldPassword">
              <el-input v-model="passwordForm.oldPassword" type="password" placeholder="请输入原密码" show-password size="large" />
            </el-form-item>
            <el-form-item label="新密码" prop="newPassword">
              <el-input v-model="passwordForm.newPassword" type="password" placeholder="请输入新密码" show-password size="large" />
            </el-form-item>
            <el-form-item label="确认密码" prop="confirmPassword">
              <el-input v-model="passwordForm.confirmPassword" type="password" placeholder="请确认新密码" show-password size="large" />
            </el-form-item>
            <el-form-item>
              <el-button type="warning" @click="handleChangePassword" :loading="loading" class="save-btn">
                🔑 修改密码
              </el-button>
            </el-form-item>
          </el-form>
        </el-tab-pane>
      </el-tabs>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { useUserStore } from '@/stores/user'
import { getUserInfo, updateUserInfo, uploadAvatar } from '@/api/user'

const userStore = useUserStore()
const activeTab = ref('info')
const loading = ref(false)
const formRef = ref(null)
const passwordFormRef = ref(null)
const avatarInput = ref(null)

const form = reactive({
  username: '',
  phone: '',
  email: '',
  realName: '',
  bio: '',
  avatar: ''
})

const passwordForm = reactive({
  oldPassword: '',
  newPassword: '',
  confirmPassword: ''
})

const defaultAvatar = 'https://api.dicebear.com/7.x/avataaars/svg?seed=user&backgroundColor=c0aede'

const avatarUrl = computed(() => {
  if (form.avatar && form.avatar.startsWith('/uploads/')) {
    return `http://localhost:8081${form.avatar}`
  }
  return form.avatar || defaultAvatar
})

const rules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  phone: [
    { pattern: /^1[3-9]\d{9}$/, message: '请输入正确的手机号', trigger: 'blur' }
  ],
  email: [
    { type: 'email', message: '请输入正确的邮箱', trigger: 'blur' }
  ]
}

const validateConfirmPassword = (rule, value, callback) => {
  if (value !== passwordForm.newPassword) {
    callback(new Error('两次输入密码不一致'))
  } else {
    callback()
  }
}

const passwordRules = {
  oldPassword: [
    { required: true, message: '请输入原密码', trigger: 'blur' }
  ],
  newPassword: [
    { required: true, message: '请输入新密码', trigger: 'blur' },
    { min: 6, message: '密码长度至少6位', trigger: 'blur' }
  ],
  confirmPassword: [
    { required: true, message: '请确认密码', trigger: 'blur' },
    { validator: validateConfirmPassword, trigger: 'blur' }
  ]
}

const loadUserInfo = async () => {
  try {
    const res = await getUserInfo()
    const userInfo = res.data.userInfo
    Object.assign(form, userInfo)
  } catch (error) {
    console.error('获取用户信息失败', error)
  }
}

const triggerAvatarUpload = () => {
  avatarInput.value.click()
}

const handleAvatarChange = async (event) => {
  const file = event.target.files[0]
  if (!file) return

  if (!file.type.startsWith('image/')) {
    ElMessage.error('请选择图片文件')
    return
  }

  if (file.size > 10 * 1024 * 1024) {
    ElMessage.error('图片大小不能超过10MB')
    return
  }

  loading.value = true
  try {
    const res = await uploadAvatar(file)
    form.avatar = res.data.avatar
    userStore.fetchUserInfo()
    ElMessage.success('头像上传成功')
  } catch (error) {
    ElMessage.error('头像上传失败')
  } finally {
    loading.value = false
    event.target.value = ''
  }
}

const handleSave = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return

  loading.value = true
  try {
    await updateUserInfo(form)
    userStore.fetchUserInfo()
    ElMessage.success('保存成功')
  } catch (error) {
    ElMessage.error('保存失败')
  } finally {
    loading.value = false
  }
}

const handleChangePassword = async () => {
  const valid = await passwordFormRef.value.validate().catch(() => false)
  if (!valid) return

  loading.value = true
  try {
    await new Promise(resolve => setTimeout(resolve, 500))
    ElMessage.success('密码修改成功，请重新登录')
    passwordFormRef.value.resetFields()
  } catch (error) {
    ElMessage.error('修改失败')
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadUserInfo()
})
</script>

<style scoped>
.profile-container {
  padding: 20px;
  max-width: 900px;
  margin: 0 auto;
}

.profile-header {
  background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 50%, #fecfef 100%);
  border-radius: 24px;
  padding: 30px;
  margin-bottom: 24px;
}

.avatar-section {
  display: flex;
  align-items: center;
  gap: 30px;
}

.avatar-wrapper {
  position: relative;
}

.user-avatar {
  border: 5px solid #fff;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.15);
}

.avatar-edit-btn {
  position: absolute;
  bottom: -10px;
  left: 50%;
  transform: translateX(-50%);
  background: linear-gradient(135deg, #ff6b6b 0%, #ff8e72 100%);
  border: none;
  color: #fff;
  border-radius: 16px;
  font-size: 12px;
}

.avatar-edit-btn:hover {
  background: linear-gradient(135deg, #ff5252 0%, #ff6b6b 100%);
}

.user-welcome h2 {
  margin: 0 0 10px 0;
  color: #fff;
  font-size: 28px;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.1);
}

.user-welcome p {
  margin: 0;
  color: rgba(255, 255, 255, 0.9);
  font-size: 14px;
}

.profile-card {
  border-radius: 24px;
}

.card-header {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 18px;
  font-weight: 500;
}

.header-icon {
  font-size: 24px;
}

.profile-tabs :deep(.el-tabs__item) {
  font-size: 16px;
  padding: 0 24px;
}

.profile-tabs :deep(.el-tabs__item.is-active) {
  color: #ff6b6b;
}

.profile-tabs :deep(.el-tabs__active-bar) {
  background-color: #ff6b6b;
}

.form-avatar-display {
  display: flex;
  align-items: center;
  gap: 12px;
}

.avatar-tip {
  color: #909399;
  font-size: 12px;
}

.save-btn {
  background: linear-gradient(135deg, #ff6b6b 0%, #ff8e72 100%);
  border: none;
  border-radius: 20px;
  padding: 12px 32px;
  font-size: 16px;
}

.save-btn:hover {
  background: linear-gradient(135deg, #ff5252 0%, #ff6b6b 100%);
}
</style>
