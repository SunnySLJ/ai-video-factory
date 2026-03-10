<template>
  <div class="home">
    <!-- Stats -->
    <el-row :gutter="20" class="stats-row">
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-label">本月热点采集</div>
          <div class="stat-value">156 <span>/ 200次</span></div>
          <el-progress :percentage="78" :show-text="false" />
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-label">脚本生成</div>
          <div class="stat-value">89 <span>/ 300次</span></div>
          <el-progress :percentage="30" :show-text="false" />
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-label">视频生成</div>
          <div class="stat-value">23 <span>/ 50条</span></div>
          <el-progress :percentage="46" :show-text="false" />
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-label">存储空间</div>
          <div class="stat-value">2.5 <span>/ 10GB</span></div>
          <el-progress :percentage="25" :show-text="false" />
        </el-card>
      </el-col>
    </el-row>
    
    <!-- Quick Actions -->
    <el-row :gutter="20" class="actions-row">
      <el-col :span="6">
        <el-card class="action-card" @click="$router.push('/trends')">
          <div class="action-icon">🔥</div>
          <div class="action-title">发现热点</div>
          <div class="action-desc">采集各平台热门内容</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="action-card" @click="$router.push('/scripts')">
          <div class="action-icon">📝</div>
          <div class="action-title">生成脚本</div>
          <div class="action-desc">AI智能生成视频脚本</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="action-card" @click="$router.push('/videos')">
          <div class="action-icon">🎬</div>
          <div class="action-title">一键混剪</div>
          <div class="action-desc">自动配音字幕和混剪</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="action-card" @click="$router.push('/tasks')">
          <div class="action-icon">📦</div>
          <div class="action-title">导出发布</div>
          <div class="action-desc">一键导出多平台素材</div>
        </el-card>
      </el-col>
    </el-row>
    
    <!-- Create Video Form -->
    <el-card class="create-card">
      <template #header>
        <span class="card-title">🚀 一键生成视频</span>
      </template>
      
      <el-form :model="form" label-width="100px">
        <el-form-item label="视频主题">
          <el-input v-model="form.topic" placeholder="例如：AI人工智能、ChatGPT使用技巧" />
        </el-form-item>
        
        <el-row :gutter="20">
          <el-col :span="8">
            <el-form-item label="视频风格">
              <el-select v-model="form.style" style="width: 100%">
                <el-option label="口播讲解" value="口播" />
                <el-option label="干货教程" value="干货" />
                <el-option label="剧情反转" value="剧情" />
                <el-option label="好物种草" value="种草" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="目标平台">
              <el-select v-model="form.platform" style="width: 100%">
                <el-option label="抖音" value="douyin" />
                <el-option label="快手" value="kuaishou" />
                <el-option label="小红书" value="xiaohongshu" />
                <el-option label="B站" value="bilibili" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="视频时长">
              <el-select v-model="form.duration" style="width: 100%">
                <el-option label="30秒" :value="30" />
                <el-option label="60秒" :value="60" />
                <el-option label="90秒" :value="90" />
                <el-option label="2分钟" :value="120" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        
        <el-form-item>
          <el-button type="primary" @click="handleCreate" :loading="loading">
            🚀 开始生成视频
          </el-button>
        </el-form-item>
      </el-form>
    </el-card>
    
    <!-- Recent Tasks -->
    <el-card class="tasks-card">
      <template #header>
        <span class="card-title">📋 最近任务</span>
      </template>
      
      <el-table :data="recentTasks" style="width: 100%">
        <el-table-column prop="title" label="任务" />
        <el-table-column prop="style" label="风格" width="100" />
        <el-table-column prop="platform" label="平台" width="100" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === 'completed' ? 'success' : 'warning'">
              {{ row.status === 'completed' ? '已完成' : '处理中' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="createdAt" label="时间" width="180" />
      </el-table>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { ElMessage } from 'element-plus'

const loading = ref(false)

const form = reactive({
  topic: '',
  style: '口播',
  platform: 'douyin',
  duration: 60
})

const recentTasks = ref([
  { title: 'AI人工智能教程视频', style: '口播', platform: '抖音', status: 'completed', createdAt: '2026-03-10 09:30' },
  { title: 'ChatGPT使用技巧脚本', style: '干货', platform: '小红书', status: 'completed', createdAt: '2026-03-10 08:45' },
  { title: '短视频剪辑技巧', style: '教程', platform: 'B站', status: 'processing', createdAt: '2026-03-10 09:50' }
])

const handleCreate = async () => {
  if (!form.topic) {
    ElMessage.warning('请输入视频主题')
    return
  }
  
  loading.value = true
  
  try {
    // 模拟API调用
    await new Promise(resolve => setTimeout(resolve, 1000))
    ElMessage.success('视频生成任务已创建！')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.stats-row {
  margin-bottom: 20px;
}

.stat-card {
  background: #1a1a2e;
  border: 1px solid #333;
}

.stat-card :deep(.el-card__body) {
  padding: 20px;
}

.stat-label {
  color: #666;
  font-size: 13px;
  margin-bottom: 10px;
}

.stat-value {
  font-size: 28px;
  font-weight: bold;
  color: #fff;
  margin-bottom: 10px;
}

.stat-value span {
  font-size: 14px;
  color: #666;
  font-weight: normal;
}

.actions-row {
  margin-bottom: 20px;
}

.action-card {
  background: #1a1a2e;
  border: 1px solid #333;
  cursor: pointer;
  transition: all 0.3s;
  text-align: center;
}

.action-card:hover {
  border-color: #667eea;
  transform: translateY(-5px);
}

.action-icon {
  font-size: 40px;
  margin-bottom: 10px;
}

.action-title {
  font-size: 16px;
  color: #fff;
  margin-bottom: 5px;
}

.action-desc {
  font-size: 12px;
  color: #666;
}

.create-card,
.tasks-card {
  background: #1a1a2e;
  border: 1px solid #333;
  margin-bottom: 20px;
}

.card-title {
  font-size: 16px;
  color: #fff;
  font-weight: bold;
}

:deep(.el-form-item__label) {
  color: #999;
}

:deep(.el-input__wrapper),
:deep(.el-select__wrapper) {
  background: #0a0a0a;
  box-shadow: none;
  border: 1px solid #333;
}

:deep(.el-input__inner),
:deep(.el-select__placeholder) {
  color: #fff;
}
</style>
