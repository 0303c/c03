<template>
  <div class="container">
    <h1>非遗传承人</h1>
    <div v-for="i in inheritors" :key="i.id" class="card">
      <h3>{{ i.name }}</h3>
      <p>{{ i.bio }}</p>
    </div>
  </div>
</template>

<script setup>
import axios from 'axios'
import { ref, onMounted } from 'vue'

const inheritors = ref([])

onMounted(async () => {
  const res = await axios.get('http://127.0.0.1:8000/api/inheritors/')
  inheritors.value = res.data
})
</script>

<style scoped>
.container {
  max-width: 800px;
  margin: auto;
}
.card {
  background: #f0f0f0;
  border-radius: 10px;
  padding: 10px;
  margin: 10px 0;
}
</style>
