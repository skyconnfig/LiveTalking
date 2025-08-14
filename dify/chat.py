import re

# 假设你已经正确安装并找到了 Dify SDK
# 注意：官方 Dify SDK 可能不是这样导入的，请确认你的库结构
from dify.dify_sdk import ChatClient, DifyClient  # 类名通常大写开头

api_server = "http://localhost/v1"
api_key = "app-y3r2PF22dAtpTHcRDIoXjCpC"  # 修复：原 key 换行了

# 初始化客户端
dify_client = DifyClient(api_key=api_key, base_url=api_server)


# 对话函数
def chat(query: str, user: str, conversation_id: str = None):
    resp = ChatClient(dify_client).create_chat_message(
        inputs={},
        query=query,
        user=user,
        conversation_id=conversation_id
    )
    resp_json = resp.json()
    print(repr(resp_json))

    return {
        "conversation_id": resp_json["conversation_id"],
        "answer": split_answer(resp_json["answer"]),
        "usage": resp_json.get("usage")  # 修复：补充 usage 字段
    }


# 分割 answer，提取 <think> 内容并移除
def split_answer(answer):
    think_pattern = r'<think>.*?</think>'  # 匹配 <think> 标签及其内容（非贪婪）
    think_content = re.search(r'<think>(.*?)</think>', answer, re.DOTALL)  # 提取内容

    think = think_content.group(1).strip() if think_content else ""

    # 移除所有 <think>...</think> 标签
    answer = re.sub(think_pattern, '', answer, flags=re.DOTALL).strip()

    return {
        "think": think,
        "answer": answer
    }


# 主程序入口
if __name__ == "__main__":
    response = chat(query="你好", user="user123", conversation_id=None)
    print(response(response))
