<template>
  <div class="community-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span class="header-title">💬 育儿社区</span>
          <el-button type="primary" @click="handlePublish" class="publish-btn">📝 发布帖子</el-button>
        </div>
      </template>

      <div class="filter-bar">
        <el-tag
          v-for="tag in categoryTags"
          :key="tag.value"
          :type="selectedCategory === tag.value ? 'primary' : 'info'"
          style="margin-right: 10px; cursor: pointer; border-radius: 16px"
          @click="selectedCategory = tag.value; loadPosts()"
        >
          {{ tag.label }}
        </el-tag>
      </div>

      <div class="post-list" v-if="posts.length > 0">
        <el-card v-for="post in posts" :key="post.id" class="post-card" shadow="hover">
          <template #header>
            <div class="post-header">
              <div class="author-info">
                <el-avatar :size="40" :src="getAvatarUrl(post.userAvatar)">{{ post.username?.[0] || 'U' }}</el-avatar>
                <div class="author-detail">
                  <span class="author-name">{{ post.username || '匿名用户' }}</span>
                  <span class="post-time">{{ formatTime(post.createTime) }}</span>
                </div>
              </div>
              <el-tag size="small" :type="getCategoryType(post.category)">{{ post.category }}</el-tag>
            </div>
          </template>
          <div class="post-content" @click="openPost(post)">
            <h3 class="post-title">{{ post.title }}</h3>
            <p class="post-excerpt">{{ post.content }}</p>
            <div class="post-images" v-if="post.images">
              <el-image
                v-for="(img, index) in parseImages(post.images)"
                :key="index"
                :src="getImageUrl(img)"
                :preview-src-list="parseImages(post.images).map(i => getImageUrl(i))"
                style="width: 100px; height: 100px; margin-right: 8px; border-radius: 8px; cursor: pointer"
                fit="cover"
              />
            </div>
          </div>
          <div class="post-footer">
            <span class="action-item" @click="handleLike(post)">
              <el-icon :color="post.isLiked ? '#ff6b6b' : ''"><Star /></el-icon>
              {{ post.likes || 0 }}
            </span>
            <span class="action-item" @click="handleComment(post)">
              <el-icon><ChatDotRound /></el-icon>
              {{ post.commentCount || 0 }}
            </span>
            <span class="action-item">
              <el-icon><View /></el-icon>
              {{ post.views || 0 }}
            </span>
          </div>
        </el-card>
      </div>
      <el-empty v-else description="暂无帖子，快来发布第一篇吧！" :image-size="80">
        <template #image>
          <span style="font-size: 60px">💬</span>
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

    <!-- 发布帖子对话框 -->
    <el-dialog v-model="dialogVisible" title="📝 发布帖子" width="600px" class="post-dialog">
      <el-form :model="form" :rules="rules" ref="formRef" label-width="80px">
        <el-form-item label="帖子标题" prop="title">
          <el-input v-model="form.title" placeholder="请输入帖子标题" size="large" />
        </el-form-item>
        <el-form-item label="帖子分类" prop="category">
          <el-select v-model="form.category" placeholder="请选择" style="width: 100%">
            <el-option label="🍼 喂养" value="喂养" />
            <el-option label="📚 早教" value="早教" />
            <el-option label="🏥 健康" value="健康" />
            <el-option label="🌸 日常" value="日常" />
            <el-option label="🛒 好物推荐" value="好物推荐" />
          </el-select>
        </el-form-item>
        <el-form-item label="帖子内容" prop="content">
          <el-input
            v-model="form.content"
            type="textarea"
            :rows="6"
            placeholder="分享你的育儿经验、心得、问题..."
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false" size="large">取消</el-button>
        <el-button type="primary" @click="handleSubmit" :loading="loading" size="large" class="submit-btn">发布</el-button>
      </template>
    </el-dialog>

    <!-- 帖子详情和评论对话框 -->
    <el-dialog v-model="postDialogVisible" :title="currentPost?.title || '帖子详情'" width="700px" class="post-detail-dialog">
      <div class="post-detail" v-if="currentPost">
        <div class="post-detail-header">
          <div class="author-info">
            <el-avatar :size="48" :src="getAvatarUrl(currentPost.userAvatar)">{{ currentPost.username?.[0] }}</el-avatar>
            <div class="author-detail">
              <span class="author-name">{{ currentPost.username || '匿名用户' }}</span>
              <span class="post-time">{{ formatTime(currentPost.createTime) }}</span>
            </div>
          </div>
          <el-tag :type="getCategoryType(currentPost.category)">{{ currentPost.category }}</el-tag>
        </div>
        <div class="post-detail-content">
          <p>{{ currentPost.content }}</p>
          <div class="post-images" v-if="currentPost.images">
            <el-image
              v-for="(img, index) in parseImages(currentPost.images)"
              :key="index"
              :src="getImageUrl(img)"
              :preview-src-list="parseImages(currentPost.images).map(i => getImageUrl(i))"
              style="width: 150px; height: 150px; margin-right: 10px; margin-top: 10px; border-radius: 8px"
              fit="cover"
            />
          </div>
        </div>
      </div>

      <div class="comment-section">
        <h4>💬 评论 ({{ comments.length }})</h4>
        <div class="comment-list" v-if="comments.length > 0">
          <div v-for="comment in comments" :key="comment.id" class="comment-item">
            <div class="comment-header">
              <el-avatar :size="32" :src="getAvatarUrl(comment.userAvatar)">{{ comment.username?.[0] || 'U' }}</el-avatar>
              <div class="comment-info">
                <span class="comment-author">{{ comment.username || '匿名用户' }}</span>
                <span class="comment-time">{{ formatTime(comment.createTime) }}</span>
              </div>
              <el-button link type="danger" size="small" v-if="comment.userId === currentUserId" @click="handleDeleteComment(comment.id)">删除</el-button>
            </div>
            <div class="comment-content">{{ comment.content }}</div>
          </div>
        </div>
        <el-empty v-else description="暂无评论，快来发表第一条评论吧！" :image-size="60" />

        <div class="comment-input">
          <el-input
            v-model="commentContent"
            type="textarea"
            :rows="3"
            placeholder="写下你的评论..."
            style="margin-top: 16px"
          />
          <el-button type="primary" style="margin-top: 10px; border-radius: 20px" @click="submitComment" :loading="commentLoading">
            📤 发表评论
          </el-button>
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getPosts, addPost, deletePost, likePost, getComments, addComment, deleteComment as apiDeleteComment } from '@/api/user'
import { useUserStore } from '@/stores/user'

const userStore = useUserStore()
const currentUserId = ref(null)

const categoryTags = [
  { label: '全部', value: '' },
  { label: '🍼 喂养', value: '喂养' },
  { label: '📚 早教', value: '早教' },
  { label: '🏥 健康', value: '健康' },
  { label: '🌸 日常', value: '日常' },
  { label: '🛒 好物推荐', value: '好物推荐' }
]

const selectedCategory = ref('')
const posts = ref([])
const comments = ref([])
const dialogVisible = ref(false)
const postDialogVisible = ref(false)
const commentDialogVisible = ref(false)
const loading = ref(false)
const commentLoading = ref(false)
const formRef = ref(null)
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)
const currentPost = ref(null)
const commentContent = ref('')

const form = reactive({
  title: '',
  category: '日常',
  content: '',
  images: ''
})

const rules = {
  title: [{ required: true, message: '请输入标题', trigger: 'blur' }],
  category: [{ required: true, message: '请选择分类', trigger: 'change' }],
  content: [{ required: true, message: '请输入内容', trigger: 'blur' }]
}

const getCategoryType = (category) => {
  const types = { '喂养': 'success', '早教': 'warning', '健康': 'danger', '日常': 'info', '好物推荐': '' }
  return types[category] || 'info'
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

const getAvatarUrl = (avatar) => {
  if (!avatar) return ''
  if (avatar.startsWith('http') || avatar.startsWith('/uploads')) {
    return avatar.startsWith('/uploads') ? `http://localhost:8081${avatar}` : avatar
  }
  return avatar
}

const formatTime = (time) => {
  if (!time) return ''
  const d = new Date(time)
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')} ${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`
}

const loadPosts = async () => {
  try {
    const params = {
      page: currentPage.value,
      size: pageSize.value
    }
    if (selectedCategory.value) {
      params.category = selectedCategory.value
    }
    const res = await getPosts(params)
    posts.value = res.data.records || []
    total.value = res.data.total || 0
  } catch (error) {
    console.error('获取帖子列表失败', error)
  }
}

const handlePublish = () => {
  Object.assign(form, { title: '', category: '日常', content: '', images: '' })
  dialogVisible.value = true
}

const handleSubmit = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return

  loading.value = true
  try {
    await addPost(form)
    ElMessage.success('发布成功')
    dialogVisible.value = false
    loadPosts()
  } catch (error) {
    ElMessage.error('发布失败')
  } finally {
    loading.value = false
  }
}

const handleLike = async (post) => {
  try {
    await likePost(post.id)
    ElMessage.success('点赞成功')
    loadPosts()
  } catch (error) {
    ElMessage.error('点赞失败')
  }
}

const openPost = async (post) => {
  currentPost.value = post
  postDialogVisible.value = true
  await loadComments(post.id)
}

const handleComment = async (post) => {
  currentPost.value = post
  postDialogVisible.value = true
  await loadComments(post.id)
}

const loadComments = async (postId) => {
  try {
    const res = await getComments(postId)
    comments.value = res.data || []
  } catch (error) {
    console.error('获取评论失败', error)
  }
}

const submitComment = async () => {
  if (!commentContent.value.trim()) {
    ElMessage.warning('请输入评论内容')
    return
  }

  commentLoading.value = true
  try {
    await addComment(currentPost.value.id, { content: commentContent.value })
    ElMessage.success('评论成功')
    commentContent.value = ''
    await loadComments(currentPost.value.id)
    loadPosts() // 更新评论数
  } catch (error) {
    ElMessage.error('评论失败')
  } finally {
    commentLoading.value = false
  }
}

const handleDeleteComment = async (commentId) => {
  try {
    await ElMessageBox.confirm('确定要删除这条评论吗？', '提示', {
      type: 'warning'
    })
    await apiDeleteComment(commentId)
    ElMessage.success('删除成功')
    await loadComments(currentPost.value.id)
    loadPosts()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

const handlePageChange = (page) => {
  currentPage.value = page
  loadPosts()
}

onMounted(async () => {
  if (userStore.userInfo) {
    currentUserId.value = userStore.userInfo.id
  }
  loadPosts()
})
</script>

<style scoped>
.community-container {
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

.publish-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  border-radius: 20px;
}

.filter-bar {
  margin-bottom: 20px;
}

.post-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.post-card {
  border-radius: 16px;
  transition: transform 0.2s;
}

.post-card:hover {
  transform: translateX(4px);
}

.post-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.author-info {
  display: flex;
  align-items: center;
  gap: 12px;
}

.author-detail {
  display: flex;
  flex-direction: column;
}

.author-name {
  font-weight: bold;
  color: #333;
}

.post-time {
  font-size: 12px;
  color: #909399;
}

.post-content {
  padding: 12px 0;
  cursor: pointer;
}

.post-title {
  margin: 0 0 10px 0;
  font-size: 18px;
  color: #333;
}

.post-excerpt {
  margin: 0;
  color: #666;
  line-height: 1.8;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.post-images {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 12px;
}

.post-footer {
  display: flex;
  gap: 30px;
  padding-top: 12px;
  border-top: 1px solid #f0f0f0;
}

.action-item {
  display: flex;
  align-items: center;
  gap: 6px;
  color: #909399;
  cursor: pointer;
  font-size: 14px;
}

.action-item:hover {
  color: #667eea;
}

.pagination {
  margin-top: 20px;
  justify-content: center;
}

.post-dialog :deep(.el-dialog) {
  border-radius: 20px;
}

.submit-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  border-radius: 20px;
}

.post-detail-dialog :deep(.el-dialog) {
  border-radius: 20px;
}

.post-detail {
  border-bottom: 1px solid #eee;
  padding-bottom: 20px;
  margin-bottom: 20px;
}

.post-detail-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.post-detail-content {
  color: #333;
  line-height: 1.8;
}

.post-detail-content p {
  margin: 0;
}

.comment-section h4 {
  margin: 0 0 16px 0;
  color: #333;
}

.comment-list {
  max-height: 300px;
  overflow-y: auto;
}

.comment-item {
  padding: 12px 0;
  border-bottom: 1px solid #f5f5f5;
}

.comment-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 8px;
}

.comment-info {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.comment-author {
  font-weight: bold;
  font-size: 14px;
  color: #333;
}

.comment-time {
  font-size: 12px;
  color: #909399;
}

.comment-content {
  padding-left: 42px;
  color: #666;
  line-height: 1.6;
}
</style>
