<template>
  <div class="detail" v-if="project">
    <h1>{{ project.name }}</h1>
    <img :src="project.cover" alt="" />
    <p>{{ project.description }}</p>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import axios from 'axios'

const route = useRoute()
const project = ref(null)

onMounted(async () => {
  const res = await axios.get(`http://127.0.0.1:8000/api/projects/${route.params.id}/`)
  project.value = res.data
})
</script>

<style scoped>
.detail {
  max-width: 800px;
  margin: auto;
  text-align: center;
}
.detail img {
  width: 100%;
  border-radius: 12px;
}
</style>
