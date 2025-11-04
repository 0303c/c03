import { createRouter, createWebHistory } from 'vue-router'
import Home from '../pages/Home.vue'
import ProjectDetail from '../pages/ProjectDetail.vue'
import Inheritor from '../pages/Inheritor.vue'

const routes = [
  { path: '/', component: Home },
  { path: '/project/:id', component: ProjectDetail },
  { path: '/inheritor', component: Inheritor }
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
