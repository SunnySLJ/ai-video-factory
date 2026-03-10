# AI混剪工厂 - 部署指南

## 环境要求

### 最低配置
- CPU: 4核
- 内存: 8GB
- 存储: 50GB
- 系统: Ubuntu 20.04+ / CentOS 8+

### 推荐配置
- CPU: 8核+
- 内存: 16GB+
- 存储: 100GB+
- 系统: Ubuntu 22.04+

## 快速部署（Docker Compose）

### 1. 克隆项目

```bash
git clone https://github.com/your-repo/ai-video-factory.git
cd ai-video-factory
```

### 2. 配置环境变量

```bash
cp .env.example .env
# 编辑 .env 文件，修改必要配置
```

### 3. 启动服务

```bash
docker-compose -f docker/docker-compose.yml up -d
```

### 4. 访问服务

- 管理后台: http://localhost:3000
- API文档: http://localhost:8080/docs

---

## 手动部署

### 1. 安装依赖

#### 系统依赖
```bash
# Ubuntu
apt-get update
apt-get install -y python3.10 python3-pip postgresql-15 redis-server ffmpeg

# CentOS
yum install -y python310 python310-pip postgresql15 redis ffmpeg
```

#### Python依赖
```bash
cd src
pip install -r requirements.txt
```

### 2. 配置数据库

```bash
# 创建数据库
sudo -u postgres psql
CREATE DATABASE ai_video_factory;
```

### 3. 初始化数据库

```bash
cd src
python -m db.database init_db
```

### 4. 启动服务

```bash
# 启动API服务
cd src
python -m uvicorn api.main:app --host 0.0.0.0 --port 8080 --reload

# 启动前端（开发模式）
cd frontend
npm install
npm run dev
```

---

## Kubernetes部署

### 1. 创建ConfigMap

```bash
kubectl apply -f k8s/configmap.yaml
```

### 2. 创建Secret

```bash
kubectl apply -f k8s/secret.yaml
```

### 3. 部署应用

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

---

## Docker镜像构建

### 构建API镜像

```bash
docker build -f docker/Dockerfile.api -t ai-video-factory/api:latest .
```

### 构建前端镜像

```bash
docker build -f docker/Dockerfile.frontend -t ai-video-factory/frontend:latest .
```

### 推送到镜像仓库

```bash
docker push ai-video-factory/api:latest
docker push ai-video-factory/frontend:latest
```

---

## 服务配置

### 数据库配置

| 环境变量 | 说明 | 默认值 |
|---------|------|-------|
| DB_HOST | 数据库地址 | localhost |
| DB_PORT | 数据库端口 | 5432 |
| DB_NAME | 数据库名称 | ai_video_factory |
| DB_USER | 数据库用户 | postgres |
| DB_PASSWORD | 数据库密码 | - |

### Redis配置

| 环境变量 | 说明 | 默认值 |
|---------|------|-------|
| REDIS_HOST | Redis地址 | localhost |
| REDIS_PORT | Redis端口 | 6379 |

### 存储配置

| 环境变量 | 说明 | 默认值 |
|---------|------|-------|
| MINIO_ENDPOINT | MinIO地址 | http://localhost:9000 |
| MINIO_ACCESS_KEY | Access Key | minioadmin |
| MINIO_SECRET_KEY | Secret Key | minioadmin |
| MINIO_BUCKET | 存储桶名称 | ai-video-factory |

### OpenClaw配置

| 环境变量 | 说明 | 默认值 |
|---------|------|-------|
| OPENCLAW_ENABLED | 启用OpenClaw | true |
| OPENCLAW_GATEWAY_URL | Gateway地址 | http://localhost:18789 |

---

## 验证部署

### 检查服务状态

```bash
# API服务
curl http://localhost:8080/api/health

# 前端服务
curl http://localhost:3000
```

### 检查日志

```bash
# API日志
docker logs ai-video-factory-api -f

# 查看OpenClaw日志
openclaw logs --follow
```

---

## 常见问题

### 1. 数据库连接失败

检查数据库配置是否正确，确保数据库已启动。

### 2. 素材上传失败

检查MinIO服务是否正常运行，存储空间是否充足。

### 3. 视频生成超时

检查FFmpeg是否正确安装，增加任务超时时间。

### 4. 热点采集失败

检查网络连接，部分平台可能需要代理。

---

## 监控和维护

### 日志管理

```bash
# 查看所有日志
docker logs ai-video-factory-api

# 实时日志
tail -f /var/log/ai-video-factory/app.log
```

### 备份

```bash
# 备份数据库
pg_dump ai_video_factory > backup_$(date +%Y%m%d).sql

# 备份素材
tar -czf materials_$(date +%Y%m%d).tar.gz /data/materials
```

### 更新

```bash
# 拉取最新代码
git pull

# 重新构建镜像
docker-compose build

# 重启服务
docker-compose down && docker-compose up -d
```
