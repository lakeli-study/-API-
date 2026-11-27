import os
from dotenv import load_dotenv
load_dotenv()

# main.py
# 主程序：演示如何调用刚才封装好的工具

from my_llm_tool import SmartLLMClient

# ================= 配置区 =================
MY_API_KEY =  = os.getenv("ZHIPUAI_API_KEY") 
MY_BASE_URL = "https://open.bigmodel.cn/api/paas/v4/"

# 1. 实例化工具人
bot = SmartLLMClient(api_key=MY_API_KEY, base_url=MY_BASE_URL)

print("--- 开始测试 ---")

# 2. 像使用普通函数一样简单调用
answer = bot.ask("请用一句话介绍 Pandas")
print(f"\n🤖 AI回答: {answer}\n")

# 3. 测试长文本截断功能 (故意发一段很长的话)
long_text = "你好" * 1500 
answer2 = bot.ask(long_text)
print(f"\n🤖 AI回答(长文本测试): {answer2}")