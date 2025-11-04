<template>
  <div class="container">
    <h1>非遗文化项目展示</h1>
    <div class="grid">
      <div v-for="project in projects" :key="project.id" class="card" @click="goDetail(project.id)">
        <img :src="project.cover" alt="" />
        <h3>{{ project.name }}</h3>
        <p>{{ project.category }}</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import axios from 'axios'
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const projects = ref([])

onMounted(async () => {
  const res = await axios.get('http://127.0.0.1:8000/api/projects/')
  projects.value = res.data
})

function goDetail(id) {
  router.push(`/project/${id}`)
}
</script>

<style scoped>
.container {
  max-width: 900px;
  margin: auto;
  text-align: center;
}
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  gap: 20px;
}
.card {
  background: #f9f9f9;
  border-radius: 12px;
  padding: 10px;
  cursor: pointer;
  transition: 0.3s;
}
.card:hover {
  background: #e6f7ff;
}
.card img {
  width: 100%;
  border-radius: 12px;
  height: 150px;
  object-fit: cover;
}
</style>
