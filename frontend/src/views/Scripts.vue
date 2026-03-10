<template>
  <div class="scripts">
    <el-card class="create-card">
      <template #header>
        <span>📝 生成脚本</span>
      </template>
      
      <el-form :model="form" label-width="100px">
        <el-form-item label="主题">
          <el-input v-model="form.topic" placeholder="输入视频主题" />
        </el-form-item>
        <el-form-item label="风格">
          <el-select v-model="form.style" style="width: 100%">
            <el-option label="口播讲解" value="口播" />
            <el-option label="干货教程" value="干货" />
            <el-option label="剧情反转" value="剧情" />
            <el-option label="好物种草" value="种草" />
          </el-select>
        </el-form-item>
        <el-form-item label="时长">
          <el-input-number v-model="form.duration" :min="30" :max="180" />
          <span style="margin-left: 10px; color: #666">秒</span>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="generate">🚀 生成脚本</el-button>
        </el-form-item>
      </el-form>
    </el-card>
    
    <el-card class="result-card" v-if="script">
      <template #header>
        <span>📋 生成的脚本</span>
      </template>
      
      <div class="script-content">
        <h4>开场钩子</h4>
        <p>{{ script.hook }}</p>
        
        <h4>正文内容</h4>
        <p>{{ script.content }}</p>
        
        <h4>结尾引导</h4>
        <p>{{ script.ending }}</p>
        
        <h4>推荐标题</h4>
        <ul>
          <li v-for="title in script.titles" :key="title">{{ title }}</li>
        </ul>
      </div>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()

const form = reactive({
  topic: route.query.topic as string || '',
  style: '口播',
  duration: 60
})

const script = ref<any>(null)

const generate = () => {
  script.value = {
    hook: `你知道${form.topic}吗？`,
    content: `今天来聊聊${form.topic}，首先${form.topic}的第一点，其次${form.topic}的核心技巧，最后${form.topic}的注意事项。`,
    ending: '喜欢的话点个赞再走！',
    titles: [
      `必看！${form.topic}的5个技巧`,
      `关于${form.topic}，你必须知道的事`,
      `${form.topic}全攻略，看完就会`
    ]
  }
}
</script>

<style scoped>
.create-card,
.result-card {
  background: #1a1a2e;
  border: 1px solid #333;
  margin-bottom: 20px;
}

.script-content h4 {
  color: #667eea;
  margin: 20px 0 10px;
}

.script-content p {
  color: #ccc;
  line-height: 1.8;
}

.script-content ul li {
  color: #999;
  margin: 5px 0;
}
</style>
