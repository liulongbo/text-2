#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Excel to Markdown Converter Plugin 快速启动脚本
快速启动Flask应用进行本地测试
"""

import os
import sys
import subprocess
import webbrowser
import time
from pathlib import Path

def check_dependencies():
    """检查依赖是否安装"""
    try:
        import flask
        import pandas
        import openpyxl
        print("✅ 所有依赖已安装")
        return True
    except ImportError as e:
        print(f"❌ 缺少依赖: {e}")
        print("正在安装依赖...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            print("✅ 依赖安装完成")
            return True
        except subprocess.CalledProcessError:
            print("❌ 依赖安装失败，请手动运行: pip install -r requirements.txt")
            return False

def start_server():
    """启动Flask服务器"""
    print("🚀 启动Excel to Markdown Converter插件...")
    
    # 检查依赖
    if not check_dependencies():
        return False
    
    # 启动服务器
    try:
        print("📡 服务器启动中...")
        print("🌐 访问地址: http://localhost:5000")
        print("🔌 API接口: http://localhost:5000/convert")
        print("💚 健康检查: http://localhost:5000/health")
        print("📖 插件信息: http://localhost:5000/")
        print("\n按 Ctrl+C 停止服务器")
        print("-" * 50)
        
        # 延迟打开浏览器
        def open_browser():
            time.sleep(2)
            webbrowser.open('http://localhost:5000')
        
        import threading
        threading.Thread(target=open_browser, daemon=True).start()
        
        # 启动Flask应用
        from app import app
        app.run(host='0.0.0.0', port=5000, debug=True)
        
    except KeyboardInterrupt:
        print("\n\n🛑 服务器已停止")
        return True
    except Exception as e:
        print(f"❌ 启动失败: {e}")
        return False

def run_tests():
    """运行测试"""
    print("🧪 运行插件测试...")
    try:
        subprocess.check_call([sys.executable, "test_plugin.py"])
        return True
    except subprocess.CalledProcessError:
        print("❌ 测试运行失败")
        return False

def show_help():
    """显示帮助信息"""
    print("""
🚀 Excel to Markdown Converter Plugin 快速启动工具

使用方法:
  python start.py          # 启动插件服务器
  python start.py test     # 运行测试
  python start.py help     # 显示帮助信息

功能说明:
  - 自动检查并安装依赖
  - 启动Flask Web服务器
  - 自动打开浏览器
  - 运行功能测试

部署说明:
  1. 将整个文件夹上传到GitHub
  2. 在Vercel中导入仓库
  3. 自动部署完成
  4. 在Dify中配置API调用

更多信息请查看:
  - README.md: 项目说明
  - GITHUB_SETUP.md: GitHub设置指南
  - DEPLOYMENT.md: 详细部署指南
""")

def main():
    """主函数"""
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        if command == "test":
            run_tests()
        elif command == "help":
            show_help()
        else:
            print(f"❌ 未知命令: {command}")
            show_help()
    else:
        start_server()

if __name__ == "__main__":
    main()
