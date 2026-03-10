# AI混剪工厂 - API接口文档

## 基础信息

- 基础URL: `http://localhost:8080`
- 文档URL: `http://localhost:8080/docs`

## 认证

### 登录

**请求**
```http
POST /api/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123"
}
```

**响应**
```json
{
  "success": true,
  "message": "登录成功",
  "data": {
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "user": {
      "id": "user_123",
      "email": "user@example.com",
      "username": "admin",
      "role": "admin"
    }
  }
}
```

### 注册

**请求**
```http
POST /api/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123",
  "username": "admin"
}
```

---

## 热点接口

### 发现热点

**请求**
```http
POST /api/trends/discover
Authorization: Bearer <token>
Content-Type: application/json

{
  "platforms": ["douyin", "xhs", "bilibili"],
  "limit": 20,
  "category": "科技"
}
```

**响应**
```json
{
  "success": true,
  "data": {
    "trends": [
      {
        "id": "trend_001",
        "platform": "douyin",
        "title": "ChatGPT使用技巧",
        "hot_value": 985000,
        "category": "科技",
        "tags": ["热门", "教程"],
        "url": "https://douyin.com/hot/xxx"
      }
    ],
    "total": 20,
    "timestamp": "2026-03-10T10:00:00Z"
  }
}
```

### 获取热点详情

**请求**
```http
GET /api/trends/{trend_id}
Authorization: Bearer <token>
```

---

## 脚本接口

### 生成脚本

**请求**
```http
POST /api/scripts/generate
Authorization: Bearer <token>
Content-Type: application/json

{
  "topic": "人工智能教程",
  "style": "口播",
  "duration": 60,
  "platform": "抖音"
}
```

**响应**
```json
{
  "success": true,
  "data": {
    "script_id": "script_001",
    "topic": "人工智能教程",
    "style": "口播",
    "duration": 60,
    "oral_script": {
      "hook": "你知道人工智能吗？",
      "content": "今天来聊聊人工智能...",
      "ending": "喜欢的话点个赞再走！"
    },
    "titles": [
      "必看！人工智能的5个技巧",
      "关于人工智能，你必须知道的事"
    ],
    "tags": ["人工智能", "干货"],
    "created_at": "2026-03-10T10:00:00Z"
  }
}
```

---

## 视频接口

### 创建视频任务

**请求**
```http
POST /api/videos/generate
Authorization: Bearer <token>
Content-Type: application/json

{
  "script_id": "script_001",
  "materials": [],
  "settings": {
    "voice": "xiaoxiao",
    "speed": 1.0,
    "duration": 60,
    "resolution": "1080x1920"
  }
}
```

**响应**
```json
{
  "success": true,
  "data": {
    "task_id": "task_001",
    "status": "processing",
    "progress": 0,
    "message": "视频生成任务已创建",
    "created_at": "2026-03-10T10:00:00Z"
  }
}
```

### 获取视频任务状态

**请求**
```http
GET /api/videos/tasks/{task_id}
Authorization: Bearer <token>
```

**响应**
```json
{
  "success": true,
  "data": {
    "task_id": "task_001",
    "status": "completed",
    "progress": 100,
    "output": {
      "video_url": "https://storage.example.com/videos/xxx.mp4",
      "duration": 60,
      "size": "15.2MB"
    }
  }
}
```

---

## 素材接口

### 素材列表

**请求**
```http
GET /api/materials?type=video&limit=20&offset=0
Authorization: Bearer <token>
```

**响应**
```json
{
  "success": true,
  "data": {
    "materials": [
      {
        "id": "material_001",
        "type": "video",
        "name": "素材1.mp4",
        "url": "https://storage.example.com/materials/xxx.mp4",
        "thumbnail": "https://storage.example.com/thumbs/xxx.jpg",
        "duration": 30,
        "size": "10MB",
        "tags": ["室内", "人物"]
      }
    ],
    "total": 100,
    "limit": 20,
    "offset": 0
  }
}
```

### 上传素材

**请求**
```http
POST /api/materials/upload
Authorization: Bearer <token>
Content-Type: multipart/form-data

file: <binary>
type: video
category: 教程
tags: ["AI", "教程"]
```

---

## 套餐接口

### 获取套餐列表

**请求**
```http
GET /api/plans
```

**响应**
```json
{
  "success": true,
  "data": {
    "plans": [
      {
        "id": "basic",
        "name": "基础版",
        "price": 199,
        "features": {
          "hot_trends": 200,
          "scripts": 300,
          "videos": 50
        }
      }
    ]
  }
}
```

### 获取使用量

**请求**
```http
GET /api/usage
Authorization: Bearer <token>
```

**响应**
```json
{
  "success": true,
  "data": {
    "hot_trends": {"used": 50, "total": 200},
    "scripts": {"used": 80, "total": 300},
    "videos": {"used": 10, "total": 50},
    "storage": {"used": 2.5, "total": 10}
  }
}
```

---

## 错误响应

所有接口的错误响应格式如下：

```json
{
  "success": false,
  "message": "错误信息",
  "code": "ERROR_CODE"
}
```

### 错误码

| 错误码 | 说明 |
|--------|------|
| UNAUTHORIZED | 未授权 |
| FORBIDDEN | 禁止访问 |
| NOT_FOUND | 资源不存在 |
| VALIDATION_ERROR | 参数验证失败 |
| QUOTA_EXCEEDED | 额度不足 |
| INTERNAL_ERROR | 服务器内部错误 |
