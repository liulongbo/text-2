# Excel to Markdown Converter - Dify插件

一个将Excel商品数据转换为Markdown格式的Dify插件，支持数据分析和种草建议生成。

## 🚀 功能特性

- **Excel转换**: 将Excel文件转换为结构化的Markdown格式
- **数据分析**: 自动生成商品统计信息和类目分布
- **种草建议**: 基于数据生成营销策略建议
- **Dify集成**: 完美支持Dify平台调用
- **RESTful API**: 标准HTTP接口，易于集成

## 📋 系统要求

- Python 3.8+
- pandas 2.0.0+
- openpyxl 3.1.0+
- Flask 2.3.0+

## 🛠️ 安装部署

### 方法1: 本地部署

```bash
# 克隆仓库
git clone https://github.com/yourusername/excel-to-markdown-converter.git
cd excel-to-markdown-converter

# 安装依赖
pip install -r requirements.txt

# 运行服务
python app.py
```

### 方法2: Docker部署

```bash
# 构建镜像
docker build -t excel-converter .

# 运行容器
docker run -p 5000:5000 excel-converter
```

### 方法3: GitHub Pages + Vercel部署

1. Fork本仓库到您的GitHub账户
2. 在Vercel中导入项目
3. 自动部署完成

## 🔌 Dify集成配置

### 1. 在Dify中添加自定义函数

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

### 2. 配置API调用

在Dify中设置HTTP请求：
- **URL**: `https://your-deployed-url.vercel.app/convert`
- **Method**: POST
- **Headers**: `Content-Type: application/json`
- **Body**: 
```json
{
  "excel_data": "{{excel_data}}",
  "file_name": "{{file_name}}"
}
```

## 📡 API接口说明

### 转换接口

**POST** `/convert`

将Excel数据转换为Markdown格式

**请求参数:**
```json
{
  "excel_data": "base64编码的Excel文件数据",
  "file_name": "文件名（可选）"
}
```

**响应示例:**
```json
{
  "success": true,
  "file_name": "商品数据.xlsx",
  "total_products": 89,
  "markdown_text": "商品1: 商品id：933406675397...",
  "种草建议": [
    {
      "类型": "类目建议",
      "内容": "重点推广T恤类商品，共25件，可制作专题种草内容"
    }
  ],
  "columns_info": {
    "总商品数": 89,
    "类目分布": {"T恤": 25, "连衣裙": 20},
    "店铺分布": {"EIGHTHMONTH 八月": 15}
  }
}
```

### 健康检查

**GET** `/health`

检查服务状态

### 插件信息

**GET** `/`

获取插件基本信息

## 📊 支持的Excel格式

插件支持以下Excel列结构：
- 商品ID
- 商品名称  
- 类目
- 店铺名称
- 货品卖点

## 🔧 自定义配置

### 修改列名映射

在 `app.py` 中修改 `required_columns` 变量：

```python
required_columns = ['商品ID', '商品名称', '类目', '店铺名称', '货品卖点']
```

### 添加新的分析维度

在 `_generate_statistics` 方法中添加新的统计逻辑。

## 🚀 部署到GitHub

### 1. 创建GitHub仓库

```bash
git init
git add .
git commit -m "Initial commit: Excel to Markdown converter plugin"
git branch -M main
git remote add origin https://github.com/yourusername/excel-to-markdown-converter.git
git push -u origin main
```

### 2. 启用GitHub Pages

在仓库设置中启用GitHub Pages，选择main分支。

### 3. 配置Vercel自动部署

1. 在Vercel中导入GitHub仓库
2. 配置构建命令：`pip install -r requirements.txt`
3. 配置启动命令：`python app.py`
4. 设置环境变量（如需要）

## 📝 使用示例

### Python调用示例

```python
import requests
import base64

# 读取Excel文件
with open('商品数据.xlsx', 'rb') as f:
    excel_data = base64.b64encode(f.read()).decode()

# 调用插件API
response = requests.post('https://your-plugin-url.vercel.app/convert', json={
    'excel_data': excel_data,
    'file_name': '商品数据.xlsx'
})

result = response.json()
print(f"转换成功！共处理{result['total_products']}个商品")
```

### cURL调用示例

```bash
# 将Excel文件转换为base64
base64 -i 商品数据.xlsx > excel_base64.txt

# 调用API
curl -X POST https://your-plugin-url.vercel.app/convert \
  -H "Content-Type: application/json" \
  -d '{
    "excel_data": "'$(cat excel_base64.txt)'",
    "file_name": "商品数据.xlsx"
  }'
```

## 🐛 故障排除

### 常见问题

1. **依赖安装失败**: 确保Python版本兼容，使用虚拟环境
2. **Excel读取错误**: 检查文件格式和列名是否正确
3. **API调用失败**: 检查网络连接和URL配置

### 日志查看

```bash
# 查看应用日志
tail -f app.log

# 查看系统日志
journalctl -u excel-converter -f
```

## 🤝 贡献指南

欢迎提交Issue和Pull Request！

1. Fork本仓库
2. 创建特性分支: `git checkout -b feature/AmazingFeature`
3. 提交更改: `git commit -m 'Add some AmazingFeature'`
4. 推送分支: `git push origin feature/AmazingFeature`
5. 提交Pull Request

## 📄 许可证

本项目采用MIT许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 📞 联系方式

- 项目主页: [https://github.com/yourusername/excel-to-markdown-converter](https://github.com/yourusername/excel-to-markdown-converter)
- 问题反馈: [Issues](https://github.com/yourusername/excel-to-markdown-converter/issues)
- 邮箱: your.email@example.com

---

⭐ 如果这个项目对您有帮助，请给它一个星标！


