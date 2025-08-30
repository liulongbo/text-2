# 📦 插件打包信息

## 🎯 插件概述

**Excel to Markdown Converter Plugin** 是一个专为Dify设计的插件，能够将Excel商品数据转换为Markdown格式，并提供数据分析和种草建议。

## 📁 文件清单

```
excel-to-markdown-plugin/
├── 📄 app.py                 # Flask Web应用主文件
├── 📄 plugin.json            # 插件配置文件
├── 📄 requirements.txt       # Python依赖列表
├── 📄 README.md             # 项目详细说明
├── 📄 GITHUB_SETUP.md       # GitHub快速设置指南
├── 📄 DEPLOYMENT.md         # 完整部署指南
├── 📄 LICENSE               # MIT开源许可证
├── 📄 .gitignore            # Git忽略文件配置
├── 📄 start.py              # 快速启动脚本
├── 📄 test_plugin.py        # 功能测试脚本
├── 📄 Dockerfile            # Docker容器配置
├── 📄 vercel.json           # Vercel部署配置
└── 📁 .github/workflows/    # GitHub Actions自动部署
    └── 📄 deploy.yml        # 部署工作流配置
```

## 🚀 快速开始

### 本地测试
```bash
cd excel-to-markdown-plugin
python start.py
```

### 运行测试
```bash
python start.py test
```

### 查看帮助
```bash
python start.py help
```

## 🌐 部署流程

### 1. 上传到GitHub
- 创建新仓库
- 上传所有文件
- 配置GitHub Pages（可选）

### 2. 部署到Vercel
- 导入GitHub仓库
- 自动部署
- 获得可访问URL

### 3. 集成到Dify
- 添加自定义函数
- 配置HTTP请求
- 测试API调用

## 🔧 技术特性

- **Web框架**: Flask 2.3+
- **数据处理**: Pandas 2.0+
- **Excel支持**: OpenPyXL 3.1+
- **容器化**: Docker支持
- **自动部署**: GitHub Actions + Vercel
- **健康检查**: 内置监控接口
- **错误处理**: 完善的异常捕获
- **测试覆盖**: 完整的测试脚本

## 📊 功能特性

- ✅ Excel文件解析和验证
- ✅ Markdown格式转换
- ✅ 数据统计分析
- ✅ 智能种草建议
- ✅ RESTful API接口
- ✅ 健康状态监控
- ✅ 错误信息反馈
- ✅ 性能测试工具

## 🔌 API接口

### 主要接口
- `POST /convert` - Excel转换接口
- `GET /health` - 健康检查
- `GET /` - 插件信息

### 请求格式
```json
{
  "excel_data": "base64编码的Excel数据",
  "file_name": "文件名"
}
```

### 响应格式
```json
{
  "success": true,
  "total_products": 89,
  "markdown_text": "转换后的文本",
  "种草建议": [...],
  "columns_info": {...}
}
```

## 📋 系统要求

- **Python**: 3.8+
- **内存**: 最小512MB
- **存储**: 最小100MB
- **网络**: 支持HTTP/HTTPS

## 🎨 自定义配置

### 修改列名映射
在 `app.py` 中修改 `required_columns` 变量

### 添加新功能
在 `ExcelToMarkdownConverter` 类中添加新方法

### 修改输出格式
在 `convert_excel_to_markdown` 方法中调整输出结构

## 🚨 注意事项

1. **Excel格式**: 必须包含指定的列名
2. **文件大小**: 建议不超过10MB
3. **编码格式**: 支持UTF-8编码
4. **网络访问**: 需要外网访问权限

## 📞 技术支持

- **文档**: 查看README.md和DEPLOYMENT.md
- **测试**: 使用test_plugin.py进行功能验证
- **部署**: 参考GITHUB_SETUP.md快速部署
- **问题**: 在GitHub Issues中提交问题

## 📈 版本历史

- **v1.0.0**: 初始版本，基础功能实现
- 支持Excel到Markdown转换
- 内置数据分析和建议生成
- 完整的部署和测试工具

---

🎉 **这个插件包已经准备就绪，可以直接上传到GitHub进行部署！**
