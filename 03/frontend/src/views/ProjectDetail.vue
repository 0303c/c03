<template>
  <div>
    <h2>{{ project.name }}</h2>
    <div>类别：{{ project.category ? project.category.name : '' }}　地区：{{ project.region }}</div>
    <p>{{ project.description }}</p>
  </div>
</template>
<script>
import api from '../api'
export default {
  data(){return {project:{}}},
  async created(){
    const id = this.$route.params.id
    try{const r = await api.get(`/projects/${id}/`); this.project = r.data}
    catch(e){console.error(e)}
  }
}
</script>
