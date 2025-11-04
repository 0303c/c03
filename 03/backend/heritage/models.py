from django.db import models
from django.contrib.auth.models import User

class HeritageCategory(models.Model):
    name = models.CharField(max_length=100, verbose_name='类别名称')
    description = models.TextField(blank=True, verbose_name='类别描述')
    def __str__(self):
        return self.name

class Inheritor(models.Model):
    name = models.CharField(max_length=100, verbose_name='传承人姓名')
    bio = models.TextField(blank=True, verbose_name='简介')
    skill = models.CharField(max_length=100, blank=True, verbose_name='擅长技艺')
    experience = models.TextField(blank=True, verbose_name='传承经历')
    representative_work = models.CharField(max_length=255, blank=True, verbose_name='代表作品')
    user = models.OneToOneField(User, null=True, blank=True, on_delete=models.SET_NULL, verbose_name='关联用户')
    def __str__(self):
        return self.name

class HeritageProject(models.Model):
    name = models.CharField(max_length=200, verbose_name='项目名称')
    category = models.ForeignKey(HeritageCategory, on_delete=models.SET_NULL, null=True, verbose_name='类别')
    region = models.CharField(max_length=100, blank=True, verbose_name='地区')
    origin = models.TextField(blank=True, verbose_name='起源')
    history = models.TextField(blank=True, verbose_name='历史')
    status = models.TextField(blank=True, verbose_name='现状')
    inheritor = models.ForeignKey(Inheritor, on_delete=models.SET_NULL, null=True, verbose_name='传承人')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.name

class Resource(models.Model):
    project = models.ForeignKey(HeritageProject, on_delete=models.CASCADE, verbose_name='所属项目')
    name = models.CharField(max_length=100, verbose_name='资源名称')
    type = models.CharField(max_length=20, choices=[('图片','图片'),('视频','视频'),('音频','音频'),('文档','文档')], verbose_name='资源类型')
    file_path = models.CharField(max_length=255, verbose_name='文件路径')
    upload_time = models.DateTimeField(auto_now_add=True, verbose_name='上传时间')

class Interaction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='用户')
    project = models.ForeignKey(HeritageProject, on_delete=models.CASCADE, verbose_name='项目')
    content = models.TextField(verbose_name='内容')
    reply = models.TextField(blank=True, verbose_name='回复')
    type = models.CharField(max_length=20, choices=[('留言','留言'),('活动报名','活动报名'),('技艺分享','技艺分享'),('反馈','反馈')], default='留言', verbose_name='类型')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
