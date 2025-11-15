import requests
import os
import json

# 测试完整的商品发布API
def test_publish_product_complete():
    # API端点
    url = 'http://127.0.0.1:8000/api/products/'
    
    # 准备表单数据 - 包含所有必要字段
    data = {
        'title': '测试商品完整版',
        'category': '1',  # 假设分类ID为1
        'price': '10.50',
        'description': '这是一个完整的测试商品，用于API测试',
        'status': 'available',  # 状态为可用
        'contact_phone': '13800138000',  # 必填字段
        'condition': 'good',
        'trade_method': json.dumps(['online']),  # 转换为JSON字符串
        'trade_location': '教学楼'
    }
    
    print('正在测试完整的商品发布API...')
    print(f'API URL: {url}')
    print(f'表单数据: {data}')
    
    try:
            # 使用SVG测试图片
        test_image_path = 'test_image.svg'
        
        # 包含文件
        files = {'images': open(test_image_path, 'rb')}
        
        # 发送POST请求
        response = requests.post(url, data=data, files=files)
        
        print(f'\n响应状态码: {response.status_code}')
        print(f'响应内容: {response.text}')
        
        if response.status_code == 201:
            print('✅ 商品发布成功！')
            # 解析JSON响应
            try:
                response_data = response.json()
                print(f'商品ID: {response_data.get("id")}')
                print(f'商品标题: {response_data.get("title")}')
            except:
                print('无法解析JSON响应')
        else:
            print(f'❌ 商品发布失败，状态码: {response.status_code}')
            
    except Exception as e:
        print(f'❌ 请求异常: {str(e)}')
    finally:
        # 清理
        if 'files' in locals() and 'images' in files:
            files['images'].close()
        print(f'\n测试完成，测试文件保留: {test_image_path}')

if __name__ == '__main__':
    test_publish_product_complete()