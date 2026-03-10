<template>
  <div class="materials">
    <el-card>
      <el-form inline>
        <el-form-item>
          <el-input placeholder="搜索素材" />
        </el-form-item>
        <el-form-item>
          <el-select placeholder="类型">
            <el-option label="视频" value="video" />
            <el-option label="图片" value="image" />
            <el-option label="音频" value="audio" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary">上传素材</el-button>
        </el-form-item>
      </el-form>
    </el-card>
    
    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="4" v-for="i in 12" :key="i">
        <el-card class="material-card">
          <div class="material-thumb">📹</div>
          <div class="material-name">素材{{ i }}.mp4</div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<style scoped>
.material-card {
  background: #1a1a2e;
  border: 1px solid #333;
  margin-bottom: 20px;
  text-align: center;
}

.material-thumb {
  font-size: 40px;
  margin-bottom: 10px;
}

.material-name {
  color: #999;
  font-size: 12px;
}
</style>
