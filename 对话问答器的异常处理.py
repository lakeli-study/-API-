import os
from dotenv import load_dotenv
load_dotenv()

#处理一些网络超时，API限流，返回空值的情况
import time
from openai import OpenAI, APIError, APITimeoutError, APIConnectionError
client=OpenAI(
    api_key= = os.getenv("ZHIPUAI_API_KEY"),
    base_url="https://open.bigmodel.cn/api/paas/v4/"
)
messages_history=[]
def call_llm_with_memory(user_input:str,max_retries:int=3):
    messages_history.append({"role": "user", "content": user_input})
    for attempt in range(max_retries):
        try:
            ressponse=client.chat.completions.create(
                model="glm-4-flash",        # 智谱模型名
                messages=messages_history,
                timeout=30
            )
            
            if not ressponse.choices or not ressponse.choices[0].message.content:
                raise ValueError("API返回空值")


            ai_answer=ressponse.choices[0].message.content
            
                
            messages_history.append({"role": "assistant", "content": ai_answer})

            return ai_answer
        except APITimeoutError as e:
            print(f"[超时]第 {attempt+1} 次重试出错: {e}")
            time.sleep(2**attempt)

        except APIConnectionError as e:
            print(f"[网络连接错误]第 {attempt+1} 次重试出错: {e}")
            time.sleep(2**attempt)

        except APIError as e:
            if hasattr(e, "status_code") and e.status_code == 429:
                print(f"[API限流]第 {attempt+1} 次重试出错: {e}")
                time.sleep(2**attempt)
            elif hasattr(e, "response") and hasattr(e.response, "status_code") and e.response.status_code == 429:
                print(f"[API限流]第 {attempt+1} 次重试出错: {e}")
                time.sleep(2**attempt)
            elif hasattr(e, "response") and hasattr(e.response, "status_code") and e.response.status_code == 400:
                print(f"[API错误]第 {attempt+1} 次重试出错: {e}")
                time.sleep(2**attempt)
            else:
                print(f"[API错误] {e}")
                break
        except Exception as e:
            print(f"[未知错误] {e}")
            break
    
    return "服务器暂时无法使用"
if __name__=="__main__":
    print("聊天机器人启动（输入“exit”退出）：")
    while True:
        user_input=input("\n用户：")
        if user_input.lower()=="exit":
            break
        ai_answer=call_llm_with_memory(user_input)
        print(f"\n助手：{ai_answer}")




        
                