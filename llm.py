import time
import os
from basereal import BaseReal
from logger import logger
import requests
import json

def test_ollama_service():
    """测试Ollama服务是否可用"""
    try:
        response = requests.get('http://localhost:11434/api/tags', timeout=5)
        if response.status_code != 200:
            return False, f"服务状态码: {response.status_code}"
        
        models = response.json().get('models', [])
        model_names = [model.get('name', '') for model in models]
        if 'Qwen2.5-Coder:latest' not in model_names:
            return False, f"模型不存在，可用模型: {model_names}"
        
        return True, "服务正常"
    except Exception as e:
        return False, str(e)

def llm_response(message, nerfreal: BaseReal):
    """使用Ollama原生API处理LLM请求"""
    start = time.perf_counter()
    
    # 检查服务状态
    is_available, status_msg = test_ollama_service()
    if not is_available:
        logger.error(f"Ollama服务不可用: {status_msg}")
        nerfreal.put_msg_txt("抱歉，AI服务暂时不可用，请稍后再试。")
        return
    
    logger.info(f"开始LLM请求，消息: {message}")
    logger.info(f"使用模型: Qwen2.5-Coder:latest")
    logger.info(f"API端点: http://localhost:11434/api/generate")
    
    try:
        # 使用原生API
        data = {
            "model": "Qwen2.5-Coder:latest",
            "prompt": f"You are a helpful assistant. User: {message}\nAssistant:",
            "stream": True
        }
        
        response = requests.post('http://localhost:11434/api/generate', 
                               json=data, stream=True, timeout=60)
        
        if response.status_code != 200:
            raise Exception(f"API返回错误状态码: {response.status_code}")
        
        logger.info("模型调用成功，开始处理流式响应")
        result = ""
        first = True
        
        for line in response.iter_lines():
            if line:
                try:
                    chunk_data = json.loads(line.decode('utf-8'))
                    if 'response' in chunk_data:
                        if first:
                            end = time.perf_counter()
                            logger.info(f"llm Time to first chunk: {end-start}s")
                            first = False
                        
                        msg = chunk_data['response']
                        if msg:
                            logger.debug(f"收到LLM响应片段: {msg}")
                            lastpos = 0
                            for i, char in enumerate(msg):
                                if char in ",.!;:，。！？：；":
                                    result = result + msg[lastpos:i+1]
                                    lastpos = i+1
                                    if len(result) > 10:
                                        logger.info(f"发送响应片段: {result}")
                                        nerfreal.put_msg_txt(result)
                                        result = ""
                            
                            # 处理剩余的消息片段
                            if lastpos < len(msg):
                                result = result + msg[lastpos:]
                    
                    # 检查是否完成
                    if chunk_data.get('done', False):
                        break
                        
                except json.JSONDecodeError:
                    continue
        
        end = time.perf_counter()
        logger.info(f"llm Time to last chunk: {end-start}s")
        
        # 发送最终响应
        if result.strip():
            logger.info(f"LLM最终响应: {result}")
            nerfreal.put_msg_txt(result)
        
    except Exception as e:
        logger.error(f"LLM调用失败: {e}")
        logger.error(f"错误类型: {type(e)}")
        logger.error(f"错误详情: {str(e)}")
        
        # 尝试检查服务状态
        try:
            resp = requests.get('http://localhost:11434/api/tags', timeout=5)
            logger.info(f"Ollama服务状态检查: {resp.status_code}")
        except Exception as check_e:
            logger.error(f"无法检查Ollama服务状态: {check_e}")
            
        nerfreal.put_msg_txt("抱歉，处理您的请求时出现了问题，请稍后再试。")
        return