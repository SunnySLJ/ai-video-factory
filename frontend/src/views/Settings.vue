<template>
  <div class="settings">
    <el-row :gutter="20">
      <el-col :span="12">
        <el-card class="settings-card">
          <template #header>
            <span>👤 账户信息</span>
          </template>
          
          <el-form label-width="100px">
            <el-form-item label="用户名">
              <el-input v-model="user.username" />
            </el-form-item>
            <el-form-item label="邮箱">
              <el-input v-model="user.email" />
            </el-form-item>
            <el-form-item>
              <el-button type="primary">保存</el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
      
      <el-col :span="12">
        <el-card class="settings-card">
          <template #header>
            <span>💳 套餐信息</span>
          </template>
          
          <div class="plan-info">
            <div class="plan-name">专业版</div>
            <div class="plan-price">¥499 / 月</div>
            <div class="plan-features">
              <div>• 热点采集 1000次/月</div>
              <div>• 脚本生成 2000次/月</div>
              <div>• 视频生成 300条/月</div>
            </div>
            <el-button type="primary" plain>升级套餐</el-button>
          </div>
        </el-card>
      </el-col>
    </el-row>
    
    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="12">
        <el-card class="settings-card">
          <template #header>
            <span>🔔 通知设置</span>
          </template>
          
          <el-form>
            <el-form-item label="任务完成通知">
              <el-switch v-model="notifications.taskComplete" />
            </el-form-item>
            <el-form-item label="配额消耗提醒">
              <el-switch v-model="notifications.quotaAlert" />
            </el-form-item>
            <el-form-item label="系统公告">
              <el-switch v-model="notifications.announcements" />
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
      
      <el-col :span="12">
        <el-card class="settings-card">
          <template #header>
            <span>🔗 平台绑定</span>
          </template>
          
          <div class="binding-list">
            <div class="binding-item">
              <span>飞书机器人</span>
              <el-tag type="success">已连接</el-tag>
            </div>
            <div class="binding-item">
              <span>抖音开放平台</span>
              <el-button size="small">绑定</el-button>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { reactive } from 'vue'

const user = reactive({
  username: 'admin',
  email: 'admin@example.com'
})

const notifications = reactive({
  taskComplete: true,
  quotaAlert: true,
  announcements: true
})
</script>

<style scoped>
.settings-card {
  background: #1a1a2e;
  border: 1px solid #333;
}

.plan-info {
  text-align: center;
  padding: 20px;
}

.plan-name {
  font-size: 24px;
  color: #667eea;
  margin-bottom: 10px;
}

.plan-price {
  font-size: 18px;
  color: #fff;
  margin-bottom: 20px;
}

.plan-features {
  color: #999;
  text-align: left;
  margin-bottom: 20px;
}

.plan-features div {
  margin: 10px 0;
}

.binding-list {
  padding: 10px;
}

.binding-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px 0;
  border-bottom: 1px solid #333;
}

.binding-item:last-child {
  border-bottom: none;
}
</style>
