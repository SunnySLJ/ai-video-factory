<template>
  <div class="videos">
    <el-card>
      <el-form inline>
        <el-form-item>
          <el-input placeholder="搜索视频" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary">🎬 生成新视频</el-button>
        </el-form-item>
      </el-form>
    </el-card>
    
    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="6" v-for="i in 8" :key="i">
        <el-card class="video-card">
          <div class="video-thumb">🎬</div>
          <div class="video-info">
            <div class="video-title">AI教程视频{{ i }}</div>
            <div class="video-meta">60秒 · 抖音</div>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<style scoped>
.video-card {
  background: #1a1a2e;
  border: 1px solid #333;
  margin-bottom: 20px;
}

.video-thumb {
  height: 120px;
  background: #252540;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 40px;
}

.video-info {
  padding: 10px;
}

.video-title {
  color: #fff;
  font-size: 14px;
  margin-bottom: 5px;
}

.video-meta {
  color: #666;
  font-size: 12px;
}
</style>
