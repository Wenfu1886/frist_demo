import axios from './axios'

export const login = (data) => {
  return axios.post('/api/auth/login', data)
}

export const register = (data) => {
  return axios.post('/api/auth/register', data)
}

export const getUserInfo = () => {
  return axios.get('/api/user/info')
}

export const getUserStats = () => {
  return axios.get('/api/user/stats')
}

export const updateUserInfo = (data) => {
  return axios.put('/api/user/info', data)
}

export const uploadAvatar = (file) => {
  const formData = new FormData()
  formData.append('file', file)
  return axios.post('/api/user/avatar', formData, {
    headers: {
      'Content-Type': 'multipart/form-data'
    }
  })
}

export const getBabies = () => {
  return axios.get('/api/baby')
}

export const addBaby = (data) => {
  return axios.post('/api/baby', data)
}

export const updateBaby = (id, data) => {
  return axios.put(`/api/baby/${id}`, data)
}

export const deleteBaby = (id) => {
  return axios.delete(`/api/baby/${id}`)
}

export const uploadBabyAvatar = (id, file) => {
  const formData = new FormData()
  formData.append('file', file)
  return axios.post(`/api/baby/${id}/avatar`, formData, {
    headers: {
      'Content-Type': 'multipart/form-data'
    }
  })
}

// 成长记录 API
export const getGrowthRecords = (babyId, page = 1, size = 10) => {
  return axios.get('/api/growth/records', { params: { babyId, page, size } })
}

export const addGrowthRecord = (data) => {
  return axios.post('/api/growth/record', data)
}

export const updateGrowthRecord = (id, data) => {
  return axios.put(`/api/growth/record/${id}`, data)
}

export const deleteGrowthRecord = (id) => {
  return axios.delete(`/api/growth/record/${id}`)
}

// 疫苗记录 API
export const getVaccineRecords = (babyId) => {
  return axios.get('/api/growth/vaccines', { params: { babyId } })
}

export const addVaccineRecord = (data) => {
  return axios.post('/api/growth/vaccine', data)
}

export const updateVaccineRecord = (id, data) => {
  return axios.put(`/api/growth/vaccine/${id}`, data)
}

export const deleteVaccineRecord = (id) => {
  return axios.delete(`/api/growth/vaccine/${id}`)
}

// 喂养记录 API
export const getFeedingRecords = (babyId, type) => {
  return axios.get('/api/feeding/records', { params: { babyId, type } })
}

export const addFeedingRecord = (data) => {
  return axios.post('/api/feeding/record', data)
}

export const updateFeedingRecord = (id, data) => {
  return axios.put(`/api/feeding/record/${id}`, data)
}

export const deleteFeedingRecord = (id) => {
  return axios.delete(`/api/feeding/record/${id}`)
}

// 日记 API
export const getDiaries = (params) => {
  return axios.get('/api/diary', { params })
}

export const addDiary = (data) => {
  return axios.post('/api/diary', data)
}

export const updateDiary = (id, data) => {
  return axios.put(`/api/diary/${id}`, data)
}

export const deleteDiary = (id) => {
  return axios.delete(`/api/diary/${id}`)
}

// 社区 API
export const getPosts = (params) => {
  return axios.get('/api/community/posts', { params })
}

export const addPost = (data) => {
  return axios.post('/api/community/post', data)
}

export const deletePost = (id) => {
  return axios.delete(`/api/community/post/${id}`)
}

export const likePost = (id) => {
  return axios.post(`/api/community/post/${id}/like`)
}

export const getComments = (postId) => {
  return axios.get(`/api/community/post/${postId}/comments`)
}

export const addComment = (postId, data) => {
  return axios.post(`/api/community/post/${postId}/comment`, data)
}

export const deleteComment = (id) => {
  return axios.delete(`/api/community/comment/${id}`)
}
