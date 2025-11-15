import requests

def test_api_path(url, label):
    print(f"\n{label}: 测试 {url}")
    try:
        response = requests.get(url)
        print(f"状态码: {response.status_code}")
        print(f"内容类型: {response.headers.get('Content-Type', '未知')}")
        
        # 只打印前200个字符以避免输出过长
        content_preview = response.text[:200] + ('...' if len(response.text) > 200 else '')
        print(f"响应内容预览: {content_preview}")
        
        # 尝试解析JSON
        if 'application/json' in response.headers.get('Content-Type', ''):
            try:
                data = response.json()
                print("JSON解析成功")
                if isinstance(data, list):
                    print(f"商品数量: {len(data)}")
                elif isinstance(data, dict) and 'results' in data:
                    print(f"商品数量: {len(data['results'])}")
                else:
                    print("未找到商品数据")
            except Exception as json_error:
                print(f"JSON解析失败: {json_error}")
        else:
            print("非JSON响应")
            
    except Exception as e:
        print(f"请求失败: {e}")

# 测试多个可能的API路径
test_api_path("http://localhost:8000/products/", "路径1")
test_api_path("http://localhost:8000/api/products/", "路径2")
test_api_path("http://localhost:8000/public/products/", "路径3")
test_api_path("http://localhost:8000/products/list/", "路径4")