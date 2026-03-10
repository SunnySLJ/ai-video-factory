<template>
  <div id="app">
    <el-container style="min-height: 100vh">
      <el-aside width="200px" class="sidebar">
        <div class="logo">
          <span>🎬 AI混剪工厂</span>
        </div>
        <el-menu
          :default-active="$route.path"
          router
          class="sidebar-menu"
        >
          <el-menu-item index="/">
            <span>🏠 首页</span>
          </el-menu-item>
          <el-menu-item index="/trends">
            <span>🔥 热点中心</span>
          </el-menu-item>
          <el-menu-item index="/scripts">
            <span>📝 脚本库</span>
          </el-menu-item>
          <el-menu-item index="/materials">
            <span>📁 素材库</span>
          </el-menu-item>
          <el-menu-item index="/videos">
            <span>🎬 视频库</span>
          </el-menu-item>
          <el-menu-item index="/tasks">
            <span>📋 任务中心</span>
          </el-menu-item>
          <el-menu-item index="/settings">
            <span>⚙️ 设置</span>
          </el-menu-item>
        </el-menu>
      </el-aside>
      
      <el-container>
        <el-header class="header">
          <div class="header-left">
            <h2>{{ pageTitle }}</h2>
          </div>
          <div class="header-right">
            <el-badge :value="3" class="badge">
              <el-button>🔔</el-button>
            </el-badge>
            <el-dropdown>
              <span class="user-info">
                <span>👤 管理员</span>
              </span>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item>个人中心</el-dropdown-item>
                  <el-dropdown-item>套餐详情</el-dropdown-item>
                  <el-dropdown-item divided>退出登录</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </div>
        </el-header>
        
        <el-main class="main-content">
          <router-view />
        </el-main>
      </el-container>
    </el-container>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()

const pageTitle = computed(() => {
  const titles: Record<string, string> = {
    '/': '首页',
    '/trends': '热点中心',
    '/scripts': '脚本库',
    '/materials': '素材库',
    '/videos': '视频库',
    '/tasks': '任务中心',
    '/settings': '设置'
  }
  return titles[route.path] || 'AI混剪工厂'
})
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  background: #0a0a0a;
}

#app {
  min-height: 100vh;
}

.sidebar {
  background: #1a1a2e;
  border-right: 1px solid #333;
}

.logo {
  padding: 20px;
  font-size: 18px;
  font-weight: bold;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  text-align: center;
}

.sidebar-menu {
  border-right: none;
  background: transparent;
}

.sidebar-menu .el-menu-item {
  color: #999;
}

.sidebar-menu .el-menu-item:hover,
.sidebar-menu .el-menu-item.is-active {
  background: #252540;
  color: #667eea;
}

.header {
  background: #1a1a2e;
  border-bottom: 1px solid #333;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 20px;
}

.header h2 {
  color: #fff;
  font-size: 18px;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 20px;
}

.user-info {
  color: #fff;
  cursor: pointer;
}

.badge {
  margin-right: 10px;
}

.main-content {
  background: #0a0a0a;
  padding: 20px;
}

/* Element Plus 暗色主题覆盖 */
.el-menu {
  background: transparent;
}

.el-dropdown-menu {
  background: #1a1a2e;
  border: 1px solid #333;
}

.el-dropdown-menu__item {
  color: #999;
}

.el-dropdown-menu__item:hover {
  background: #252540;
  color: #667eea;
}
</style>
