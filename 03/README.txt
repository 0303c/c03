非遗传承保护管理系统 - 最终可运行包（示例）

说明：
- 本包后端使用 Django，前端使用 Vue + Vite。
- 数据库：请先在 MySQL 中执行 init_db.sql 或使用 Django 的 migrate 创建表。
- 我配置的 MySQL 连接信息（在 backend/nonheritage/settings.py）为：
    数据库名: heritage_db
    用户名: root
    密码: cjl030316
    主机: localhost
    端口: 3306

快速启动（Windows）步骤：
1. 打开你的 MySQL 管理工具（例如 Navicat），运行项目根目录下的 init_db.sql（可创建数据库和示例数据）。
2. 双击运行 start_backend.bat（第一次会创建虚拟环境并安装依赖，请耐心等待）。脚本会提示创建超级管理员账号，请按提示设置密码（建议使用 admin / admin123）。
3. 打开另一个终端，运行 start_frontend.bat，启动前端开发服务器（需要已安装 Node.js）。
4. 打开浏览器访问前端地址（Vite 默认 http://localhost:5173），或直接访问后端 API（http://localhost:8000/api/projects/）。

注意事项：
- 若在安装 mysqlclient 时遇到困难（Windows 下），建议安装预编译的 wheel 或使用 WSL / Linux 环境。
- 本示例为开发演示用途，生产部署需配置 Nginx、Gunicorn、HTTPS、数据库备份和安全策略。

祝你运行顺利！如遇任何错误，请把完整的错误信息贴给我，我会一步步帮你解决。
