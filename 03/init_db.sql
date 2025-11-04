-- =========================================
-- 非遗传承保护管理系统 初始化脚本
-- 适用于 MySQL 8.x
-- =========================================

CREATE DATABASE IF NOT EXISTS heritage_db DEFAULT CHARSET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE heritage_db;

DROP TABLE IF EXISTS user;
CREATE TABLE user (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL COMMENT '用户名',
    password VARCHAR(128) NOT NULL COMMENT '密码（哈希）',
    role ENUM('管理员', '传承人', '普通用户', '游客') DEFAULT '普通用户' COMMENT '用户角色',
    email VARCHAR(100),
    real_name VARCHAR(100),
    verified BOOLEAN DEFAULT FALSE COMMENT '是否认证',
    qualification TEXT COMMENT '传承人资质证明',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

DROP TABLE IF EXISTS heritage_category;
CREATE TABLE heritage_category (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL COMMENT '类别名称',
    description TEXT COMMENT '类别描述'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

DROP TABLE IF EXISTS inheritor;
CREATE TABLE inheritor (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL COMMENT '传承人姓名',
    bio TEXT COMMENT '简介',
    skill VARCHAR(100) COMMENT '擅长技艺',
    experience TEXT COMMENT '传承经历',
    representative_work VARCHAR(255) COMMENT '代表作品',
    user_id INT,
    FOREIGN KEY (user_id) REFERENCES user(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

DROP TABLE IF EXISTS heritage_project;
CREATE TABLE heritage_project (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(200) NOT NULL COMMENT '项目名称',
    category_id INT,
    region VARCHAR(100) COMMENT '地区',
    origin TEXT COMMENT '起源',
    history TEXT COMMENT '历史',
    status TEXT COMMENT '现状',
    inheritor_id INT,
    FOREIGN KEY (category_id) REFERENCES heritage_category(id) ON DELETE SET NULL,
    FOREIGN KEY (inheritor_id) REFERENCES inheritor(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

DROP TABLE IF EXISTS resource;
CREATE TABLE resource (
    id INT AUTO_INCREMENT PRIMARY KEY,
    project_id INT,
    name VARCHAR(100),
    type ENUM('图片', '视频', '音频', '文档'),
    file_path VARCHAR(255),
    upload_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES heritage_project(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

DROP TABLE IF EXISTS interaction;
CREATE TABLE interaction (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    project_id INT,
    content TEXT,
    reply TEXT,
    type ENUM('留言', '活动报名', '技艺分享', '反馈') DEFAULT '留言',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES user(id) ON DELETE CASCADE,
    FOREIGN KEY (project_id) REFERENCES heritage_project(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO user (username, password, role, email, real_name, verified)
VALUES ('admin', 'pbkdf2_sha256$260000$example$examplehash', '管理员', 'admin@example.com', '系统管理员', TRUE);

INSERT INTO heritage_category (name, description) VALUES
('传统技艺', '中国传统手工艺制作'),
('民俗', '各地风俗文化'),
('戏曲', '传统戏曲表演艺术');

INSERT INTO inheritor (name, bio, skill, experience, representative_work)
VALUES ('李华', '山西省剪纸艺术传承人', '剪纸', '从事剪纸艺术30年', '百鸟朝凤剪纸系列');

INSERT INTO heritage_project (name, category_id, region, origin, history, status, inheritor_id)
VALUES ('山西剪纸', 1, '山西', '源自民间节庆装饰', '已有千年历史', '传承良好', 1);

INSERT INTO resource (project_id, name, type, file_path)
VALUES (1, '剪纸作品1', '图片', '/media/剪纸1.jpg');

INSERT INTO interaction (user_id, project_id, content, type)
VALUES (1, 1, '很喜欢这个非遗项目！', '留言');
