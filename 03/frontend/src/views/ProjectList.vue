<template>
  <div>
    <h2>非遗项目</h2>
    <div v-if="projects.length===0">暂无项目</div>
    <ul>
      <li v-for="p in projects" :key="p.id"><router-link :to="`/projects/${p.id}`">{{ p.name }} - {{ p.region }}</router-link></li>
    </ul>
  </div>
</template>
<script>
import api from '../api'
export default {
  data(){return {projects:[]}},
  async created(){
    try{const r = await api.get('/projects/'); this.projects = r.data}
    catch(e){console.error(e)}
  }
}
</script>
