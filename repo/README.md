# 七彩相册 (Online Photo Album System)

一个基于 Flask + SQLite + Nginx 的现代容器化在线相册系统。具备响应式设计、玻璃拟态 UI、批量图片上传及管理功能。

## 🛠 技术栈
- **Frontend**: HTML5 + Tailwind CSS (Native, Modern Aesthetics)
- **Backend**: Flask + SQLAlchemy (Python 3.11)
- **Database**: SQLite 3 (Auto-generated with seeding)
- **Proxy**: Nginx (Reverse Proxy & Static Serving)
- **Orchestration**: Docker Compose

## 🚀 启动指南 (How to Run)
1. 确保已安装并启动 Docker Desktop。
2. 在项目根目录执行以下命令：
   ```bash
   docker compose up --build
   ```
3. 等待容器启动完成（系统会自动初始化数据库并填充演示数据）。

## 🔗 服务地址 (Services)
- **首页 (Frontend)**: [http://localhost:32895](http://localhost:32895)
- **后端服务**: http://localhost:12895

## ✨ 核心功能
- **相册管理**: 创建、查看描述、查看照片数量、封面展示、删除相册。
- **图片管理**: 批量上传（最多5张，单张≤5MB）、点击预览大图（Lightbox）、单个删除。
- **极致体验**: 
  - 全程无原生 `alert`/`confirm`，采用自定义现代弹窗。
  - 响应式设计，完美适配手机与电脑端。
  - 玻璃拟态 (Glassmorphism) 视觉效果。

## 📝 注意事项
- 存储路径：图片物理存储在 `backend/app/static/uploads`，数据库位于 `backend/instance/photos.db`。
- 端口配置：前端 `32895`，后端 `12895`（根据项目编号适配）。
- 文件验证：系统内置后端与前端双重验证，确保上传安全。
