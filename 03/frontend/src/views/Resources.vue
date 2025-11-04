<template>
  <div class="resources-page">
    <h2>非遗资源库</h2>
    <p>本页面展示了系统中存储的各类非物质文化遗产相关资源，包括图片、视频、音频、文档等多媒体资料。</p>
    
    <div class="resources-gallery">
      <div v-for="resource in resources" :key="resource.id" class="resource-item">
        <div class="resource-thumbnail">{{ resource.icon }}</div>
        <h4>{{ resource.title }}</h4>
        <p><strong>类型：</strong>{{ resource.type }}</p>
        <p><strong>关联项目：</strong>{{ resource.relatedProject }}</p>
        <button class="view-btn">查看资源</button>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Resources',
  data() {
    return {
      resources: [
        {
          id: 1,
          title: '木雕技艺传承视频',
          type: '视频',
          relatedProject: '传统木雕技艺',
          icon: '🎬'
        },
        {
          id: 2,
          title: '剪纸艺术作品集',
          type: '图片集',
          relatedProject: '剪纸艺术',
          icon: '🖼️'
        },
        {
          id: 3,
          title: '端午节习俗调查报告',
          type: '文档',
          relatedProject: '端午节习俗',
          icon: '📄'
        },
        {
          id: 4,
          title: '京剧经典唱段音频',
          type: '音频',
          relatedProject: '京剧表演艺术',
          icon: '🎵'
        },
        {
          id: 5,
          title: '针灸疗法教学视频',
          type: '视频',
          relatedProject: '中医针灸疗法',
          icon: '🎬'
        },
        {
          id: 6,
          title: '竹编工艺制作图解',
          type: '图片集',
          relatedProject: '传统竹编工艺',
          icon: '🖼️'
        },
        {
          id: 7,
          title: '非遗保护政策文件汇编',
          type: '文档',
          relatedProject: '综合',
          icon: '📄'
        },
        {
          id: 8,
          title: '传承人访谈录音',
          type: '音频',
          relatedProject: '综合',
          icon: '🎵'
        }
      ]
    }
  }
}
</script>