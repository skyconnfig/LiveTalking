import requests
import json
from openai import OpenAI

# 测试1: 直接HTTP请求
print("=== 测试1: 直接HTTP API ===")
try:
    response = requests.get('http://localhost:11434/api/tags')
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.text}")
except Exception as e:
    print(f"HTTP请求失败: {e}")

# 测试2: OpenAI兼容接口
print("\n=== 测试2: OpenAI兼容接口 ===")
try:
    client = OpenAI(
        base_url='http://localhost:11434/v1',
        api_key='ollama'
    )
    
    # 测试模型列表
    models = client.models.list()
    print(f"可用模型: {[model.id for model in models.data]}")
    
    # 测试聊天完成
    completion = client.chat.completions.create(
        model="Qwen2.5-Coder:latest",
        messages=[{"role": "user", "content": "Hello"}],
        stream=False
    )
    print(f"响应: {completion.choices[0].message.content}")
    
except Exception as e:
    print(f"OpenAI API调用失败: {e}")
    print(f"错误类型: {type(e)}")

# 测试3: 流式响应
print("\n=== 测试3: 流式响应 ===")
try:
    client = OpenAI(
        base_url='http://localhost:11434/v1',
        api_key='ollama'
    )
    
    completion = client.chat.completions.create(
        model="Qwen2.5-Coder:latest",
        messages=[{"role": "user", "content": "Hello"}],
        stream=True
    )
    
    for chunk in completion:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end='')
    print("\n流式响应测试完成")
    
except Exception as e:
    print(f"流式API调用失败: {e}")