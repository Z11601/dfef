import requests
import json
import os

# 测试公开商品详情API是否返回图片信息
def test_public_product_api():
    print("=== 开始测试公开商品详情API ===")
    
    # 商品ID (使用之前测试创建的商品ID)
    product_id = 7
    
    # 构建URL
    url = f"http://127.0.0.1:8000/api/public/products/{product_id}/"
    print(f"测试URL: {url}")
    
    try:
        # 发送GET请求
        response = requests.get(url)
        
        # 打印响应状态码
        print(f"状态码: {response.status_code}")
        
        # 检查响应内容
        if response.status_code == 200:
            # 解析JSON响应
            product_data = response.json()
            
            # 保存完整响应到文件
            with open('public_product_response.json', 'w', encoding='utf-8') as f:
                json.dump(product_data, f, ensure_ascii=False, indent=2)
            print("响应数据已保存到 public_product_response.json")
            
            # 检查是否包含图片信息
            has_images = 'images' in product_data
            print(f"响应中是否包含images字段: {has_images}")
            
            if has_images:
                images = product_data['images']
                print(f"图片数量: {len(images)}")
                
                # 打印每个图片的信息
                for i, image in enumerate(images):
                    print(f"图片 {i+1}:")
                    for key, value in image.items():
                        print(f"  {key}: {value}")
            else:
                print("响应中不包含images字段")
                print("\n响应字段列表:")
                for key in product_data.keys():
                    print(f"- {key}")
                
            # 检查是否有first_image字段
            if 'first_image' in product_data:
                print(f"\nfirst_image字段值: {product_data['first_image']}")
        else:
            print(f"请求失败，状态码: {response.status_code}")
            print(f"响应内容: {response.text}")
            
    except Exception as e:
        print(f"请求出错: {str(e)}")
    
    print("\n=== 测试结束 ===")

if __name__ == "__main__":
    test_public_product_api()