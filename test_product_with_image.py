import requests
import json
import os
import sys

print("=== 开始测试带图片的商品创建API ===")
print("脚本正在运行...", flush=True)

# 创建测试SVG图片
image_path = 'test_image.svg'
with open(image_path, 'w', encoding='utf-8') as f:
    f.write('''<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100">
  <rect width="100%" height="100%" fill="#FF5733"/>
  <text x="50%" y="50%" font-family="Arial" font-size="12" fill="white" text-anchor="middle" dominant-baseline="middle">Test Image</text>
</svg>''')
print(f"测试图片已创建: {image_path}")

# 测试数据
product_data = {
    'title': '测试商品带图片',
    'category': '1',
    'price': '25.50',
    'description': '带图片的测试商品',
    'status': 'available',
    'contact_phone': '13800138000',
    'condition': 'good'
}

# API URL
url = 'http://127.0.0.1:8000/api/products/'
print(f"准备发送请求到: {url}")
print(f"请求数据: {product_data}")

# 发送POST请求（使用multipart/form-data格式）
try:
    print("正在发送请求...", flush=True)
    
    # 准备文件数据
    files = [('images', open(image_path, 'rb'))]
    
    # 发送请求
    response = requests.post(url, data=product_data, files=files, timeout=10)
    
    # 打印详细结果
    print("\n=== 请求结果 ===")
    print(f"状态码: {response.status_code}")
    print(f"响应头: {dict(response.headers)}")
    
    try:
        response_json = response.json()
        print(f"响应内容(JSON): {json.dumps(response_json, ensure_ascii=False, indent=2)}")
    except json.JSONDecodeError:
        print(f"响应内容(文本): {response.text}")
        
    # 根据状态码判断成功或失败
    if response.status_code == 201:
        print("\n✅ 测试成功! 带图片的商品创建成功。")
    else:
        print(f"\n❌ 测试失败! 状态码: {response.status_code}")
        
    # 将结果写入文件以便查看
    with open('test_with_image_result.txt', 'w', encoding='utf-8') as f:
        f.write(f"URL: {url}\n")
        f.write(f"状态码: {response.status_code}\n")
        f.write(f"响应内容: {response.text}\n")
    print("\n结果已写入 test_with_image_result.txt 文件")
    
except Exception as e:
    print(f"\n❌ 请求出错: {str(e)}")
    # 将错误信息写入文件
    with open('test_with_image_error.txt', 'w', encoding='utf-8') as f:
        f.write(f"错误类型: {type(e).__name__}\n")
        f.write(f"错误信息: {str(e)}\n")
    print("错误信息已写入 test_with_image_error.txt 文件")
    sys.exit(1)
finally:
    # 清理测试文件
    if os.path.exists(image_path):
        os.remove(image_path)
        print(f"\n测试图片已删除: {image_path}")

print("=== 测试结束 ===")