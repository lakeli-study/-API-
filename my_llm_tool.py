#我的API工具模块，可以随时调用
from openai import OpenAI, APIConnectionError, APITimeoutError, APIError
import time

class SmartLLMClient:
    def __init__(self, api_key: str, base_url: str, model: str = "glm-4-flash"):
        """初始化客户端"""
        self.client = OpenAI(api_key=api_key, base_url=base_url)
        self.model = model
        self.total_cost_tokens = 0  # 累计消耗的 Token

    def ask(self, user_input: str, max_retries: int = 3, max_length: int = 2000) -> str:
        """
        发送提问（包含重试、限流、统计功能）
        :param user_input: 用户的问题
        :param max_retries: 最大重试次数
        :param max_length: 允许的最大输入字符数
        :return: 模型的回答内容
        """
        # 1. 输入长度检查
        if len(user_input) > max_length:
            print(f"⚠️ 警告：输入内容过长 ({len(user_input)}字)，已自动截断。")
            user_input = user_input[:max_length]

        messages = [{"role": "user", "content": user_input}]

        # 2. 带重试机制的请求循环
        for attempt in range(max_retries):
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    timeout=30
                )

                # 3. Token 统计
                usage = response.usage
                prompt_tokens = usage.prompt_tokens
                completion_tokens = usage.completion_tokens
                
                # 更新累计消耗
                self.total_cost_tokens += (prompt_tokens + completion_tokens)
                
                print(f"📊 [Token统计] 输入:{prompt_tokens} | 输出:{completion_tokens} | 累计消耗:{self.total_cost_tokens}")

                return response.choices[0].message.content

            except APITimeoutError:
                print(f"⏳ 超时，正在重试 ({attempt+1}/{max_retries})...")
                time.sleep(2)
            except APIConnectionError:
                print(f"🔌 网络断开，正在重试 ({attempt+1}/{max_retries})...")
                time.sleep(5)
            except Exception as e:
                print(f"❌ 发生未知错误: {e}")
                return f"出错了：{str(e)}"
        
        return "😭 尝试多次后仍然失败，请检查网络或 API 额度。"