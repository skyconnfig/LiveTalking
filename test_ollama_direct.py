import requests
import json

def test_ollama_connection():
    print("=== 测试Ollama连接 ===")
    
    # 测试1: 检查Ollama服务状态
    try:
        response = requests.get('http://localhost:11434/api/tags', timeout=5)
        print(f"✓ Ollama服务状态: {response.status_code}")
        if response.status_code == 200:
            models = response.json().get('models', [])
            print(f"✓ 可用模型数量: {len(models)}")
            for model in models:
                print(f"  - {model.get('name', 'Unknown')}")
    except Exception as e:
        print(f"✗ Ollama服务连接失败: {e}")
        return False
    
    # 测试2: 测试原生API
    try:
        data = {
            "model": "Qwen2.5-Coder:latest",
            "prompt": "你好",
            "stream": False
        }
        response = requests.post('http://localhost:11434/api/generate', 
                               json=data, timeout=30)
        print(f"✓ 原生API测试: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"✓ 响应内容: {result.get('response', '')[:50]}...")
    except Exception as e:
        print(f"✗ 原生API测试失败: {e}")
        return False
    
    # 测试3: 测试OpenAI兼容API
    try:
        from openai import OpenAI
        client = OpenAI(
            base_url='http://localhost:11434/v1',
            api_key='ollama'
        )
        
        # 测试模型列表
        models = client.models.list()
        print(f"✓ OpenAI兼容API - 模型列表: {len(models.data)} 个模型")
        
        # 测试聊天完成
        completion = client.chat.completions.create(
            model="Qwen2.5-Coder:latest",
            messages=[{"role": "user", "content": "你好"}],
            stream=False,
            timeout=30
        )
        print(f"✓ OpenAI兼容API - 聊天测试成功")
        print(f"✓ 响应: {completion.choices[0].message.content[:50]}...")
        
    except Exception as e:
        print(f"✗ OpenAI兼容API测试失败: {e}")
        return False
    
    print("\n=== 所有测试通过 ===")
    return True

if __name__ == "__main__":
    test_ollama_connection()