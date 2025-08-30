# 🚀 GitHub插件设置指南

本指南将帮助您快速将Excel to Markdown Converter插件部署到GitHub。

## 📋 快速开始

### 1. 创建GitHub仓库

1. 访问 [GitHub](https://github.com/) 并登录
2. 点击右上角 "+" 按钮，选择 "New repository"
3. 填写仓库信息：
   - **Repository name**: `excel-to-markdown-converter`
   - **Description**: `Excel to Markdown converter plugin for Dify`
   - **Visibility**: 选择 Public 或 Private
   - 勾选 "Add a README file"
4. 点击 "Create repository"

### 2. 上传插件代码

```bash
# 克隆仓库到本地
git clone https://github.com/yourusername/excel-to-markdown-converter.git
cd excel-to-markdown-converter

# 删除默认的README.md（我们将使用我们自己的）
rm README.md

# 复制插件文件到仓库目录
# 将 excel-to-markdown-plugin 文件夹中的所有文件复制到这里

# 添加文件到Git
git add .

# 提交更改
git commit -m "Initial commit: Excel to Markdown converter plugin"

# 推送到GitHub
git push origin main
```

### 3. 配置GitHub Pages (可选)

1. 在仓库页面，点击 "Settings" 标签
2. 左侧菜单选择 "Pages"
3. Source 选择 "Deploy from a branch"
4. Branch 选择 "main"，文件夹选择 "/ (root)"
5. 点击 "Save"

## 🔧 文件结构说明

```
excel-to-markdown-converter/
├── app.py                 # Flask Web应用
├── plugin.json            # 插件配置
├── requirements.txt       # Python依赖
├── Dockerfile            # Docker配置
├── vercel.json           # Vercel部署配置
├── README.md             # 项目说明
├── LICENSE               # MIT许可证
├── GITHUB_SETUP.md       # 本指南
├── DEPLOYMENT.md         # 详细部署指南
├── test_plugin.py        # 测试脚本
└── .github/workflows/    # GitHub Actions自动部署
    └── deploy.yml
```

## 🌐 部署到Vercel

### 自动部署（推荐）

1. 访问 [Vercel](https://vercel.com/) 并登录
2. 点击 "New Project"
3. 选择 "Import Git Repository"
4. 选择您的 `excel-to-markdown-converter` 仓库
5. 点击 "Import"
6. 配置项目：
   - **Framework Preset**: 选择 "Other"
   - **Build Command**: `pip install -r requirements.txt`
   - **Output Directory**: 留空
   - **Install Command**: 留空
   - **Root Directory**: 留空
7. 点击 "Deploy"

### 手动部署

如果您想手动部署，可以使用以下命令：

```bash
# 安装Vercel CLI
npm i -g vercel

# 登录Vercel
vercel login

# 在项目目录中部署
vercel

# 生产环境部署
vercel --prod
```

## 🔌 Dify集成

部署完成后，在Dify中配置：

1. **添加自定义函数**:
   ```json
   {
     "name": "excel_to_markdown_plugin",
     "description": "调用Excel转Markdown插件进行数据转换"
   }
   ```

2. **配置HTTP请求**:
   - **URL**: `https://your-vercel-url.vercel.app/convert`
   - **Method**: POST
   - **Headers**: `Content-Type: application/json`
   - **Body**: 
     ```json
     {
       "excel_data": "{{excel_data}}",
       "file_name": "{{file_name}}"
     }
     ```

## 📊 监控和维护

### 健康检查

```bash
curl https://your-vercel-url.vercel.app/health
```

### 查看部署状态

在Vercel Dashboard中查看：
- 部署状态
- 函数日志
- 性能指标

## 🚨 常见问题

### 1. 部署失败
- 检查Python版本兼容性
- 确认依赖包版本
- 查看Vercel构建日志

### 2. API调用失败
- 验证URL是否正确
- 检查CORS设置
- 确认请求格式

### 3. Excel解析错误
- 检查文件格式
- 确认列名匹配
- 验证文件编码

## 📞 获取帮助

- **GitHub Issues**: 在仓库中提交问题
- **Vercel Support**: 部署相关问题
- **Dify Community**: 集成相关问题

---

🎉 恭喜！您的Excel to Markdown Converter插件已经成功部署到GitHub，现在可以在Dify中使用了！
