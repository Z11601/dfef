import os
import json
import requests
from datetime import datetime

# API基础URL
BASE_URL = "http://127.0.0.1:8000"

# 测试账号信息（需要先确保存在该账号）
TEST_USER = {
    "student_id": "2021000001",
    "password": "12345678"
}

# 测试SVG图片内容
SVG_CONTENT = '''<?xml version="1.0" encoding="UTF-8"?>
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
  <rect width="200" height="200" fill="#f0f0f0"/>
  <circle cx="100" cy="100" r="80" fill="#4CAF50"/>
  <text x="100" y="100" font-family="Arial" font-size="20" fill="white" text-anchor="middle" dominant-baseline="middle">测试图片</text>
</svg>'''

# 测试商品数据
PRODUCT_DATA = {
    "title": "测试商品带图片",
    "description": "这是一个测试商品，用于验证图片上传和显示功能",
    "price": 99.99,
    "category": 1,  # 假设1是教材图书分类ID
    "contact_phone": "13800138000",
    "contact_description": "测试联系描述",
    "condition": "good",
    "trade_method": json.dumps(["线上支付", "线下自提"]),
    "trade_location": "学校图书馆"
}

def ensure_media_directory():
    """确保媒体目录存在"""
    print("检查媒体目录...")
    media_dir = os.path.join("d:\Al校园智能休应用创新设计大赛\校园二手交易平台\zcmu_trading", "media")
    if not os.path.exists(media_dir):
        os.makedirs(media_dir)
        print(f"创建媒体目录: {media_dir}")
    else:
        print(f"媒体目录已存在: {media_dir}")

def create_test_svg():
    """创建测试SVG图片"""
    svg_path = "test_product_image.svg"
    with open(svg_path, 'w', encoding='utf-8') as f:
        f.write(SVG_CONTENT)
    print(f"创建测试SVG图片: {svg_path}")
    return svg_path

def login():
    """用户登录获取token"""
    print("\n开始用户登录...")
    url = f"{BASE_URL}/api/login/"
    response = requests.post(url, json=TEST_USER)
    
    if response.status_code == 200:
        token_data = response.json()
        print(f"登录成功，获取token: {token_data['access'][:20]}...")
        return token_data['access']
    else:
        print(f"登录失败，状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        return None

def create_product_with_image(token, svg_path):
    """创建带图片的商品"""
    print("\n开始创建带图片的商品...")
    url = f"{BASE_URL}/api/products/"
    headers = {"Authorization": f"Bearer {token}"}
    
    # 使用multipart/form-data格式上传图片
    form_data = PRODUCT_DATA.copy()
    
    with open(svg_path, 'rb') as image_file:
        files = {'images': ('test_image.svg', image_file, 'image/svg+xml')}
        response = requests.post(url, headers=headers, data=form_data, files=files)
    
    print(f"商品创建响应状态码: {response.status_code}")
    
    try:
        data = response.json()
        print(f"创建成功，商品ID: {data.get('id')}")
        return data
    except json.JSONDecodeError:
        print("响应不是有效的JSON格式")
        print(f"响应内容: {response.text}")
        return None

def get_product_detail(product_id, token=None):
    """获取商品详情，验证图片是否正确返回"""
    print(f"\n获取商品详情，ID: {product_id}...")
    url = f"{BASE_URL}/api/public/products/{product_id}/"
    headers = {}
    
    if token:
        headers["Authorization"] = f"Bearer {token}"
    
    response = requests.get(url, headers=headers)
    print(f"商品详情响应状态码: {response.status_code}")
    
    try:
        data = response.json()
        print(f"商品标题: {data.get('title')}")
        
        # 检查图片信息
        if 'images' in data and data['images']:
            print(f"返回的图片数量: {len(data['images'])}")
            for i, image in enumerate(data['images'], 1):
                print(f"图片{i} URL: {image.get('image')}")
                # 测试图片URL是否可访问
                test_image_url(image.get('image'))
        else:
            print("未返回任何图片信息")
            
        # 保存结果到文件以便分析
        with open('product_detail_result.json', 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print("商品详情已保存到 product_detail_result.json")
        
        return data
    except json.JSONDecodeError:
        print("响应不是有效的JSON格式")
        print(f"响应内容: {response.text}")
        return None

def test_image_url(image_url):
    """测试图片URL是否可访问"""
    if not image_url:
        print("无效的图片URL")
        return False
    
    # 处理相对URL
    if image_url.startswith('/'):
        full_url = f"http://127.0.0.1:8000{image_url}"
    else:
        full_url = image_url
    
    print(f"测试图片URL: {full_url}")
    try:
        response = requests.get(full_url)
        if response.status_code == 200:
            print(f"图片URL访问成功，内容类型: {response.headers.get('Content-Type')}")
            print(f"图片大小: {len(response.content)} 字节")
            return True
        else:
            print(f"图片URL访问失败，状态码: {response.status_code}")
            return False
    except Exception as e:
        print(f"图片URL访问异常: {e}")
        return False

def cleanup(svg_path):
    """清理测试文件"""
    print("\n清理测试文件...")
    if os.path.exists(svg_path):
        try:
            os.remove(svg_path)
            print(f"删除测试图片: {svg_path}")
        except Exception as e:
            print(f"无法删除测试图片: {e}")

def main():
    print("="*60)
    print("商品图片上传和显示测试")
    print(f"开始时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60)
    
    # 确保媒体目录存在
    ensure_media_directory()
    
    # 创建测试SVG图片
    svg_path = create_test_svg()
    
    try:
        # 用户登录
        token = login()
        if not token:
            print("无法继续，登录失败")
            return
        
        # 创建带图片的商品
        product = create_product_with_image(token, svg_path)
        if not product or 'id' not in product:
            print("无法继续，商品创建失败")
            return
        
        product_id = product['id']
        
        # 获取商品详情（使用公开API）
        get_product_detail(product_id)
        
        print("\n" + "="*60)
        print("测试完成！请检查以上输出确认图片是否正确保存和显示")
        print("如果图片URL无法访问，请检查:")
        print("1. Django settings.py中MEDIA_URL和MEDIA_ROOT配置")
        print("2. urls.py中是否正确配置了static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)")
        print("3. 媒体文件目录权限是否正确")
        print("="*60)
        
    finally:
        # 清理测试文件
        cleanup(svg_path)

if __name__ == "__main__":
    main()