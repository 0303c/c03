\
@echo off
REM 启动后端（请先安装依赖）
cd backend
python -m venv .venv
call .venv\Scripts\activate.bat
pip install --upgrade pip
pip install django djangorestframework mysqlclient django-cors-headers django-filter
echo 启动数据库迁移...
python manage.py makemigrations
python manage.py migrate
echo 创建超级管理员（如果提示，请按提示完成）
python manage.py createsuperuser --username admin --email admin@example.com
echo 启动 Django 开发服务器...
python manage.py runserver 0.0.0.0:8000
