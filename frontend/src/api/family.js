import axios from './axios'

// 获取家庭共享的宝宝
export const getSharedBabies = () => {
  return axios.get('/api/family/babies')
}

// 申请加入家庭（通过宝宝ID）
export const requestJoin = (babyId, username) => {
  return axios.post('/api/family/request-join', { babyId, username })
}

// 获取待处理的加入申请
export const getPendingRequests = () => {
  return axios.get('/api/family/pending-requests')
}

// 处理申请（审批/拒绝）
export const handleRequest = (requestId, action) => {
  return axios.post('/api/family/handle-request', { requestId, action })
}