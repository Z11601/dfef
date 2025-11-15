import requests
import os

# 测试发布商品API
def test_publish_product():
    # API端点
    url = 'http://127.0.0.1:8000/api/products/'
    
    # 准备表单数据
    data = {
        'title': '测试商品',
        'category': '学习用品',
        'price': '10.50',
        'description': '这是一个测试商品，用于API测试',
        'status': 'available'
    }
    
    # 尝试找到一个图片文件进行测试（可选）
    files = None
    # 如果有测试图片可以取消注释下面的代码
    # if os.path.exists('test_image.jpg'):
    #     files = {'images': open('test_image.jpg', 'rb')}
    
    print('正在测试商品发布API...')
    print(f'API URL: {url}')
    print(f'表单数据: {data}')
    
    try:
        # 发送POST请求
        response = requests.post(url, data=data, files=files)
        
        print(f'\n响应状态码: {response.status_code}')
        print(f'响应内容: {response.text}')
        
        if response.status_code == 201:
            print('✅ 商品发布成功！')
        else:
            print(f'❌ 商品发布失败，状态码: {response.status_code}')
            
    except Exception as e:
        print(f'❌ 请求异常: {str(e)}')
    finally:
        # 关闭文件（如果有）
        if files and 'images' in files:
            files['images'].close()

if __name__ == '__main__':
    test_publish_product()