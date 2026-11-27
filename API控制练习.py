import os
from dotenv import load_dotenv
load_dotenv()

import time 
from openai import OpenAI,APIError,APITimeoutError,APIConnectionError
client=OpenAI(
    api_key= = os.getenv("ZHIPUAI_API_KEY"),
    base_url="https://open.bigmodel.cn/api/paas/v4/"

)
MAX_INPUT_LENGTH=2000
#检查函数，保证程序识别检查最大的字符，不因为放的内容过多而崩盘
def check_iuput_length(text:str)->str:
    if len(text)>MAX_INPUT_LENGTH:
        print(f"警告：输入长度超过最大限制{MAX_INPUT_LENGTH}，已截断为{MAX_INPUT_LENGTH}个字符")
        return text[:MAX_INPUT_LENGTH]+"..."
    return text

def call_llm_safe(user_input:str) -> str:
    safe_input=check_iuput_length(user_input)
    
    
    messages=[{"role": "user", "content": safe_input}]
    for attempt in range(3):
        try:
            print("正在发送请求")
            ressponse=client.chat.completions.create(
                model="glm-4-flash",        # 智谱模型名
                messages=messages,
                timeout=30
            )
            answer=ressponse.choices[0].message.content
        
            usage=ressponse.usage
            prompt_tokens=usage.prompt_tokens
            completion_tokens=usage.completion_tokens
            total_tokens=usage.total_tokens
            print(f"请求耗时：{ressponse.created}秒")
            print(f"请求消耗的token数：{total_tokens}")
            print(f"其中输入token数：{prompt_tokens}")
            print(f"其中输出token数：{completion_tokens}")
            print(f"总计的token数：{total_tokens}")
            print("--------------------------------------------------------"*2)
            return {"status":"success",
            "answer":answer,
            "total_tokens":total_tokens,
            "prompt_tokens":prompt_tokens,
            "completion_tokens":completion_tokens}
        
        except (APIError,APITimeoutError,APIConnectionError) as e:
            print(f"请求失败，第 {attempt+1} 次重试出错: {e}")
            time.sleep(2)
    return {"status":"error",
            "error":"请求失败，3次重试均失败",
            "answer":None,  # pyright: ignore[reportUnreachable]
            "total_tokens":0,
            "prompt_tokens":0,  
            "completion_tokens":0}
if __name__ == "__main__":
    qi="请解释什么是量子纠缠"
    result=call_llm_safe(qi)
    if result["status"]=="success":
        print(f"回答：{result["answer"][:50]}...")
    else:
        print(result["error"])
    
    print("\n"+"--"*20+"\n")
long_text="田修为很骚"*1000
result1=call_llm_safe(long_text)



