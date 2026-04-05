# 育儿助手 - Parenting Assistant

一个全面的育儿管理系统，帮助父母记录宝宝成长、喂养管理、育儿日记和社区交流。

## 功能特性

### 1. 用户管理
- 用户注册和登录（JWT认证）
- 个人资料管理
- 支持多宝宝管理

### 2. 成长记录
- 身高/体重/头围记录
- 疫苗接种记录
- 成长里程碑记录

### 3. 喂养管理
- 辅食记录
- 奶量记录
- 作息时间表

### 4. 育儿日记
- 日记撰写和编辑
- 图片上传
- 分类和心情标签

### 5. 社区交流
- 帖子发布和浏览
- 评论互动
- 点赞功能

## 技术栈

### 前端
- Vue 3 + Vite
- Element Plus
- Pinia (状态管理)
- Vue Router
- Axios

### 后端
- Spring Boot 3.2
- MyBatis-Plus
- MySQL
- JWT 认证

## 项目结构

```
frist_demo/
├── frontend/           # Vue前端项目
│   ├── src/
│   │   ├── views/     # 页面组件
│   │   ├── components/# 公共组件
│   │   ├── stores/    # Pinia状态
│   │   ├── api/       # API接口
│   │   └── assets/    # 静态资源
│   └── package.json
├── backend/            # Spring Boot后端项目
│   ├── src/main/java/
│   │   └── com/parenting/
│   │       ├── controller/  # 控制器
│   │       ├── service/     # 业务逻辑
│   │       ├── mapper/      # 数据访问
│   │       ├── entity/      # 实体类
│   │       └── config/      # 配置类
│   └── pom.xml
├── backend/sql/        # 数据库脚本
└── README.md
```

## 快速开始

### 1. 初始化数据库

```bash
mysql -u root -p < backend/sql/init.sql
```

### 2. 启动后端

```bash
cd backend
# 确保已安装 Maven
mvn spring-boot:run
```

后端服务将在 http://localhost:8080 启动

### 3. 启动前端

```bash
cd frontend
npm install
npm run dev
```

前端应用将在 http://localhost:5173 启动

### 4. 访问应用

打开浏览器访问 http://localhost:5173

测试账号：
- 用户名：test
- 密码：123456

## API 接口

### 认证接口
- POST /api/auth/login - 用户登录
- POST /api/auth/register - 用户注册

### 用户接口
- GET /api/user/info - 获取用户信息
- PUT /api/user/info - 更新用户信息

### 宝宝接口
- GET /api/baby - 获取宝宝列表
- POST /api/baby - 添加宝宝
- PUT /api/baby/{id} - 更新宝宝信息
- DELETE /api/baby/{id} - 删除宝宝

### 成长记录接口
- GET /api/growth/records - 获取成长记录
- POST /api/growth/record - 添加成长记录

### 喂养接口
- GET /api/feeding/records - 获取喂养记录
- POST /api/feeding/record - 添加喂养记录

### 日记接口
- GET /api/diary - 获取日记列表
- POST /api/diary - 创建日记
- PUT /api/diary/{id} - 更新日记
- DELETE /api/diary/{id} - 删除日记

### 社区接口
- GET /api/community/posts - 获取帖子列表
- POST /api/community/post - 发布帖子
- POST /api/community/post/{id}/like - 点赞

## 开发说明

### 配置修改

后端配置文件：backend/src/main/resources/application.yml

主要配置项：
- 数据库连接信息
- JWT密钥和过期时间
- 服务端口

### 前端代理配置

前端开发环境通过代理访问后端API，配置在 frontend/vite.config.js
