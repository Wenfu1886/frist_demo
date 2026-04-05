<template>
  <div class="diary-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span class="header-title">📔 育儿日记</span>
          <el-button type="primary" @click="handleAdd" class="add-btn">✏️ 写日记</el-button>
        </div>
      </template>

      <div class="filter-bar">
        <div class="date-filter">
          <el-date-picker
            v-model="filterDate"
            type="month"
            placeholder="选择月份查询"
            value-format="YYYY-MM"
            style="width: 180px"
            @change="loadDiaries"
          />
          <el-button @click="clearFilter" style="margin-left: 10px">重置</el-button>
        </div>
        <div class="category-filter">
          <el-select v-model="filterCategory" placeholder="分类筛选" clearable style="width: 120px" @change="loadDiaries">
            <el-option label="全部" value="" />
            <el-option label="日常" value="日常" />
            <el-option label="喂养" value="喂养" />
            <el-option label="早教" value="早教" />
            <el-option label="健康" value="健康" />
            <el-option label="出行" value="出行" />
          </el-select>
        </div>
      </div>

      <div class="diary-list" v-if="diaries.length > 0">
        <el-card v-for="diary in diaries" :key="diary.id" class="diary-card" shadow="hover">
          <template #header>
            <div class="card-header">
              <div class="diary-title">
                <span class="diary-date">{{ diary.date }}</span>
                <span class="diary-category">
                  <el-tag size="small" :type="getCategoryType(diary.category)">{{ diary.category }}</el-tag>
                </span>
                <span class="diary-mood">{{ getMoodEmoji(diary.mood) }} {{ diary.mood }}</span>
                <span class="diary-title-text">{{ diary.title }}</span>
              </div>
              <el-dropdown @command="(cmd) => handleCommand(cmd, diary)">
                <span class="el-dropdown-link">
                  <el-icon><MoreFilled /></el-icon>
                </span>
                <template #dropdown>
                  <el-dropdown-menu>
                    <el-dropdown-item command="edit">✏️ 编辑</el-dropdown-item>
                    <el-dropdown-item command="delete" style="color: #f56c6c">🗑️ 删除</el-dropdown-item>
                  </el-dropdown-menu>
                </template>
              </el-dropdown>
            </div>
          </template>
          <div class="diary-content">
            <p>{{ diary.content }}</p>
            <div class="diary-images" v-if="diary.images && diary.images.length > 0">
              <el-image
                v-for="(img, index) in parseImages(diary.images)"
                :key="index"
                :src="getImageUrl(img)"
                :preview-src-list="parseImages(diary.images).map(i => getImageUrl(i))"
                style="width: 80px; height: 80px; margin-right: 8px; border-radius: 8px"
                fit="cover"
              />
            </div>
          </div>
          <div class="diary-footer" v-if="diary.babyName">
            <span class="baby-tag">👶 {{ diary.babyName }}</span>
          </div>
        </el-card>
      </div>
      <el-empty v-else description="暂无日记，记录一下育儿的点滴吧！" :image-size="80">
        <template #image>
          <span style="font-size: 60px">📔</span>
        </template>
      </el-empty>

      <el-pagination
        v-if="total > 0"
        class="pagination"
        background
        layout="prev, pager, next, total"
        :total="total"
        :page-size="pageSize"
        :current-page="currentPage"
        @current-change="handlePageChange"
      />
    </el-card>

    <el-dialog v-model="dialogVisible" :title="isEdit ? '✏️ 编辑日记' : '📝 写日记'" width="600px" class="diary-dialog">
      <el-form :model="form" :rules="rules" ref="formRef" label-width="80px">
        <el-form-item label="日记标题" prop="title">
          <el-input v-model="form.title" placeholder="请输入日记标题" size="large" />
        </el-form-item>
        <el-form-item label="日记日期" prop="date">
          <el-date-picker
            v-model="form.date"
            type="date"
            placeholder="选择日期"
            value-format="YYYY-MM-DD"
            style="width: 100%"
            size="large"
          />
        </el-form-item>
        <el-form-item label="关联宝宝" prop="babyId">
          <el-select v-model="form.babyId" placeholder="请选择宝宝（可选）" style="width: 100%" clearable>
            <el-option
              v-for="baby in babies"
              :key="baby.id"
              :label="baby.name"
              :value="baby.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="分类" prop="category">
          <el-select v-model="form.category" placeholder="请选择" style="width: 100%">
            <el-option label="�日常" value="日常" />
            <el-option label="🍼喂养" value="喂养" />
            <el-option label="📚早教" value="早教" />
            <el-option label="🏥健康" value="健康" />
            <el-option label="🚗出行" value="出行" />
          </el-select>
        </el-form-item>
        <el-form-item label="心情" prop="mood">
          <el-select v-model="form.mood" placeholder="请选择" style="width: 100%">
            <el-option label="😊 开心" value="开心" />
            <el-option label="😌 平静" value="平静" />
            <el-option label="😟 担忧" value="担忧" />
            <el-option label="😫 疲惫" value="疲惫" />
          </el-select>
        </el-form-item>
        <el-form-item label="日记内容" prop="content">
          <el-input
            v-model="form.content"
            type="textarea"
            :rows="6"
            placeholder="记录今天的育儿点滴..."
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false" size="large">取消</el-button>
        <el-button type="primary" @click="handleSubmit" :loading="loading" size="large" class="submit-btn">
          {{ isEdit ? '保存' : '发布' }}
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getDiaries, addDiary, updateDiary, deleteDiary, getBabies } from '@/api/user'

const diaries = ref([])
const babies = ref([])
const filterDate = ref('')
const filterCategory = ref('')
const dialogVisible = ref(false)
const isEdit = ref(false)
const loading = ref(false)
const formRef = ref(null)
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)

const form = reactive({
  id: null,
  title: '',
  date: '',
  babyId: null,
  category: '日常',
  mood: '开心',
  content: '',
  images: ''
})

const rules = {
  title: [{ required: true, message: '请输入标题', trigger: 'blur' }],
  date: [{ required: true, message: '请选择日期', trigger: 'change' }],
  content: [{ required: true, message: '请输入内容', trigger: 'blur' }]
}

const getMoodEmoji = (mood) => {
  const emojis = { '开心': '😊', '平静': '😌', '担忧': '😟', '疲惫': '😫' }
  return emojis[mood] || '😊'
}

const getCategoryType = (category) => {
  const types = { '日常': '', '喂养': 'success', '早教': 'warning', '健康': 'danger', '出行': 'info' }
  return types[category] || ''
}

const parseImages = (images) => {
  if (!images) return []
  if (typeof images === 'string') {
    try {
      return JSON.parse(images)
    } catch {
      return images.split(',').filter(Boolean)
    }
  }
  return images
}

const getImageUrl = (img) => {
  if (!img) return ''
  if (img.startsWith('http') || img.startsWith('data:')) return img
  return `http://localhost:8081${img}`
}

const loadBabies = async () => {
  try {
    const res = await getBabies()
    babies.value = res.data || []
  } catch (error) {
    console.error('获取宝宝列表失败', error)
  }
}

const loadDiaries = async () => {
  try {
    const params = {
      page: currentPage.value,
      size: pageSize.value
    }
    if (filterDate.value) {
      params.month = filterDate.value
    }
    const res = await getDiaries(params)
    diaries.value = res.data.records || []
    total.value = res.data.total || 0
  } catch (error) {
    console.error('获取日记列表失败', error)
  }
}

const handleAdd = () => {
  isEdit.value = false
  Object.assign(form, {
    id: null,
    title: '',
    date: new Date().toISOString().split('T')[0],
    babyId: null,
    category: '日常',
    mood: '开心',
    content: '',
    images: ''
  })
  dialogVisible.value = true
}

const handleEdit = (diary) => {
  isEdit.value = true
  Object.assign(form, diary)
  dialogVisible.value = true
}

const handleDelete = async (diary) => {
  try {
    await ElMessageBox.confirm(`确定要删除日记"${diary.title}"吗？`, '🗑️ 确认删除', {
      type: 'warning'
    })
    await deleteDiary(diary.id)
    ElMessage.success('删除成功')
    loadDiaries()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

const handleCommand = (command, diary) => {
  if (command === 'edit') {
    handleEdit(diary)
  } else if (command === 'delete') {
    handleDelete(diary)
  }
}

const handleSubmit = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return

  loading.value = true
  try {
    const submitData = { ...form }
    if (isEdit.value) {
      await updateDiary(form.id, submitData)
      ElMessage.success('更新成功')
    } else {
      await addDiary(submitData)
      ElMessage.success('发布成功')
    }
    dialogVisible.value = false
    loadDiaries()
  } catch (error) {
    ElMessage.error(isEdit.value ? '更新失败' : '发布失败')
  } finally {
    loading.value = false
  }
}

const handlePageChange = (page) => {
  currentPage.value = page
  loadDiaries()
}

const clearFilter = () => {
  filterDate.value = ''
  filterCategory.value = ''
  loadDiaries()
}

onMounted(() => {
  loadBabies()
  loadDiaries()
})
</script>

<style scoped>
.diary-container {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.header-title {
  font-size: 18px;
  font-weight: 500;
}

.add-btn {
  background: linear-gradient(135deg, #ff6b6b 0%, #ff8e72 100%);
  border: none;
  border-radius: 20px;
}

.filter-bar {
  display: flex;
  justify-content: space-between;
  margin-bottom: 20px;
  padding: 12px;
  background: #f5f7fa;
  border-radius: 12px;
}

.date-filter {
  display: flex;
  align-items: center;
}

.category-filter {
  display: flex;
  align-items: center;
}

.diary-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.diary-card {
  border-radius: 16px;
  transition: transform 0.2s;
}

.diary-card:hover {
  transform: translateX(4px);
}

.diary-title {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}

.diary-date {
  color: #909399;
  font-size: 14px;
}

.diary-category {
  margin-right: 8px;
}

.diary-mood {
  font-size: 14px;
  color: #666;
}

.diary-title-text {
  font-weight: bold;
  font-size: 16px;
  color: #333;
}

.diary-content {
  padding: 12px 0;
}

.diary-content p {
  margin: 0 0 12px 0;
  line-height: 1.8;
  color: #555;
}

.diary-images {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.diary-footer {
  margin-top: 12px;
  padding-top: 12px;
  border-top: 1px dashed #eee;
}

.baby-tag {
  font-size: 13px;
  color: #909399;
}

.pagination {
  margin-top: 20px;
  justify-content: center;
}

.diary-dialog :deep(.el-dialog) {
  border-radius: 20px;
}

.submit-btn {
  background: linear-gradient(135deg, #ff6b6b 0%, #ff8e72 100%);
  border: none;
  border-radius: 20px;
}
</style>
