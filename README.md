# API 调用练习

智谱 AI（OpenAI 兼容接口）的调用练习代码：异常处理、重试、Token 统计、对话记忆、批量处理与工具封装。

## 配置

1. 安装依赖：`pip install openai pandas python-dotenv`
2. 复制 `.env.example` 为 `.env`，填入你自己的智谱 API Key：

   ```
   ZHIPUAI_API_KEY=你的密钥
   ```

   代码通过 `os.getenv("ZHIPUAI_API_KEY")` 读取密钥，**请勿把真实密钥写进代码或提交 `.env`**。

## 文件

- `API控制练习.py`：输入长度检查、异常捕获与 Token 统计
- `对话问答器的异常处理.py`：超时 / 限流 / 空返回的处理
- `我的第一个对话记忆库.py`：多轮对话记忆
- `批量处理+数据持久化practice.py`：批量提问并保存 CSV
- `my_llm_tool.py` + `调用工具测试1.py`：封装成工具类并调用
- `sdk方式调用.py`：占位文件
- `chatbot.csv`：练习数据
