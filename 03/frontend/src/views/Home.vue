<template>
  <div class="home-page">
    <!-- 欢迎部分 -->
    <div class="welcome-section">
      <h2>欢迎使用非遗文化传承管理系统</h2>
      <p>本系统致力于保护、传承和弘扬中华优秀传统文化，为非物质文化遗产的数字化、信息化管理提供全面解决方案。通过现代化技术手段，实现非遗资源的有效记录、保护和传播。</p>
    </div>

    <!-- 系统介绍 -->
    <div class="intro-section">
      <h3>系统简介</h3>
      <p>非遗文化传承管理系统是一个综合性平台，旨在整合各类非物质文化遗产资源，建立系统化的数据库管理机制，为文化遗产保护工作提供数字化支持。系统涵盖非遗项目管理、传承人信息记录、多媒体资源存储等功能模块，支持全面的数据统计和分析。</p>
    </div>

    <!-- 功能特点 -->
    <div class="feature-cards">
      <div class="card">
        <div class="card-icon">📚</div>
        <h4>非遗项目管理</h4>
        <p>提供全面的非遗项目管理功能，包括项目分类、等级评定、申报流程跟踪、项目详情展示等，实现对各类非遗项目的系统化管理。</p>
      </div>
      <div class="card">
        <div class="card-icon">👤</div>
        <h4>传承人信息</h4>
        <p>详细记录非遗传承人的基本信息、传承谱系、代表作品、传承活动等内容，构建完整的传承人档案体系，支持代际传承追踪。</p>
      </div>
      <div class="card">
        <div class="card-icon">🎨</div>
        <h4>资源库</h4>
        <p>集中存储和管理各类非遗相关的图片、视频、音频、文档等多媒体资源，提供便捷的检索和浏览功能，方便资源共享和传播。</p>
      </div>
    </div>

    <!-- 统计数据展示 -->
    <div class="stats-section">
      <div class="stat-card">
        <div class="stat-number">125</div>
        <div class="stat-label">非遗项目</div>
      </div>
      <div class="stat-card">
        <div class="stat-number">89</div>
        <div class="stat-label">传承人</div>
      </div>
      <div class="stat-card">
        <div class="stat-number">563</div>
        <div class="stat-label">媒体资源</div>
      </div>
      <div class="stat-card">
        <div class="stat-number">23</div>
        <div class="stat-label">保护基地</div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Home',
  data() {
    return {
      // 统计数据，实际应用中可从后端API获取
      stats: {
        projects: 125,
        inheritors: 89,
        resources: 563,
        bases: 23
      }
    }
  }
}
</script>
