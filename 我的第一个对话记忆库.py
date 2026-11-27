import os
from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
api_key =  = os.getenv("ZHIPUAI_API_KEY")
base_url = "https://open.bigmodel.cn/api/paas/v4/"
client=OpenAI(
    api_key=api_key,
    base_url=base_url
)

messages_history=[]
#在函数上方定义记忆盒子
def chat():
    print("\n机器人:欢迎来到我的多轮对话模式，输入‘退出’或者‘quit’结束对话")
    print("请输入您的问题：")

    while True:
        user_input=input("\n用户:")
        if user_input.lower() in ["退出","quit"]:
            print("\n机器人:对话结束")
            break
        messages_history.append({"role": "user", "content": user_input})
        print("\n机器人:AI思考中...")
        try:
            ressponse=client.chat.completions.create(
                model="glm-4-flash",        # 智谱模型名
                messages=messages_history
            )
            
            messages_history.append({"role": "assistant", "content": ressponse.choices[0].message.content})
            print("\n机器人:",ressponse.choices[0].message.content)
        
        
        except Exception as e:
            print(f"AI思考过程中出错: {e}")
            break
if __name__ == "__main__":
    chat()
        
        
