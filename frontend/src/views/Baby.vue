<template>
  <div class="baby-container">
    <div class="page-header">
      <h2>👶 宝宝信息管理</h2>
      <el-button type="primary" @click="handleAdd" class="add-btn">
        <span>➕</span> 添加宝宝
      </el-button>
    </div>

    <el-row :gutter="20" v-if="babies.length > 0" class="baby-list">
      <el-col :span="8" v-for="baby in babies" :key="baby.id">
        <el-card class="baby-card" shadow="hover">
          <div class="baby-avatar-wrapper">
            <el-avatar :size="100" :src="getBabyAvatarUrl(baby) + '?v=' + avatarRefreshKey" class="baby-avatar">
              {{ baby.name?.[0] }}
            </el-avatar>
            <input
              :ref="el => babyAvatarInputs[baby.id] = el"
              type="file"
              accept="image/*"
              style="display: none"
              @change="e => handleBabyAvatarChange(e, baby.id)"
            />
            <el-button
              size="small"
              class="upload-avatar-btn"
              @click="triggerBabyAvatarUpload(baby.id)"
              circle
              title="上传头像"
            >
              📷
            </el-button>
            <div class="avatar-badge" v-if="baby.gender === 'male'">👦</div>
            <div class="avatar-badge" v-else>👧</div>
          </div>

          <div class="baby-name">{{ baby.name }}</div>

          <div class="baby-details">
            <div class="detail-item">
              <span class="detail-icon">🎂</span>
              <span class="detail-text">{{ baby.birthDate }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-icon">📅</span>
              <span class="detail-text">{{ calculateAge(baby.birthDate) }}</span>
            </div>
          </div>

          <div class="baby-actions">
            <el-button size="small" @click="handleEdit(baby)" class="edit-btn">✏️ 编辑</el-button>
            <el-button size="small" type="danger" @click="handleDelete(baby)" class="delete-btn">🗑️ 删除</el-button>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-empty v-else description="还没有添加宝宝，点击右上角添加宝宝" :image-size="120">
      <template #image>
        <span style="font-size: 80px">👶</span>
      </template>
    </el-empty>

    <el-dialog v-model="dialogVisible" :title="isEdit ? '✏️ 编辑宝宝' : '➕ 添加宝宝'" width="550px" class="baby-dialog">
      <el-form :model="form" :rules="rules" ref="formRef" label-width="100px">
        <el-form-item label="宝宝头像" prop="avatar">
          <div class="avatar-selector">
            <div class="avatar-preview">
              <el-avatar :size="80" :src="form.avatar || getDefaultAvatar(form.gender)">
                {{ form.name?.[0] || '宝' }}
              </el-avatar>
              <input
                ref="dialogAvatarInput"
                type="file"
                accept="image/*"
                style="display: none"
                @change="handleDialogAvatarChange"
              />
              <el-button size="small" class="upload-btn" @click="triggerDialogAvatarUpload" style="margin-top: 8px;">
                📷 上传本地照片
              </el-button>
            </div>
            <div class="avatar-options">
              <div class="preset-avatars">
                <span
                  v-for="avatar in presetAvatars"
                  :key="avatar.url"
                  class="preset-avatar"
                  :class="{ selected: form.avatar === avatar.url }"
                  @click="form.avatar = avatar.url"
                >
                  <el-avatar :size="40" :src="avatar.url" />
                </span>
              </div>
              <el-input v-model="form.avatar" placeholder="或输入头像URL" size="small" class="avatar-url-input">
                <template #prefix>🔗</template>
              </el-input>
            </div>
          </div>
        </el-form-item>

        <el-form-item label="宝宝姓名" prop="name">
          <el-input v-model="form.name" placeholder="请输入宝宝姓名" size="large">
            <template #prefix>👶</template>
          </el-input>
        </el-form-item>

        <el-form-item label="性别" prop="gender">
          <el-radio-group v-model="form.gender" class="gender-select">
            <el-radio label="male">
              <span class="gender-option">👦 男宝宝</span>
            </el-radio>
            <el-radio label="female">
              <span class="gender-option">👧 女宝宝</span>
            </el-radio>
          </el-radio-group>
        </el-form-item>

        <el-form-item label="出生日期" prop="birthDate">
          <el-date-picker
            v-model="form.birthDate"
            type="date"
            placeholder="选择出生日期"
            value-format="YYYY-MM-DD"
            size="large"
            style="width: 100%"
          />
        </el-form-item>
      </el-form>

      <template #footer>
        <el-button @click="dialogVisible = false" size="large">取消</el-button>
        <el-button type="primary" @click="handleSubmit" :loading="loading" size="large" class="submit-btn">
          {{ isEdit ? '保存' : '添加' }}
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getBabies, addBaby, updateBaby, deleteBaby, uploadBabyAvatar } from '@/api/user'
import { useUserStore } from '@/stores/user'
import dayjs from 'dayjs'

const userStore = useUserStore()
const babies = ref([])
const dialogVisible = ref(false)
const isEdit = ref(false)
const loading = ref(false)
const formRef = ref(null)
const dialogAvatarInput = ref(null)
const babyAvatarInputs = ref({})
const avatarRefreshKey = ref(Date.now())

const presetAvatars = [
  { url: 'https://api.dicebear.com/7.x/avataaars/svg?seed=baby1&backgroundColor=c0aede' },
  { url: 'https://api.dicebear.com/7.x/avataaars/svg?seed=baby2&backgroundColor=ffd5dc' },
  { url: 'https://api.dicebear.com/7.x/avataaars/svg?seed=baby3&backgroundColor=b6e3f4' },
  { url: 'https://api.dicebear.com/7.x/avataaars/svg?seed=baby4&backgroundColor=ffdfbf' },
  { url: 'https://api.dicebear.com/7.x/avataaars/svg?seed=girl1&backgroundColor=ffdfbf' },
  { url: 'https://api.dicebear.com/7.x/avataaars/svg?seed=girl2&backgroundColor=ffd5dc' },
  { url: 'https://api.dicebear.com/7.x/avataaars/svg?seed=boy1&backgroundColor=c0aede' },
  { url: 'https://api.dicebear.com/7.x/avataaars/svg?seed=boy2&backgroundColor=b6e3f4' }
]

const form = reactive({
  id: null,
  name: '',
  gender: 'male',
  birthDate: '',
  avatar: ''
})

const rules = {
  name: [{ required: true, message: '请输入宝宝姓名', trigger: 'blur' }],
  gender: [{ required: true, message: '请选择性别', trigger: 'change' }],
  birthDate: [{ required: true, message: '请选择出生日期', trigger: 'change' }]
}

const getDefaultAvatar = (gender) => {
  return gender === 'male'
    ? 'https://api.dicebear.com/7.x/avataaars/svg?seed=boy&backgroundColor=c0aede'
    : 'https://api.dicebear.com/7.x/avataaars/svg?seed=girl&backgroundColor=ffd5dc'
}

const getBabyAvatarUrl = (baby) => {
  if (baby.avatar && baby.avatar.startsWith('/uploads/')) {
    return `http://localhost:8081${baby.avatar}`
  }
  return baby.avatar || getDefaultAvatar(baby.gender)
}

const loadBabies = async () => {
  try {
    const res = await getBabies()
    babies.value = res.data || []
  } catch (error) {
    console.error('获取宝宝列表失败', error)
  }
}

// 强制刷新头像显示
const refreshAvatarDisplay = () => {
  avatarRefreshKey.value = Date.now()
}

const calculateAge = (birthDate) => {
  if (!birthDate) return ''
  const months = dayjs().diff(dayjs(birthDate), 'month')
  const years = Math.floor(months / 12)
  const remainMonths = months % 12
  if (years > 0) {
    return `${years}岁${remainMonths}月`
  }
  return `${months}个月`
}

const handleAdd = () => {
  isEdit.value = false
  Object.assign(form, { id: null, name: '', gender: 'male', birthDate: '', avatar: '' })
  dialogVisible.value = true
}

const handleEdit = (baby) => {
  isEdit.value = true
  Object.assign(form, baby)
  dialogVisible.value = true
}

const handleDelete = async (baby) => {
  try {
    await ElMessageBox.confirm(`确定要删除宝宝"${baby.name}"吗？`, '🗑️ 确认删除', {
      type: 'warning'
    })
    await deleteBaby(baby.id)
    ElMessage.success('删除成功')
    loadBabies()
    userStore.fetchUserInfo()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

const triggerDialogAvatarUpload = () => {
  dialogAvatarInput.value.click()
}

const handleDialogAvatarChange = async (event) => {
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

  // 本地预览
  const reader = new FileReader()
  reader.onload = (e) => {
    form.avatar = e.target.result
  }
  reader.readAsDataURL(file)

  // 如果是编辑模式，直接上传
  if (isEdit.value && form.id) {
    loading.value = true
    try {
      const res = await uploadBabyAvatar(form.id, file)
      form.avatar = res.data.avatar
      // 同时更新列表中的宝宝头像
      const index = babies.value.findIndex(b => b.id === form.id)
      if (index !== -1) {
        babies.value[index] = { ...babies.value[index], avatar: res.data.avatar }
      }
      // 强制刷新头像显示
      refreshAvatarDisplay()
      ElMessage.success('头像上传成功')
    } catch (error) {
      ElMessage.error('头像上传失败')
    } finally {
      loading.value = false
    }
  }
  event.target.value = ''
}

const triggerBabyAvatarUpload = (babyId) => {
  babyAvatarInputs.value[babyId].click()
}

const handleBabyAvatarChange = async (event, babyId) => {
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
    const res = await uploadBabyAvatar(babyId, file)
    // 更新本地宝宝头像
    const index = babies.value.findIndex(b => b.id === babyId)
    if (index !== -1) {
      babies.value[index] = { ...babies.value[index], avatar: res.data.avatar }
    }
    // 强制刷新头像显示
    refreshAvatarDisplay()
    // 延迟刷新确保UI先更新
    setTimeout(() => {
      loadBabies()
      userStore.fetchUserInfo()
    }, 100)
    ElMessage.success('头像上传成功')
  } catch (error) {
    ElMessage.error('头像上传失败')
  } finally {
    loading.value = false
    event.target.value = ''
  }
}

const handleSubmit = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return

  // 如果头像是 base64 数据 URL，则清空（新增宝宝时无法先上传头像）
  const submitData = { ...form }
  if (submitData.avatar && submitData.avatar.startsWith('data:')) {
    submitData.avatar = ''
  }

  loading.value = true
  try {
    if (isEdit.value) {
      await updateBaby(form.id, submitData)
      ElMessage.success('更新成功')
    } else {
      await addBaby(submitData)
      ElMessage.success('添加成功，添加完成后可以在宝宝卡片上点击相机图标上传头像')
    }
    dialogVisible.value = false
    loadBabies()
    userStore.fetchUserInfo()
  } catch (error) {
    ElMessage.error(isEdit.value ? '更新失败' : '添加失败')
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadBabies()
})
</script>

<style scoped>
.baby-container {
  padding: 20px;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}

.page-header h2 {
  margin: 0;
  color: #ff6b6b;
  font-size: 24px;
}

.add-btn {
  background: linear-gradient(135deg, #ff6b6b 0%, #ff8e72 100%);
  border: none;
  border-radius: 20px;
  padding: 12px 24px;
}

.add-btn:hover {
  background: linear-gradient(135deg, #ff5252 0%, #ff6b6b 100%);
}

.baby-list {
  margin-top: 20px;
}

.baby-card {
  border-radius: 24px;
  text-align: center;
  padding: 24px 16px;
  margin-bottom: 20px;
  transition: transform 0.3s, box-shadow 0.3s;
}

.baby-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 12px 24px rgba(0, 0, 0, 0.1);
}

.baby-avatar-wrapper {
  position: relative;
  display: inline-block;
  margin-bottom: 16px;
}

.baby-avatar {
  border: 4px solid #fff;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.upload-avatar-btn {
  position: absolute;
  bottom: 0;
  right: -5px;
  width: 32px;
  height: 32px;
  padding: 0;
  background: linear-gradient(135deg, #ff6b6b 0%, #ff8e72 100%);
  border: none;
  color: #fff;
  font-size: 14px;
}

.avatar-badge {
  position: absolute;
  bottom: 0;
  right: 20px;
  font-size: 24px;
  background: #fff;
  border-radius: 50%;
  width: 36px;
  height: 36px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
}

.baby-name {
  font-size: 22px;
  font-weight: bold;
  color: #333;
  margin-bottom: 16px;
}

.baby-details {
  margin-bottom: 16px;
}

.detail-item {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 6px 0;
  color: #666;
}

.detail-icon {
  font-size: 18px;
}

.baby-actions {
  display: flex;
  justify-content: center;
  gap: 12px;
}

.edit-btn, .delete-btn {
  border-radius: 16px;
}

.baby-dialog :deep(.el-dialog) {
  border-radius: 24px;
}

.baby-dialog :deep(.el-dialog__header) {
  text-align: center;
  font-size: 20px;
  padding: 20px;
}

.avatar-selector {
  display: flex;
  gap: 20px;
  align-items: flex-start;
}

.avatar-preview {
  flex-shrink: 0;
  text-align: center;
}

.avatar-options {
  flex: 1;
}

.preset-avatars {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 12px;
}

.preset-avatar {
  cursor: pointer;
  border-radius: 50%;
  padding: 2px;
  transition: transform 0.2s, box-shadow 0.2s;
  border: 3px solid transparent;
}

.preset-avatar:hover {
  transform: scale(1.1);
}

.preset-avatar.selected {
  border-color: #ff6b6b;
  box-shadow: 0 0 8px rgba(255, 107, 107, 0.5);
}

.avatar-url-input {
  width: 100%;
}

.gender-select {
  display: flex;
  gap: 20px;
}

.gender-option {
  font-size: 16px;
}

.submit-btn {
  background: linear-gradient(135deg, #ff6b6b 0%, #ff8e72 100%);
  border: none;
  border-radius: 20px;
  padding: 12px 32px;
}

.upload-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  color: #fff;
  border-radius: 16px;
  font-size: 12px;
}
</style>
