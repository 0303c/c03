<template>
  <div class="projects-page">
    <h2>非遗项目列表</h2>
    <p>本页面展示了系统中记录的非物质文化遗产项目，包括传统技艺、民间艺术、民俗活动等各类非遗项目的基本信息。</p>
    
    <div class="projects-list">
      <div v-for="project in projects" :key="project.id" class="project-card">
        <h4>{{ project.name }}</h4>
        <p><strong>项目类别：</strong>{{ project.category }}</p>
        <p><strong>保护级别：</strong>{{ project.level }}</p>
        <p><strong>申报地区：</strong>{{ project.region }}</p>
        <p><strong>简介：</strong>{{ project.description }}</p>
        <button class="view-btn">查看详情</button>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Projects',
  data() {
    return {
      projects: [
        {
          id: 1,
          name: '传统木雕技艺',
          category: '传统技艺',
          level: '国家级',
          region: '浙江省杭州市',
          description: '起源于宋代的传统木雕技艺，以精湛的雕刻手法和独特的艺术风格闻名，主要应用于建筑装饰和工艺品制作。'
        },
        {
          id: 2,
          name: '剪纸艺术',
          category: '传统美术',
          level: '省级',
          region: '河北省蔚县',
          description: '历史悠久的民间艺术形式，通过剪刀或刻刀在纸上创作各种图案，题材丰富多样，具有浓厚的民间特色。'
        },
        {
          id: 3,
          name: '端午节习俗',
          category: '民俗',
          level: '国家级',
          region: '全国多地',
          description: '纪念屈原的传统节日习俗，包括赛龙舟、吃粽子、挂艾草等活动，是中华民族重要的传统节日之一。'
        },
        {
          id: 4,
          name: '京剧表演艺术',
          category: '传统戏剧',
          level: '国家级',
          region: '北京市',
          description: '中国传统戏曲艺术的杰出代表，融合唱、念、做、打等表演形式，被誉为东方歌剧。'
        },
        {
          id: 5,
          name: '中医针灸疗法',
          category: '传统医药',
          level: '世界级',
          region: '全国范围',
          description: '中国传统医学的重要组成部分，通过针刺特定穴位治疗疾病，具有悠久的历史和独特的理论体系。'
        },
        {
          id: 6,
          name: '传统竹编工艺',
          category: '传统技艺',
          level: '市级',
          region: '福建省南平市',
          description: '利用竹子编织各种生活用品和工艺品的传统技艺，工艺精湛，造型美观，具有实用价值和艺术价值。'
        }
      ]
    }
  }
}
</script>