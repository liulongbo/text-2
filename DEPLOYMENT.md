# 🚀 部署指南

本指南将帮助您将Excel to Markdown Converter插件部署到GitHub和Vercel，以便Dify可以调用。

## 📋 部署前准备

### 1. 必需工具
- [Git](https://git-scm.com/) - 版本控制
- [GitHub账户](https://github.com/) - 代码托管
- [Vercel账户](https://vercel.com/) - 免费部署平台
- [Python 3.8+](https://python.org/) - 本地测试

### 2. 文件结构确认
确保您的项目包含以下文件：
```
excel-to-markdown-converter/
├── app.py                 # 主应用文件
├── plugin.json            # 插件配置
├── requirements.txt       # Python依赖
├── Dockerfile            # Docker配置
├── vercel.json           # Vercel配置
├── README.md             # 项目说明
├── .github/workflows/    # GitHub Actions
└── test_plugin.py        # 测试脚本
```

## 🐙 部署到GitHub

### 步骤1: 创建GitHub仓库

1. 访问 [GitHub](https://github.com/) 并登录
2. 点击右上角 "+" 按钮，选择 "New repository"
3. 填写仓库信息：
   - **Repository name**: `excel-to-markdown-converter`
   - **Description**: `Excel to Markdown converter plugin for Dify`
   - **Visibility**: 选择 Public 或 Private
   - 勾选 "Add a README file"
4. 点击 "Create repository"

### 步骤2: 上传代码

```bash
# 克隆仓库到本地
git clone https://github.com/yourusername/excel-to-markdown-converter.git
cd excel-to-markdown-converter

# 复制项目文件到仓库目录
# (将您创建的所有文件复制到这里)

# 添加文件到Git
git add .

# 提交更改
git commit -m "Initial commit: Excel to Markdown converter plugin"

# 推送到GitHub
git push origin main
```

### 步骤3: 配置GitHub Pages (可选)

1. 在仓库页面，点击 "Settings" 标签
2. 左侧菜单选择 "Pages"
3. Source 选择 "Deploy from a branch"
4. Branch 选择 "main"，文件夹选择 "/ (root)"
5. 点击 "Save"

## ☁️ 部署到Vercel

### 步骤1: 连接GitHub仓库

1. 访问 [Vercel](https://vercel.com/) 并登录
2. 点击 "New Project"
3. 选择 "Import Git Repository"
4. 选择您的 `excel-to-markdown-converter` 仓库
5. 点击 "Import"

### 步骤2: 配置项目

Vercel会自动检测到Python项目，配置如下：

- **Framework Preset**: 选择 "Other"
- **Build Command**: `pip install -r requirements.txt`
- **Output Directory**: 留空
- **Install Command**: 留空
- **Root Directory**: 留空

### 步骤3: 环境变量配置

如果需要，可以添加环境变量：
- `PYTHONPATH`: `.`
- `PORT`: `5000`

### 步骤4: 部署

1. 点击 "Deploy"
2. 等待部署完成
3. 记录生成的URL (如: `https://excel-converter-xxx.vercel.app`)

## 🔧 本地测试

### 步骤1: 安装依赖

```bash
pip install -r requirements.txt
```

### 步骤2: 运行应用

```bash
python app.py
```

应用将在 `http://localhost:5000` 启动

### 步骤3: 运行测试

```bash
python test_plugin.py
```

## 🔌 Dify集成配置

### 步骤1: 在Dify中添加自定义函数

1. 登录Dify平台
2. 进入应用设置
3. 选择 "自定义函数" 标签
4. 点击 "添加函数"

### 步骤2: 配置函数参数

```json
{
  "name": "excel_to_markdown_plugin",
  "description": "调用Excel转Markdown插件进行数据转换",
  "parameters": {
    "type": "object",
    "properties": {
      "excel_data": {
        "type": "string",
        "description": "base64编码的Excel文件数据"
      },
      "file_name": {
        "type": "string",
        "description": "文件名"
      }
    },
    "required": ["excel_data"]
  }
}
```

### 步骤3: 配置HTTP请求

在Dify中设置HTTP请求：

- **URL**: `https://your-vercel-url.vercel.app/convert`
- **Method**: POST
- **Headers**: 
  ```
  Content-Type: application/json
  ```
- **Body**: 
  ```json
  {
    "excel_data": "{{excel_data}}",
    "file_name": "{{file_name}}"
  }
  ```

### 步骤4: 测试集成

1. 在Dify中上传Excel文件
2. 调用自定义函数
3. 检查返回结果

## 🐳 Docker部署 (可选)

### 构建镜像

```bash
docker build -t excel-converter .
```

### 运行容器

```bash
docker run -p 5000:5000 excel-converter
```

### 推送到Docker Hub

```bash
# 登录Docker Hub
docker login

# 标记镜像
docker tag excel-converter yourusername/excel-converter:latest

# 推送镜像
docker push yourusername/excel-converter:latest
```

## 🔄 自动部署配置

### GitHub Actions配置

项目已包含 `.github/workflows/deploy.yml` 文件，但需要配置Secrets：

1. 在GitHub仓库页面，点击 "Settings" → "Secrets and variables" → "Actions"
2. 添加以下Secrets：
   - `VERCEL_TOKEN`: 从Vercel账户设置中获取
   - `ORG_ID`: Vercel组织ID
   - `PROJECT_ID`: Vercel项目ID

### 获取Vercel配置信息

```bash
# 安装Vercel CLI
npm i -g vercel

# 登录Vercel
vercel login

# 链接项目
vercel link

# 查看项目信息
vercel project ls
```

## 📊 监控和维护

### 健康检查

定期检查插件状态：
```bash
curl https://your-vercel-url.vercel.app/health
```

### 日志查看

在Vercel Dashboard中查看函数日志：
1. 进入项目页面
2. 点击 "Functions" 标签
3. 查看调用日志和错误信息

### 性能监控

使用Vercel Analytics监控：
- 响应时间
- 调用次数
- 错误率

## 🚨 故障排除

### 常见问题

1. **部署失败**
   - 检查Python版本兼容性
   - 确认依赖包版本
   - 查看Vercel构建日志

2. **API调用失败**
   - 验证URL是否正确
   - 检查CORS设置
   - 确认请求格式

3. **Excel解析错误**
   - 检查文件格式
   - 确认列名匹配
   - 验证文件编码

### 调试技巧

1. **本地测试**: 先在本地运行确保功能正常
2. **日志输出**: 在代码中添加详细的日志
3. **错误处理**: 完善异常捕获和错误信息

## 📈 扩展功能

### 添加新特性

1. **支持更多文件格式**: CSV、JSON等
2. **增强数据分析**: 更多统计维度
3. **自定义输出格式**: 支持多种输出格式
4. **批量处理**: 支持多个文件同时处理

### 性能优化

1. **异步处理**: 使用asyncio提高并发性能
2. **缓存机制**: 添加Redis缓存
3. **CDN加速**: 使用CDN分发静态资源

## 📞 获取帮助

- **GitHub Issues**: 提交问题和功能请求
- **Vercel Support**: 部署相关问题
- **Dify Community**: 集成相关问题

---

🎉 恭喜！您的Excel to Markdown Converter插件已经成功部署，现在可以在Dify中使用了！
