<template>
  <div class="feeding-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>喂养管理</span>
          <div class="header-actions">
            <el-select v-model="selectedBabyId" placeholder="选择宝宝" style="width: 150px; margin-right: 10px" v-if="userStore.babies.length > 0">
              <el-option v-for="baby in userStore.babies" :key="baby.id" :label="baby.name" :value="baby.id" />
            </el-select>
            <el-button type="primary" @click="handleAdd" :disabled="!selectedBabyId">添加辅食</el-button>
            <el-button type="success" @click="handleAddMilk" :disabled="!selectedBabyId">添加奶量</el-button>
          </div>
        </div>
      </template>

      <el-tabs v-model="activeTab">
        <el-tab-pane label="辅食记录" name="solidFood">
          <el-table :data="solidFoodRecords" stripe style="width: 100%">
            <el-table-column prop="date" label="日期" width="120" />
            <el-table-column prop="mealTime" label="餐次" width="100" />
            <el-table-column prop="food" label="食物" />
            <el-table-column prop="amount" label="用量" width="100" />
            <el-table-column prop="reaction" label="反应" width="120" />
            <el-table-column label="操作" width="120">
              <template #default="{ row }">
                <el-button link type="primary" @click="handleEdit(row)">编辑</el-button>
                <el-button link type="danger" @click="handleDelete(row)">删除</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-tab-pane>
        <el-tab-pane label="奶量记录" name="milk">
          <el-table :data="milkRecords" stripe style="width: 100%">
            <el-table-column prop="date" label="日期" width="120" />
            <el-table-column prop="time" label="时间" width="100" />
            <el-table-column prop="amount" label="奶量(ml)" width="100" />
            <el-table-column prop="type" label="类型" width="100" />
            <el-table-column label="操作" width="120">
              <template #default="{ row }">
                <el-button link type="primary" @click="handleEditMilk(row)">编辑</el-button>
                <el-button link type="danger" @click="handleDeleteMilk(row)">删除</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-tab-pane>
        <el-tab-pane label="作息时间" name="schedule">
          <div class="schedule-list">
            <el-timeline v-if="scheduleRecords.length > 0">
              <el-timeline-item
                v-for="(item, index) in scheduleRecords"
                :key="index"
                :timestamp="item.date"
                placement="top"
              >
                <el-card>
                  <h4>{{ item.title }}</h4>
                  <p>{{ item.content }}</p>
                </el-card>
              </el-timeline-item>
            </el-timeline>
            <el-empty v-else description="暂无作息记录" />
          </div>
        </el-tab-pane>
      </el-tabs>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑辅食记录' : '添加辅食记录'" width="500px">
      <el-form :model="form" :rules="rules" ref="formRef" label-width="100px">
        <el-form-item label="日期" prop="date">
          <el-date-picker
            v-model="form.date"
            type="date"
            placeholder="选择日期"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="餐次" prop="mealTime">
          <el-select v-model="form.mealTime" placeholder="请选择" style="width: 100%">
            <el-option label="早餐" value="breakfast" />
            <el-option label="午餐" value="lunch" />
            <el-option label="晚餐" value="dinner" />
            <el-option label="加餐" value="snack" />
          </el-select>
        </el-form-item>
        <el-form-item label="食物" prop="food">
          <el-input v-model="form.food" placeholder="请输入食物名称" />
        </el-form-item>
        <el-form-item label="用量" prop="amount">
          <el-input v-model="form.amount" placeholder="如：50g" />
        </el-form-item>
        <el-form-item label="反应" prop="reaction">
          <el-input v-model="form.reaction" placeholder="宝宝的反应" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="milkDialogVisible" :title="isEditMilk ? '编辑奶量记录' : '添加奶量记录'" width="500px">
      <el-form :model="milkForm" :rules="milkRules" ref="milkFormRef" label-width="100px">
        <el-form-item label="日期" prop="date">
          <el-date-picker
            v-model="milkForm.date"
            type="date"
            placeholder="选择日期"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="时间" prop="time">
          <el-time-picker
            v-model="milkForm.time"
            placeholder="选择时间"
            value-format="HH:mm:ss"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="奶量" prop="amount">
          <el-input-number v-model="milkForm.amount" :min="0" :max="500" :step="10" />
        </el-form-item>
        <el-form-item label="类型" prop="type">
          <el-select v-model="milkForm.type" placeholder="请选择" style="width: 100%">
            <el-option label="母乳" value="breast" />
            <el-option label="配方奶" value="formula" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="milkDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleMilkSubmit">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, watch } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getFeedingRecords, addFeedingRecord, updateFeedingRecord, deleteFeedingRecord } from '@/api/user'
import { useUserStore } from '@/stores/user'
import dayjs from 'dayjs'

const userStore = useUserStore()
const activeTab = ref('solidFood')
const solidFoodRecords = ref([])
const milkRecords = ref([])
const scheduleRecords = ref([])
const dialogVisible = ref(false)
const milkDialogVisible = ref(false)
const isEdit = ref(false)
const isEditMilk = ref(false)
const formRef = ref(null)
const milkFormRef = ref(null)
const selectedBabyId = ref(null)

const form = reactive({
  id: null,
  date: '',
  mealTime: '',
  food: '',
  amount: '',
  reaction: ''
})

const milkForm = reactive({
  id: null,
  date: '',
  time: '',
  amount: 0,
  type: 'formula'
})

const rules = {
  date: [{ required: true, message: '请选择日期', trigger: 'change' }],
  mealTime: [{ required: true, message: '请选择餐次', trigger: 'change' }],
  food: [{ required: true, message: '请输入食物名称', trigger: 'blur' }]
}

const milkRules = {
  date: [{ required: true, message: '请选择日期', trigger: 'change' }],
  time: [{ required: true, message: '请选择时间', trigger: 'change' }],
  amount: [{ required: true, message: '请输入奶量', trigger: 'blur' }],
  type: [{ required: true, message: '请选择类型', trigger: 'change' }]
}

const loadFeedingRecords = async () => {
  if (!selectedBabyId.value) {
    solidFoodRecords.value = []
    milkRecords.value = []
    return
  }
  try {
    // 加载辅食记录
    const solidRes = await getFeedingRecords(selectedBabyId.value, 'solidFood')
    solidFoodRecords.value = solidRes.data || []
    // 加载奶量记录
    const milkRes = await getFeedingRecords(selectedBabyId.value, 'milk')
    milkRecords.value = milkRes.data || []
  } catch (error) {
    console.error('获取喂养记录失败', error)
    ElMessage.error('获取喂养记录失败')
  }
}

const handleBabyChange = () => {
  loadFeedingRecords()
}

watch(selectedBabyId, handleBabyChange)

const handleAdd = () => {
  isEdit.value = false
  Object.assign(form, { id: null, date: dayjs().format('YYYY-MM-DD'), mealTime: 'breakfast', food: '', amount: '', reaction: '' })
  dialogVisible.value = true
}

const handleEdit = (row) => {
  isEdit.value = true
  Object.assign(form, { ...row, date: row.date })
  dialogVisible.value = true
}

const handleDelete = async (row) => {
  try {
    await ElMessageBox.confirm(`确定要删除这条辅食记录吗？`, '提示', { type: 'warning' })
    await deleteFeedingRecord(row.id)
    ElMessage.success('删除成功')
    loadFeedingRecords()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

const handleSubmit = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  try {
    const submitData = {
      ...form,
      babyId: selectedBabyId.value,
      type: 'solidFood'
    }
    if (isEdit.value) {
      await updateFeedingRecord(form.id, submitData)
    } else {
      await addFeedingRecord(submitData)
    }
    ElMessage.success(isEdit.value ? '更新成功' : '添加成功')
    dialogVisible.value = false
    loadFeedingRecords()
  } catch (error) {
    console.error('保存失败', error)
    ElMessage.error('保存失败')
  }
}

const handleAddMilk = () => {
  isEditMilk.value = false
  Object.assign(milkForm, { id: null, date: dayjs().format('YYYY-MM-DD'), time: dayjs().format('HH:mm:ss'), amount: 0, type: 'formula' })
  milkDialogVisible.value = true
}

const handleEditMilk = (row) => {
  isEditMilk.value = true
  Object.assign(milkForm, { ...row, time: row.time })
  milkDialogVisible.value = true
}

const handleDeleteMilk = async (row) => {
  try {
    await ElMessageBox.confirm(`确定要删除这条奶量记录吗？`, '提示', { type: 'warning' })
    await deleteFeedingRecord(row.id)
    ElMessage.success('删除成功')
    loadFeedingRecords()
  } catch (er