import requests

def test_local_model_connection(url="http://localhost:11434/v1/chat/completions", timeout=5):
    """
    测试本地大模型的连接。

    Args:
        url (str): 大模型的API地址。请根据你的实际情况修改。
        timeout (int): 连接超时时间（秒）。

    Returns:
        bool: 如果连接成功返回True，否则返回False。
    """
    try:
        # 这是一个示例请求，你需要根据你的大模型API的实际要求修改请求体和方法
        # 例如，如果你的模型是OpenAI兼容的API，请求体可能如下：
        # data = {
        #     "model": "your-local-model-name",
        #     "messages": [{"role": "user", "content": "Hello"}]
        # }
        # headers = {"Content-Type": "application/json"}
        # response = requests.post(url, json=data, headers=headers, timeout=timeout)

        # 简单的GET请求示例，用于测试服务是否可达
        response = requests.get(url, timeout=timeout)

        response.raise_for_status()  # 如果HTTP请求返回了不成功的状态码，则抛出HTTPError
        print(f"成功连接到本地大模型：{url}")
        print(f"HTTP 状态码：{response.status_code}")
        # 如果需要，可以打印响应内容进行进一步检查
        # print(f"响应内容：{response.text[:200]}...") # 打印前200个字符
        return True
    except requests.exceptions.ConnectionError:
        print(f"连接错误：无法连接到 {url}。请确保大模型服务正在运行并且地址正确。")
        return False
    except requests.exceptions.Timeout:
        print(f"连接超时：在 {timeout} 秒内未能连接到 {url}。")
        return False
    except requests.exceptions.RequestException as e:
        print(f"请求发生错误：{e}")
        return False

if __name__ == "__main__":
    # 请将这里的URL替换为你本地大模型的实际API地址
    # 例如：
    # - 如果是Ollama，可能是 "http://localhost:11434/api/generate"
    # - 如果是vLLM，可能是 "http://localhost:8000/v1/chat/completions"
    # - 如果是其他自定义服务，请填写对应的地址
    model_api_url = "http://localhost:11434/"
    print(f"正在尝试连接到：{model_api_url}")
    if test_local_model_connection(model_api_url):
        print("本地大模型连接测试成功！")
    else:
        print("本地大模型连接测试失败。请检查服务状态和URL。")