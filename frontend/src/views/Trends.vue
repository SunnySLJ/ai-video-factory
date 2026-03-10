<template>
  <div class="trends">
    <el-card class="filter-card">
      <el-form inline>
        <el-form-item label="平台">
          <el-checkbox-group v-model="selectedPlatforms">
            <el-checkbox label="douyin">抖音</el-checkbox>
            <el-checkbox label="xhs">小红书</el-checkbox>
            <el-checkbox label="bilibili">B站</el-checkbox>
            <el-checkbox label="weibo">微博</el-checkbox>
          </el-checkbox-group>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="fetchTrends">🔍 发现热点</el-button>
        </el-form-item>
      </el-form>
    </el-card>
    
    <el-card class="trends-card">
      <template #header>
        <span>🔥 热点列表</span>
      </template>
      
      <el-table :data="trends" style="width: 100%">
        <el-table-column type="index" label="排名" width="60" />
        <el-table-column prop="title" label="标题" />
        <el-table-column prop="platform" label="平台" width="80">
          <template #default="{ row }">
            <el-tag>{{ row.platform }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="hotValue" label="热度" width="120">
          <template #default="{ row }">
            {{ (row.hotValue / 10000).toFixed(1) }}万
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150">
          <template #default="{ row }">
            <el-button size="small" @click="analyzeTrend(row)">📊 分析</el-button>
            <el-button size="small" type="primary" @click="generateScript(row)">📝 写脚本</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const selectedPlatforms = ref(['douyin', 'xhs', 'bilibili'])

const trends = ref([
  { id: 1, title: 'ChatGPT使用技巧大合集', platform: '抖音', hotValue: 985000 },
  { id: 2, title: 'AI绘画 Midjourney 教程', platform: '小红书', hotValue: 856000 },
  { id: 3, title: 'B站UP主都在用的AI工具', platform: 'B站', hotValue: 720000 },
  { id: 4, title: '2026年AI发展趋势预测', platform: '微博', hotValue: 650000 },
  { id: 5, title: '短视频脚本写作技巧', platform: '抖音', hotValue: 580000 }
])

const fetchTrends = () => {
  console.log('Fetching trends from:', selectedPlatforms.value)
}

const analyzeTrend = (row: any) => {
  console.log('Analyzing:', row)
}

const generateScript = (row: any) => {
  router.push({ path: '/scripts', query: { topic: row.title } })
}
</script>

<style scoped>
.filter-card,
.trends-card {
  background: #1a1a2e;
  border: 1px solid #333;
  margin-bottom: 20px;
}

:deep(.el-checkbox__label) {
  color: #999;
}

:deep(.el-table) {
  background: transparent;
}

:deep(.el-table__header-wrapper) {
  background: #252540;
}
</style>
