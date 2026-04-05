<template>
  <div class="growth-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>📈 成长记录</span>
          <el-button type="primary" @click="handleAdd" class="add-btn">➕ 添加记录</el-button>
        </div>
      </template>

      <div class="baby-selector">
        <span class="selector-label">选择宝宝：</span>
        <el-select v-model="selectedBabyId" placeholder="请选择宝宝" style="width: 200px">
          <el-option
            v-for="baby in babies"
            :key="baby.id"
            :label="baby.name"
            :value="baby.id"
          />
        </el-select>
      </div>

      <el-tabs v-model="activeTab">
        <el-tab-pane label="📏 身高体重" name="heightWeight">
          <el-table :data="records" stripe style="width: 100%" v-if="records.length > 0">
            <el-table-column prop="recordDate" label="日期" width="120" />
            <el-table-column prop="height" label="身高(cm)" width="100">
              <template #default="{ row }">
                {{ row.height || '-' }}
              </template>
            </el-table-column>
            <el-table-column prop="weight" label="体重(kg)" width="100">
              <template #default="{ row }">
                {{ row.weight || '-' }}
              </template>
            </el-table-column>
            <el-table-column prop="headCircumference" label="头围(cm)" width="100">
              <template #default="{ row }">
                {{ row.headCircumference || '-' }}
              </template>
            </el-table-column>
            <el-table-column prop="milestone" label="里程碑">
              <template #default="{ row }">
                {{ row.milestone || '-' }}
              </template>
            </el-table-column>
            <el-table-column label="操作" width="120">
              <template #default="{ row }">
                <el-button link type="primary" @click="handleEdit(row)">✏️ 编辑</el-button>
                <el-button link type="danger" @click="handleDelete(row)">🗑️ 删除</el-button>
              </template>
            </el-table-column>
          </el-table>
          <el-empty v-else description="还没有成长记录，点击右上角添加" :image-size="80">
            <template #image>
              <span style="font-size: 60px">📏</span>
            </template>
          </el-empty>
        </el-tab-pane>

        <el-tab-pane label="💉 疫苗接种" name="vaccine">
          <el-table :data="vaccineRecords" stripe style="width: 100%" v-if="vaccineRecords.length > 0">
            <el-table-column prop="vaccineName" label="疫苗名称" />
            <el-table-column prop="vaccineDate" label="接种日期" width="120" />
            <el-table-column prop="nextDate" label="下次接种日期" width="120">
              <template #default="{ row }">
                {{ row.nextDate || '-' }}
              </template>
            </el-table-column>
            <el-table-column prop="hospital" label="接种医院">
              <template #default="{ row }">
                {{ row.hospital || '-' }}
              </template>
            </el-table-column>
            <el-table-column label="操作" width="120">
              <template #default="{ row }">
                <el-button link type="primary" @click="handleEditVaccine(row)">✏️ 编辑</el-button>
                <el-button link type="danger" @click="handleDeleteVaccine(row)">🗑️ 删除</el-button>
              </template>
            </el-table-column>
          </el-table>
          <el-empty v-else description="还没有疫苗记录，点击右上角添加" :image-size="80">
            <template #image>
              <span style="font-size: 60px">💉</span>
            </template>
          </el-empty>
          <el-button type="primary" @click="showVaccineDialog" class="add-vaccine-btn" style="margin-top: 20px;">➕ 添加疫苗记录</el-button>
        </el-tab-pane>
      </el-tabs>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="isEdit ? '✏️ 编辑记录' : '➕ 添加记录'" width="500px" class="growth-dialog">
      <el-form :model="form" :rules="rules" ref="formRef" label-width="100px">
        <el-form-item label="记录日期" prop="recordDate">
          <el-date-picker
            v-model="form.recordDate"
            type="date"
            placeholder="选择日期"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="身高(cm)" prop="height">
          <el-input-number v-model="form.height" :min="0" :max="200" :precision="1" style="width: 100%" />
        </el-form-item>
        <el-form-item label="体重(kg)" prop="weight">
          <el-input-number v-model="form.weight" :min="0" :max="50" :precision="1" style="width: 100%" />
        </el-form-item>
        <el-form-item label="头围(cm)" prop="headCircumference">
          <el-input-number v-model="form.headCircumference" :min="0" :max="60" :precision="1" style="width: 100%" />
        </el-form-item>
        <el-form-item label="里程碑" prop="milestone">
          <el-input v-model="form.milestone" type="textarea" placeholder="记录宝宝的重要时刻，如：学会走路、第一次叫妈妈..." />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false" size="large">取消</el-button>
        <el-button type="primary" @click="handleSubmit" :loading="loading" size="large" class="submit-btn">确定</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="vaccineDialogVisible" :title="isEditVaccine ? '✏️ 编辑疫苗记录' : '➕ 添加疫苗记录'" width="500px" class="growth-dialog">
      <el-form :model="vaccineForm" :rules="vaccineRules" ref="vaccineFormRef" label-width="100px">
        <el-form-item label="疫苗名称" prop="vaccineName">
          <el-input v-model="vaccineForm.vaccineName" placeholder="请输入疫苗名称" />
        </el-form-item>
        <el-form-item label="接种日期" prop="vaccineDate">
          <el-date-picker
            v-model="vaccineForm.vaccineDate"
            type="date"
            placeholder="选择日期"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="下次接种" prop="nextDate">
          <el-date-picker
            v-model="vaccineForm.nextDate"
            type="date"
            placeholder="选择日期"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="接种医院" prop="hospital">
          <el-input v-model="vaccineForm.hospital" placeholder="请输入接种医院" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="vaccineDialogVisible = false" size="large">取消</el-button>
        <el-button type="primary" @click="handleVaccineSubmit" :loading="loading" size="large" class="submit-btn">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, watch, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getBabies, getGrowthRecords, addGrowthRecord, updateGrowthRecord, deleteGrowthRecord, getVaccineRecords, addVaccineRecord, updateVaccineRecord, deleteVaccineRecord } from '@/api/user'

const activeTab = ref('heightWeight')
const records = ref([])
const vaccineRecords = ref([])
const babies = ref([])
const selectedBabyId = ref(null)
const dialogVisible = ref(false)
const vaccineDialogVisible = ref(false)
const isEdit = ref(false)
const isEditVaccine = ref(false)
const loading = ref(false)
const formRef = ref(null)
const vaccineFormRef = ref(null)

const form = reactive({
  id: null,
  babyId: null,
  recordDate: '',
  height: null,
  weight: null,
  headCircumference: null,
  milestone: ''
})

const vaccineForm = reactive({
  id: null,
  babyId: null,
  vaccineName: '',
  vaccineDate: '',
  nextDate: '',
  hospital: ''
})

const rules = {
  recordDate: [{ required: true, message: '请选择日期', trigger: 'change' }]
}

const vaccineRules = {
  vaccineName: [{ required: true, message: '请输入疫苗名称', trigger: 'blur' }],
  vaccineDate: [{ required: true, message: '请选择接种日期', trigger: 'change' }]
}

const loadBabies = async () => {
  try {
    const res = await getBabies()
    babies.value = res.data || []
    if (babies.value.length > 0 && !selectedBabyId.value) {
      selectedBabyId.value = babies.value[0].id
    }
  } catch (error) {
    console.error('获取宝宝列表失败', error)
  }
}

const loadRecords = async () => {
  if (!selectedBabyId.value) {
    records.value = []
    return
  }
  try {
    const res = await getGrowthRecords(selectedBabyId.value)
    records.value = res.data.records || []
  } catch (error) {
    console.error('获取成长记录失败', error)
  }
}

const loadVaccineRecords = async () => {
  if (!selectedBabyId.value) {
    vaccineRecords.value = []
    return
  }
  try {
    const res = await getVaccineRecords(selectedBabyId.value)
    vaccineRecords.value = res.data || []
  } catch (error) {
    console.error('获取疫苗记录失败', error)
  }
}

watch(selectedBabyId, () => {
  loadRecords()
  loadVaccineRecords()
})

const handleAdd = () => {
  isEdit.value = false
  form.id = null
  form.babyId = selectedBabyId.value
  form.recordDate = ''
  form.height = null
  form.weight = null
  form.headCircumference = null
  form.milestone = ''
  dialogVisible.value = true
}

const handleEdit = (row) => {
  isEdit.value = true
  Object.assign(form, row)
  dialogVisible.value = true
}

const handleDelete = async (row) => {
  try {
    await ElMessageBox.confirm('确定要删除这条成长记录吗？', '🗑️ 确认删除', { type: 'warning' })
    await deleteGrowthRecord(row.id)
    ElMessage.success('删除成功')
    loadRecords()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

const handleSubmit = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return

  loading.value = true
  try {
    form.babyId = selectedBabyId.value
    if (isEdit.value) {
      await updateGrowthRecord(form.id, form)
      ElMessage.success('更新成功')
    } else {
      await addGrowthRecord(form)
      ElMessage.success('添加成功')
    }
    dialogVisible.value = false
    loadRecords()
  } catch (error) {
    ElMessage.error(isEdit.value ? '更新失败' : '添加失败')
  } finally {
    loading.value = false
  }
}

const showVaccineDialog = () => {
  isEditVaccine.value = false
  vaccineForm.id = null
  vaccineForm.babyId = selectedBabyId.value
  vaccineForm.vaccineName = ''
  vaccineForm.vaccineDate = ''
  vaccineForm.nextDate = ''
  vaccineForm.hospital = ''
  vaccineDialogVisible.value = true
}

const handleEditVaccine = (row) => {
  isEditVaccine.value = true
  Object.assign(vaccineForm, row)
  vaccineDialogVisible.value = true
}

const handleDeleteVaccine = async (row) => {
  try {
    await ElMessageBox.confirm('确定要删除这条疫苗记录吗？', '🗑️ 确认删除', { type: 'warning' })
    await deleteVaccineRecord(row.id)
    ElMessage.success('删除成功')
    loadVaccineRecords()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

const handleVaccineSubmit = async () => {
  const valid = await vaccineFormRef.value.validate().catch(() => false)
  if (!valid) return

  loading.value = true
  try {
    vaccineForm.babyId = selectedBabyId.value
    if (isEditVaccine.value) {
      await updateVaccineRecord(vaccineForm.id, vaccineForm)
      ElMessage.success('更新成功')
    } else {
      await addVaccineRecord(vaccineForm)
      ElMessage.success('添加成功')
    }
    vaccineDialogVisible.value = false
    loadVaccineRecords()
  } catch (error) {
    ElMessage.error(isEditVaccine.value ? '更新失败' : '添加失败')
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadBabies()
})
</script>

<style scoped>
.growth-container {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.card-header span {
  font-size: 18px;
  font-weight: 500;
}

.add-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  border-radius: 20px;
}

.baby-selector {
  margin-bottom: 20px;
  padding: 12px;
  background: #f5f7fa;
  border-radius: 12px;
  display: flex;
  align-items: center;
}

.selector-label {
  margin-right: 12px;
  color: #666;
  font-weight: 500;
}

.growth-dialog :deep(.el-dialog) {
  border-radius: 20px;
}

.submit-btn {
  background: linear-gradient(135deg, #ff6b6b 0%, #ff8e72 100%);
  border: none;
  border-radius: 20px;
}

.add-vaccine-btn {
  background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
  border: none;
  border-radius: 20px;
}
</style>
