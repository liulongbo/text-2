#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Excel to Markdown Converter Plugin 测试脚本
测试插件的各项功能是否正常工作
"""

import base64
import json
import requests
import time
from pathlib import Path

def test_health_check(base_url):
    """测试健康检查接口"""
    print("🔍 测试健康检查接口...")
    try:
        response = requests.get(f"{base_url}/health", timeout=10)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ 健康检查通过: {data}")
            return True
        else:
            print(f"❌ 健康检查失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 健康检查异常: {e}")
        return False

def test_plugin_info(base_url):
    """测试插件信息接口"""
    print("🔍 测试插件信息接口...")
    try:
        response = requests.get(f"{base_url}/", timeout=10)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ 插件信息获取成功: {data['name']} v{data['version']}")
            return True
        else:
            print(f"❌ 插件信息获取失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 插件信息获取异常: {e}")
        return False

def test_excel_conversion(base_url, excel_file_path):
    """测试Excel转换接口"""
    print("🔍 测试Excel转换接口...")
    
    if not Path(excel_file_path).exists():
        print(f"❌ Excel文件不存在: {excel_file_path}")
        return False
    
    try:
        # 读取Excel文件并转换为base64
        with open(excel_file_path, 'rb') as f:
            excel_data = base64.b64encode(f.read()).decode()
        
        # 准备请求数据
        payload = {
            "excel_data": excel_data,
            "file_name": Path(excel_file_path).name
        }
        
        # 发送转换请求
        response = requests.post(
            f"{base_url}/convert",
            json=payload,
            headers={'Content-Type': 'application/json'},
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print(f"✅ Excel转换成功！")
                print(f"   处理商品数: {result.get('total_products', 0)}")
                print(f"   文件名: {result.get('file_name', 'N/A')}")
                print(f"   种草建议数: {len(result.get('种草建议', []))}")
                return True
            else:
                print(f"❌ Excel转换失败: {result.get('error', '未知错误')}")
                return False
        else:
            print(f"❌ 转换请求失败: {response.status_code}")
            print(f"   响应内容: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Excel转换测试异常: {e}")
        return False

def test_error_handling(base_url):
    """测试错误处理"""
    print("🔍 测试错误处理...")
    
    # 测试缺少必要参数
    try:
        response = requests.post(
            f"{base_url}/convert",
            json={},
            headers={'Content-Type': 'application/json'},
            timeout=10
        )
        
        if response.status_code == 400:
            result = response.json()
            if 'excel_data' in result.get('error', ''):
                print("✅ 缺少参数错误处理正确")
            else:
                print("❌ 缺少参数错误处理不正确")
                return False
        else:
            print(f"❌ 缺少参数时应该返回400，实际返回: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ 错误处理测试异常: {e}")
        return False
    
    # 测试无效的base64数据
    try:
        response = requests.post(
            f"{base_url}/convert",
            json={"excel_data": "invalid_base64_data"},
            headers={'Content-Type': 'application/json'},
            timeout=10
        )
        
        if response.status_code == 400:
            result = response.json()
            if '解码失败' in result.get('error', ''):
                print("✅ 无效base64数据错误处理正确")
            else:
                print("❌ 无效base64数据错误处理不正确")
                return False
        else:
            print(f"❌ 无效base64数据时应该返回400，实际返回: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ 错误处理测试异常: {e}")
        return False
    
    return True

def run_performance_test(base_url, excel_file_path, iterations=3):
    """运行性能测试"""
    print(f"🔍 运行性能测试 ({iterations}次迭代)...")
    
    if not Path(excel_file_path).exists():
        print(f"❌ Excel文件不存在，跳过性能测试")
        return False
    
    try:
        with open(excel_file_path, 'rb') as f:
            excel_data = base64.b64encode(f.read()).decode()
        
        payload = {
            "excel_data": excel_data,
            "file_name": Path(excel_file_path).name
        }
        
        times = []
        for i in range(iterations):
            start_time = time.time()
            response = requests.post(
                f"{base_url}/convert",
                json=payload,
                headers={'Content-Type': 'application/json'},
                timeout=30
            )
            end_time = time.time()
            
            if response.status_code == 200:
                times.append(end_time - start_time)
                print(f"   第{i+1}次: {times[-1]:.2f}秒")
            else:
                print(f"   第{i+1}次: 失败 ({response.status_code})")
        
        if times:
            avg_time = sum(times) / len(times)
            print(f"✅ 性能测试完成，平均响应时间: {avg_time:.2f}秒")
            return True
        else:
            print("❌ 性能测试失败，没有成功的请求")
            return False
            
    except Exception as e:
        print(f"❌ 性能测试异常: {e}")
        return False

def main():
    """主测试函数"""
    print("🚀 Excel to Markdown Converter Plugin 测试开始")
    print("=" * 60)
    
    # 配置测试参数
    base_url = "http://localhost:5000"  # 本地测试
    excel_file_path = "test_data.xlsx"  # 测试用的Excel文件
    
    # 检查是否有测试数据
    if not Path(excel_file_path).exists():
        print(f"⚠️  测试文件 {excel_file_path} 不存在，将跳过相关测试")
        print("   请准备一个包含以下列的Excel文件进行测试:")
        print("   - 商品ID")
        print("   - 商品名称")
        print("   - 类目")
        print("   - 店铺名称")
        print("   - 货品卖点")
        excel_file_path = None
    
    # 运行测试
    tests = [
        ("健康检查", lambda: test_health_check(base_url)),
        ("插件信息", lambda: test_plugin_info(base_url)),
    ]
    
    if excel_file_path:
        tests.extend([
            ("Excel转换", lambda: test_excel_conversion(base_url, excel_file_path)),
            ("错误处理", lambda: test_error_handling(base_url)),
            ("性能测试", lambda: run_performance_test(base_url, excel_file_path)),
        ])
    
    # 执行测试
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n📋 {test_name}测试")
        print("-" * 40)
        
        try:
            if test_func():
                passed += 1
                print(f"✅ {test_name}测试通过")
            else:
                print(f"❌ {test_name}测试失败")
        except Exception as e:
            print(f"❌ {test_name}测试异常: {e}")
    
    # 输出测试结果
    print("\n" + "=" * 60)
    print(f"📊 测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("🎉 所有测试通过！插件工作正常")
    else:
        print("⚠️  部分测试失败，请检查插件配置")
    
    print("=" * 60)

if __name__ == "__main__":
    main()
