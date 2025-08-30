#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Excel to Markdown Converter Plugin for Dify
将Excel商品数据转换为Markdown格式的Dify插件
"""

import base64
import io
import json
import logging
from typing import Dict, Any, Optional
import pandas as pd
from flask import Flask, request, jsonify
from werkzeug.exceptions import BadRequest

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

class ExcelToMarkdownConverter:
    """Excel转Markdown转换器"""
    
    def __init__(self):
        self.supported_formats = ['.xlsx', '.xls']
    
    def convert_excel_to_markdown(self, excel_data: bytes, file_name: str = "商品数据.xlsx") -> Dict[str, Any]:
        """
        将Excel数据转换为Markdown格式
        
        Args:
            excel_data: Excel文件的二进制数据
            file_name: 文件名
            
        Returns:
            转换结果字典
        """
        try:
            # 读取Excel文件
            df = pd.read_excel(io.BytesIO(excel_data))
            
            # 验证必要的列
            required_columns = ['商品ID', '商品名称', '类目', '店铺名称', '货品卖点']
            missing_columns = [col for col in required_columns if col not in df.columns]
            
            if missing_columns:
                return {
                    "success": False,
                    "error": f"Excel文件缺少必要的列: {', '.join(missing_columns)}",
                    "available_columns": list(df.columns)
                }
            
            # 生成Markdown格式文本
            output_lines = []
            for idx, row in df.iterrows():
                line = (
                    f"商品{idx + 1}: "
                    f"商品id：{row['商品ID']}； "
                    f"商品名称：{row['商品名称']}； "
                    f"类目：{row['类目']}； "
                    f"店铺名称：{row['店铺名称']}； "
                    f"货品卖点：{row['货品卖点']}"
                )
                output_lines.append(line)
            
            # 合并成Markdown文本
            markdown_text = "\n".join(output_lines)
            
            # 生成数据统计
            stats = self._generate_statistics(df)
            
            # 生成种草建议
            suggestions = self._generate_suggestions(df)
            
            return {
                "success": True,
                "file_name": file_name,
                "total_products": len(df),
                "markdown_text": markdown_text,
                "种草建议": suggestions,
                "columns_info": stats,
                "message": "✅ 转换完成！"
            }
            
        except Exception as e:
            logger.error(f"转换失败: {str(e)}")
            return {
                "success": False,
                "error": f"转换失败: {str(e)}",
                "file_name": file_name
            }
    
    def _generate_statistics(self, df: pd.DataFrame) -> Dict[str, Any]:
        """生成数据统计信息"""
        try:
            stats = {
                "总商品数": len(df),
                "类目分布": df['类目'].value_counts().to_dict(),
                "店铺分布": df['店铺名称'].value_counts().head(10).to_dict(),
                "列信息": {
                    "总列数": len(df.columns),
                    "列名": list(df.columns),
                    "数据类型": df.dtypes.to_dict()
                }
            }
            return stats
        except Exception as e:
            logger.warning(f"生成统计信息失败: {str(e)}")
            return {"error": f"统计信息生成失败: {str(e)}"}
    
    def _generate_suggestions(self, df: pd.DataFrame) -> list:
        """生成种草文案建议"""
        try:
            suggestions = []
            
            # 基于类目生成建议
            category_counts = df['类目'].value_counts()
            top_categories = category_counts.head(5)
            
            for category, count in top_categories.items():
                suggestions.append({
                    "类型": "类目建议",
                    "内容": f"重点推广{category}类商品，共{count}件，可制作专题种草内容"
                })
            
            # 基于店铺生成建议
            shop_counts = df['店铺名称'].value_counts()
            top_shops = shop_counts.head(3)
            
            for shop, count in top_shops.items():
                suggestions.append({
                    "类型": "店铺建议", 
                    "内容": f"与{shop}深度合作，该店铺商品数量最多({count}件)，可制作品牌专场"
                })
            
            # 通用建议
            suggestions.extend([
                {
                    "类型": "营销建议",
                    "内容": "建议按季节和类目分组，制作系列种草内容"
                },
                {
                    "类型": "内容建议", 
                    "内容": "可结合商品卖点，制作图文并茂的种草视频和图文"
                }
            ])
            
            return suggestions
            
        except Exception as e:
            logger.warning(f"生成建议失败: {str(e)}")
            return [{"类型": "错误", "内容": f"建议生成失败: {str(e)}"}]

# 创建转换器实例
converter = ExcelToMarkdownConverter()

@app.route('/health', methods=['GET'])
def health_check():
    """健康检查接口"""
    return jsonify({
        "status": "healthy",
        "service": "Excel to Markdown Converter",
        "version": "1.0.0"
    })

@app.route('/convert', methods=['POST'])
def convert_excel():
    """Excel转换接口 - 供Dify调用"""
    try:
        # 获取请求数据
        data = request.get_json()
        
        if not data:
            raise BadRequest("请求数据不能为空")
        
        # 验证必要参数
        excel_data_b64 = data.get('excel_data')
        if not excel_data_b64:
            raise BadRequest("缺少必要参数: excel_data")
        
        file_name = data.get('file_name', '商品数据.xlsx')
        
        # 解码base64数据
        try:
            excel_data = base64.b64decode(excel_data_b64)
        except Exception as e:
            raise BadRequest(f"Excel数据解码失败: {str(e)}")
        
        # 执行转换
        result = converter.convert_excel_to_markdown(excel_data, file_name)
        
        # 返回结果
        return jsonify(result)
        
    except BadRequest as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400
        
    except Exception as e:
        logger.error(f"接口调用失败: {str(e)}")
        return jsonify({
            "success": False,
            "error": f"服务器内部错误: {str(e)}"
        }), 500

@app.route('/', methods=['GET'])
def index():
    """插件信息页面"""
    return jsonify({
        "name": "Excel to Markdown Converter",
        "version": "1.0.0",
        "description": "将Excel商品数据转换为Markdown格式的Dify插件",
        "endpoints": {
            "convert": "/convert (POST) - Excel转换接口",
            "health": "/health (GET) - 健康检查",
            "info": "/ (GET) - 插件信息"
        },
        "usage": "在Dify中调用/convert接口，传入base64编码的Excel数据"
    })

if __name__ == '__main__':
    # 开发环境运行
    app.run(host='0.0.0.0', port=5000, debug=True)
else:
    # 生产环境运行
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
