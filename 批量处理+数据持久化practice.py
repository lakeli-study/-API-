import os
from dotenv import load_dotenv
load_dotenv()

import pandas as pd
from openai import OpenAI,  APIConnectionError, APITimeoutError, APIError
import time
client=OpenAI(
    api_key= = os.getenv("ZHIPUAI_API_KEY"),
    base_url="https://open.bigmodel.cn/api/paas/v4/"
)

question_list=[
"请简单介绍一下你自己"
"你来自哪里?"
"如何计算圆的面积?"
"pandas数据库的主要功能有哪些?"]


result_date=[]
def call_llm_safe(user_input:str) -> str:
    messages=[{"role": "user", "content": user_input}]
    for attempt in range(3):
        try:
            ressponse=client.chat.completions.create(
                model="glm-4-flash",        # 智谱模型名
                messages=messages,
                timeout=30
            )
            if not ressponse.choices or not ressponse.choices[0].message.content:
                raise ValueError("API返回空值")
            return ressponse.choices[0].message.content

        except (APITimeoutError, APIConnectionError) as  e:
            print(f"[超时或网络连接错误]第 {attempt+1} 次重试出错: {e}")
            time.sleep(2)
            
        except APIError as e:
            print(f"[API错误]第 {attempt+1} 次重试出错: {e}")
            return f"[API错误] {e}"

        except Exception as e:
            print(f"[未知错误] {e}")
            return f"[未知错误] {e}"

    return "多次重复失败，请检查网络连接"

for i,question in enumerate(question_list):
    print(f"\n[{i+1}|{len(question_list)}]正在提问：{question}")
    answer=call_llm_safe(question)
    print(f"助手回答：{answer[:50]}...")
    result_date.append({"序号":i+1,
    "问题":question,
    "回答":answer,
    "状态":"成功" if not answer else "失败"
    })

    time.sleep(1)
df=pd.DataFrame(result_date)
file_name="chatbot.csv"
df.to_csv(file_name,index=False,encoding="utf-8-sig")
print("\n"+"="*40)
     
print(f"数据已保存到文件{file_name}")
print("="*40)
    



            
