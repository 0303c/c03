<template>
  <div class="app">
    <!-- 头部导航 -->
    <header class="header">
      <div class="container header-content">
        <h1>非遗文化传承管理系统</h1>
        <nav class="nav">
          <router-link to="/" class="nav-link">首页</router-link>
          <router-link to="/projects" class="nav-link">非遗项目</router-link>
          <router-link to="/inheritors" class="nav-link">传承人</router-link>
          <router-link to="/resources" class="nav-link">资源库</router-link>
        </nav>
      </div>
    </header>

    <!-- 主要内容区域 -->
    <main class="main">
      <div class="container">
        <router-view />
      </div>
    </main>

    <!-- 页脚 -->
    <footer class="footer">
      <div class="container">
        <p>© 2024 非遗文化传承管理系统 - 保护文化遗产，弘扬民族精神</p>
      </div>
    </footer>
  </div>
</template>

<script>
export default {
  name: 'App'
}
</script>

<style>
@import './style.css';
</style>
