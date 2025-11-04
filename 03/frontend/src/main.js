import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import App from './App.vue'
import './style.css'

// 直接在main.js中定义路由
const routes = [
  {
    path: '/',
    name: 'Home',
    component: () => import('./views/Home.vue')
  },
  {
    path: '/projects',
    name: 'Projects',
    component: () => import('./views/Projects.vue')
  },
  {
    path: '/inheritors', 
    name: 'Inheritors',
    component: () => import('./views/Inheritors.vue')
  },
  {
    path: '/resources',
    name: 'Resources',
    component: () => import('./views/Resources.vue')
  },
  {
    path: '/:pathMatch(.*)*',
    redirect: '/'
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

createApp(App).use(router).mount('#app')
