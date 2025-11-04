<template>
  <div class="inheritors-page">
    <h2>非遗传承人信息</h2>
    <p>本页面展示了系统中记录的非物质文化遗产传承人信息，包括传承人的基本资料、传承项目、代表作品等详细内容。</p>
    
    <div class="inheritors-list">
      <div v-for="inheritor in inheritors" :key="inheritor.id" class="inheritor-card">
        <div class="inheritor-info">
          <h4>{{ inheritor.name }}</h4>
          <p><strong>传承项目：</strong>{{ inheritor.project }}</p>
          <p><strong>传承级别：</strong>{{ inheritor.level }}</p>
          <p><strong>所属地区：</strong>{{ inheritor.region }}</p>
          <p><strong>出生年份：</strong>{{ inheritor.birthYear }}</p>
          <p><strong>简介：</strong>{{ inheritor.description }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Inheritors',
  data() {
    return {
      inheritors: [
        {
          id: 1,
          name: '张明远',
          project: '传统木雕技艺',
          level: '国家级传承人',
          region: '浙江省杭州市',
          birthYear: 1955,
          description: '自幼跟随父亲学习木雕技艺，从事木雕创作五十余年，作品风格独特，曾多次获得国家级工艺美术奖项。'
        },
        {
          id: 2,
          name: '李淑兰',
          project: '剪纸艺术',
          level: '省级传承人',
          region: '河北省蔚县',
          birthYear: 1962,
          description: '出身剪纸世家，擅长传统剪纸和创新剪纸艺术，作品题材广泛，技艺精湛，多次参加国内外文化交流活动。'
        },
        {
          id: 3,
          name: '王建国',
          project: '京剧表演艺术',
          level: '国家级传承人',
          region: '北京市',
          birthYear: 1950,
          description: '著名京剧表演艺术家，工老生行当，嗓音洪亮，表演细腻，代表剧目有《空城计》《红灯记》等。'
        },
        {
          id: 4,
          name: '陈秀莲',
          project: '中医针灸疗法',
          level: '国家级传承人',
          region: '江苏省南京市',
          birthYear: 1948,
          description: '中医针灸专家，从医六十余年，擅长治疗各种疑难杂症，培养了大批针灸人才，为中医针灸的传承发展做出重要贡献。'
        },
        {
          id: 5,
          name: '刘竹青',
          project: '传统竹编工艺',
          level: '市级传承人',
          region: '福建省南平市',
          birthYear: 1970,
          description: '现代竹编工艺的代表性人物，在传统竹编基础上融入现代设计元素，作品既有传统韵味又具时代特色。'
        }
      ]
    }
  }
}
</script>