<template>
  <div class="home-container">
    <div class="decoration">
      <span class="emoji emoji-1">🌟</span>
      <span class="emoji emoji-2">🎈</span>
      <span class="emoji emoji-3">🌈</span>
      <span class="emoji emoji-4">🦋</span>
    </div>

    <el-row :gutter="20">
      <el-col :span="24">
        <el-card class="welcome-card">
          <div class="welcome-content">
            <div class="welcome-icon">👶</div>
            <div class="welcome-text">
              <h2>您好，宝贝妈妈/爸爸！</h2>
              <p>记录宝宝成长点滴，分享育儿经验</p>
              <div class="current-time">{{ currentTime }}</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <!-- 宝宝信息卡片 -->
    <el-row :gutter="20" class="babies-row" v-if="userStore.babies.length > 0">
      <el-col :span="24">
        <el-card class="babies-card" shadow="hover">
          <template #header>
            <div class="card-header">
              <span class="header-icon">👶</span>
              <span>宝宝信息</span>
              <el-button type="primary" size="small" class="share-btn" @click="showShareDialog = true" v-if="userStore.babies.length > 0">
                <span>🔗</span> 分享宝宝
              </el-button>
            </div>
          </template>
          <div class="babies-list">
            <div class="baby-item" v-for="baby in userStore.babies" :key="baby.id">
              <div class="baby-info-row">
                <el-avatar :size="60" :src="getBabyAvatarUrl(baby)" class="baby-avatar">
                  {{ baby.name?.[0] }}
                </el-avatar>
                <div class="baby-details">
                  <div class="baby-name">{{ baby.name }}</div>
                  <div class="baby-gender">{{ baby.gender === 'male' ? '👦 男宝宝' : '👧 女宝宝' }}</div>
                  <div class="baby-birth">🎂 生日: {{ baby.birthDate }}</div>
                  <div class="baby-id">🆔 编号: {{ baby.id }}</div>
                </div>
                <div class="baby-age">
                  <div class="age-main">{{ calculateAge(baby.birthDate) }}</div>
                  <div class="age-label">当前月龄</div>
                </div>
              </div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" class="stats-row">
      <el-col :span="8">
        <el-card class="stat-card stat-baby" shadow="hover">
          <div class="stat-icon">👶</div>
          <div class="stat-info">
            <div class="stat-number">{{ userStore.babies.length || 0 }}</div>
            <div class="stat-label">位宝宝</div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card class="stat-card stat-growth" shadow="hover">
          <div class="stat-icon">📈</div>
          <div class="stat-info">
            <div class="stat-number">{{ growthCount }}</div>
            <div class="stat-label">条成长记录</div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card class="stat-card stat-diary" shadow="hover">
          <div class="stat-icon">📔</div>
          <div class="stat-info">
            <div class="stat-number">{{ diaryCount }}</div>
            <div class="stat-label">篇日记</div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <!-- 家庭共享入口 -->
    <el-row :gutter="20" class="join-row">
      <el-col :span="24">
        <el-card class="join-card" shadow="hover">
          <div class="join-content">
            <span class="join-icon">👨‍👩‍👧‍👦</span>
            <div class="join-text">
              <div class="join-title">家庭共享</div>
              <div class="join-desc">将宝宝ID分享给家人，或申请加入其他宝宝的大家庭</div>
            </div>
            <div class="join-actions">
              <el-button type="primary" @click="showShareDialog = true" v-if="userStore.babies.length > 0">
                🔗 分享宝宝
              </el-button>
              <el-button type="success" @click="showJoinDialog = true">
                ➕ 加入宝宝
              </el-button>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" class="actions-row">
      <el-col :span="12">
        <el-card class="action-card" shadow="hover">
          <template #header>
            <div class="card-header">
              <span class="header-icon">🎯</span>
              <span>快捷操作</span>
            </div>
          </template>
          <div class="quick-actions">
            <el-button type="primary" class="action-btn btn-growth" @click="$router.push('/growth')">
              <span class="btn-icon">📏</span> 记录成长
            </el-button>
            <el-button type="success" class="action-btn btn-feeding" @click="$router.push('/feeding')">
              <span class="btn-icon">🍼</span> 喂养记录
            </el-button>
            <el-button type="warning" class="action-btn btn-diary" @click="$router.push('/diary')">
              <span class="btn-icon">✏️</span> 写日记
            </el-button>
            <el-button type="info" class="action-btn btn-community" @click="$router.push('/community')">
              <span class="btn-icon">💬</span> 浏览社区
            </el-button>
          </div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card class="activity-card" shadow="hover">
          <template #header>
            <div class="card-header">
              <span class="header-icon">📋</span>
              <span>最近动态</span>
            </div>
          </template>
          <div class="activities" v-if="recentActivities.length > 0">
            <el-timeline>
              <el-timeline-item
                v-for="(item, index) in recentActivities"
                :key="index"
                :timestamp="item.timestamp"
                :type="item.type"
                hollow
              >
                {{ item.content }}
              </el-timeline-item>
            </el-timeline>
          </div>
          <el-empty v-else description="暂无动态，快去记录吧！" :image-size="80" />
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" class="tips-row" v-if="userStore.babies.length > 0">
      <el-col :span="24">
        <el-card class="tips-card" shadow="hover">
          <template #header>
            <div class="card-header">
              <span class="header-icon">💡</span>
              <span>育儿小贴士</span>
            </div>
          </template>
          <div class="tips-content">
            <div class="tip-item" v-for="(tip, index) in tips" :key="index">
              <span class="tip-emoji">{{ tip.emoji }}</span>
              <span class="tip-text">{{ tip.text }}</span>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <!-- 分享宝宝对话框 -->
    <el-dialog v-model="showShareDialog" title="分享宝宝" width="500px">
      <div class="share-content">
        <p>将宝宝ID分享给家人，让他们申请加入家庭：</p>
        <div class="share-babies" v-for="baby in userStore.babies" :key="baby.id">
          <div class="share-baby-item">
            <span class="share-baby-name">{{ baby.name }}</span>
            <el-tag type="primary" size="large" class="share-baby-id">{{ baby.id }}</el-tag>
            <el-button size="small" @click="copyBabyId(baby.id)">复制</el-button>
          </div>
        </div>
        <el-divider />
        <p>有新的申请待审批？</p>
        <el-button type="primary" @click="openRequestsDialog">查看申请列表</el-button>
      </div>
    </el-dialog>

    <!-- 申请列表对话框 -->
    <el-dialog v-model="showRequestsDialog" title="家庭成员申请" width="500px">
      <div v-if="pendingRequests.length === 0" class="no-requests">
        <el-empty description="暂无待处理的申请" />
      </div>
      <div v-else class="requests-list">
        <div v-for="req in pendingRequests" :key="req.id" class="request-item">
          <div class="request-info">
            <div class="request-name">{{ req.username }}</div>
            <div class="request-time">申请时间: {{ req.createTime }}</div>
          </div>
          <div class="request-actions">
            <el-button type="success" size="small" @click="handleRequest(req.id, 'approve')">批准</el-button>
            <el-button type="danger" size="small" @click="handleRequest(req.id, 'reject')">拒绝</el-button>
          </div>
        </div>
      </div>
    </el-dialog>

    <!-- 加入宝宝对话框 -->
    <el-dialog v-model="showJoinDialog" title="加入宝宝家庭" width="400px">
      <el-form @submit.prevent="submitJoinRequest">
        <el-form-item label="宝宝ID">
          <el-input v-model="joinBabyId" placeholder="请输入宝宝ID" type="number" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" native-type="submit" :loading="submitting">提交申请</el-button>
        </el-form-item>
      </el-form>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useUserStore } from '@/stores/user'
import { getUserStats } from '@/api/user'
import { getPendingRequests, handleRequest as apiHandleRequest, requestJoin } from '@/api/family'
import { ElMessage } from 'element-plus'
import dayjs from 'dayjs'

const userStore = useUserStore()
const growthCount = ref(0)
const diaryCount = ref(0)
const recentActivities = ref([])
const currentTime = ref('')

// 分享对话框
const showShareDialog = ref(false)
const showRequestsDialog = ref(false)
const showJoinDialog = ref(false)
const pendingRequests = ref([])
const joinBabyId = ref('')

const tips = [
  { emoji: '🍼', text: '定时喂养有助于宝宝养成良好的饮食习惯' },
  { emoji: '📏', text: '定期记录身高体重，关注宝宝成长曲线' },
  { emoji: '😴', text: '充足的睡眠对宝宝发育至关重要' },
  { emoji: '💪', text: '适当的运动可以增强宝宝体质' }
]

let timeTimer = null

const updateTime = () => {
  const now = dayjs()
  currentTime.value = `${now.format('YYYY年MM月DD日')} ${now.format('HH:mm:ss')} ${getWeekday(now.day())}`
}

const getWeekday = (day) => {
  const weekdays = ['星期日', '星期一', '星期二', '星期三', '星期四', '星期五', '星期六']
  return weekdays[day]
}

const getBabyAvatarUrl = (baby) => {
  if (baby.avatar && baby.avatar.startsWith('/uploads/')) {
    return `http://localhost:8081${baby.avatar}`
  }
  return baby.avatar || getDefaultAvatar(baby.gender)
}

const getDefaultAvatar = (gender) => {
  return gender === 'male'
    ? 'https://api.dicebear.com/7.x/avataaars/svg?seed=boy&backgroundColor=c0aede'
    : 'https://api.dicebear.com/7.x/avataaars/svg?seed=girl&backgroundColor=ffd5dc'
}

const calculateAge = (birthDate) => {
  if (!birthDate) return '-'
  const birth = dayjs(birthDate)
  const now = dayjs()

  const years = now.diff(birth, 'year')
  const months = now.diff(birth, 'month') % 12
  const days = now.diff(birth, 'day') % 30

  if (years > 0) {
    return `${years}岁${months}个月`
  } else if (months > 0) {
    return `${months}个月${days}天`
  } else {
    return `${days}天`
  }
}

const copyBabyId = (babyId) => {
  navigator.clipboard.writeText(String(babyId))
  ElMessage.success('宝宝ID已复制')
}

const openRequestsDialog = async () => {
  showShareDialog.value = false
  try {
    const res = await getPendingRequests()
    pendingRequests.value = res.data || []
    showRequestsDialog.value = true
  } catch (error) {
    console.error('获取申请列表失败', error)
    ElMessage.error('获取申请列表失败')
  }
}

const handleRequest = async (requestId, action) => {
  try {
    await apiHandleRequest(requestId, action)
    ElMessage.success(action === 'approve' ? '已批准' : '已拒绝')
    await openRequestsDialog()
  } catch (error) {
    console.error('处理申请失败', error)
    ElMessage.error('处理申请失败')
  }
}

const submitting = ref(false)

const submitJoinRequest = async () => {
  if (!joinBabyId.value) {
    ElMessage.warning('请输入宝宝ID')
    return
  }
  submitting.value = true
  try {
    await requestJoin(Number(joinBabyId.value), userStore.userInfo.username)
    ElMessage.success('申请已提交，请等待宝宝主人审批')
    showJoinDialog.value = false
    joinBabyId.value = ''
  } catch (error) {
    console.error('提交申请失败', error)
    ElMessage.error(error.message || '提交申请失败')
  } finally {
    submitting.value = false
  }
}

onMounted(async () => {
  updateTime()
  timeTimer = setInterval(updateTime, 1000)

  try {
    const res = await getUserStats()
    const stats = res.data
    growthCount.value = stats.growthCount || 0
    diaryCount.value = stats.diaryCount || 0
  } catch (error) {
    console.error('获取统计数据失败', error)
  }
})

onUnmounted(() => {
  if (timeTimer) {
    clearInterval(timeTimer)
  }
})
</script>

<style scoped>
.home-container {
  padding: 20px;
  position: relative;
  min-height: 100%;
}

.decoration {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  pointer-events: none;
  z-index: 0;
}

.emoji {
  position: absolute;
  font-size: 30px;
  opacity: 0.6;
}

.emoji-1 { top: 15%; left: 5%; animation: float 4s ease-in-out infinite; }
.emoji-2 { top: 25%; right: 8%; animation: float 5s ease-in-out infinite 0.5s; }
.emoji-3 { bottom: 30%; left: 3%; animation: float 4.5s ease-in-out infinite 1s; }
.emoji-4 { bottom: 20%; right: 5%; animation: float 5.5s ease-in-out infinite 1.5s; }

@keyframes float {
  0%, 100% { transform: translateY(0) rotate(0deg); }
  50% { transform: translateY(-15px) rotate(5deg); }
}

.welcome-card {
  background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 50%, #fecfef 100%);
  border: none;
  border-radius: 20px;
  margin-bottom: 20px;
}

.welcome-card :deep(.el-card__body) {
  padding: 30px;
}

.welcome-content {
  display: flex;
  align-items: center;
  gap: 20px;
}

.welcome-icon {
  font-size: 60px;
  animation: bounce 2s ease-in-out infinite;
}

@keyframes bounce {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-10px); }
}

.welcome-text h2 {
  margin: 0 0 8px 0;
  color: #fff;
  font-size: 28px;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.1);
}

.welcome-text p {
  margin: 0;
  color: rgba(255, 255, 255, 0.9);
  font-size: 16px;
}

.current-time {
  margin-top: 12px;
  font-size: 18px;
  color: rgba(255, 255, 255, 0.95);
  font-weight: 500;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.1);
}

.babies-row {
  position: relative;
  z-index: 1;
  margin-top: 20px;
}

.babies-card {
  border-radius: 20px;
}

.babies-list {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
}

.baby-item {
  flex: 1;
  min-width: 280px;
  background: linear-gradient(135deg, #f5f7fa 0%, #e8f4f8 100%);
  border-radius: 16px;
  padding: 16px;
}

.baby-info-row {
  display: flex;
  align-items: center;
  gap: 16px;
}

.baby-avatar {
  border: 3px solid #fff;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.baby-details {
  flex: 1;
}

.baby-name {
  font-size: 20px;
  font-weight: bold;
  color: #333;
  margin-bottom: 4px;
}

.baby-gender, .baby-birth {
  font-size: 14px;
  color: #666;
  margin-top: 4px;
}

.baby-age {
  text-align: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  padding: 12px 16px;
  border-radius: 12px;
}

.age-main {
  font-size: 18px;
  font-weight: bold;
}

.age-label {
  font-size: 12px;
  opacity: 0.9;
  margin-top: 4px;
}

.stats-row {
  position: relative;
  z-index: 1;
}

.stat-card {
  border-radius: 20px;
  text-align: center;
  padding: 10px 0;
  transition: transform 0.3s;
}

.stat-card:hover {
  transform: translateY(-5px);
}

.stat-baby { background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%); }
.stat-growth { background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%); }
.stat-diary { background: linear-gradient(135deg, #d299c2 0%, #fef9d7 100%); }

.stat-icon {
  font-size: 40px;
  margin-bottom: 10px;
}

.stat-number {
  font-size: 42px;
  font-weight: bold;
  color: #666;
}

.stat-label {
  color: #888;
  font-size: 14px;
  margin-top: 5px;
}

.actions-row, .tips-row {
  position: relative;
  z-index: 1;
  margin-top: 20px;
}

.action-card, .activity-card, .tips-card {
  border-radius: 20px;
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

.quick-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  padding: 10px 0;
}

.action-btn {
  border-radius: 20px;
  padding: 12px 20px;
  font-size: 14px;
  display: flex;
  align-items: center;
  gap: 6px;
}

.btn-icon {
  font-size: 18px;
}

.btn-growth { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border: none; color: #fff; }
.btn-feeding { background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); border: none; color: #fff; }
.btn-diary { background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); border: none; color: #666; }
.btn-community { background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%); border: none; color: #666; }

.tips-content {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 15px;
  padding: 10px 0;
}

.tip-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px;
  background: #f8f9fa;
  border-radius: 12px;
}

.tip-emoji {
  font-size: 24px;
}

.tip-text {
  color: #666;
  font-size: 14px;
}

.share-btn {
  float: right;
  margin-top: -5px;
}

.share-content p {
  color: #666;
  margin-bottom: 15px;
}

.share-babies {
  margin-bottom: 15px;
}

.share-baby-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px;
  background: #f5f7fa;
  border-radius: 8px;
  margin-bottom: 10px;
}

.share-baby-name {
  font-weight: bold;
  color: #333;
}

.share-baby-id {
  font-size: 16px;
  padding: 5px 15px;
}

.no-requests {
  text-align: center;
  padding: 20px;
}

.requests-list {
  max-height: 400px;
  overflow-y: auto;
}

.request-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px;
  border-bottom: 1px solid #eee;
}

.request-item:last-child {
  border-bottom: none;
}

.request-name {
  font-weight: bold;
  color: #333;
}

.request-time {
  font-size: 12px;
  color: #999;
  margin-top: 4px;
}

.request-actions {
  display: flex;
  gap: 8px;
}

.baby-id {
  font-size: 12px;
  color: #999;
  margin-top: 4px;
}

.join-row {
  margin-top: 20px;
}

.join-card {
  border-radius: 20px;
}

.join-content {
  display: flex;
  align-items: center;
  gap: 20px;
  padding: 10px 0;
}

.join-icon {
  font-size: 50px;
}

.join-text {
  flex: 1;
}

.join-title {
  font-size: 20px;
  font-weight: bold;
  color: #333;
}

.join-desc {
  font-size: 14px;
  color: #666;
  margin-top: 5px;
}

.join-actions {
  display: flex;
  gap: 10px;
}
</style>
