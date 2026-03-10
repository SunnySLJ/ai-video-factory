<template>
  <div class="tasks">
    <el-card>
      <el-table :data="tasks" style="width: 100%">
        <el-table-column prop="id" label="任务ID" width="180" />
        <el-table-column prop="type" label="类型" width="100" />
        <el-table-column prop="topic" label="主题" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)">
              {{ getStatusText(row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="createdAt" label="创建时间" width="180" />
        <el-table-column label="操作" width="150">
          <template #default="{ row }">
            <el-button size="small" v-if="row.status === 'completed'">查看</el-button>
            <el-button size="small" v-else>详情</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

const tasks = ref([
  { id: 'task_001', type: '视频生成', topic: 'AI人工智能', status: 'completed', createdAt: '2026-03-10 09:30' },
  { id: 'task_002', type: '脚本生成', topic: 'ChatGPT技巧', status: 'completed', createdAt: '2026-03-10 09:25' },
  { id: 'task_003', type: '视频生成', topic: '短视频技巧', status: 'processing', createdAt: '2026-03-10 09:50' }
])

const getStatusType = (status: string) => {
  const types: Record<string, string> = {
    completed: 'success',
    processing: 'warning',
    failed: 'danger',
    pending: 'info'
  }
  return types[status] || 'info'
}

const getStatusText = (status: string) => {
  const texts: Record<string, string> = {
    completed: '已完成',
    processing: '处理中',
    failed: '失败',
    pending: '等待中'
  }
  return texts[status] || status
}
</script>

<style scoped>
.tasks .el-card {
  background: #1a1a2e;
  border: 1px solid #333;
}
</style>
