# step_1_1_llm_vs_chat.py
from dotenv import load_dotenv
from langchain_openai import OpenAI, ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

load_dotenv()

# Completion-style LLM (legacy)
# llm = OpenAI(model="gpt-3.5-turbo-instruct")
# print("LLM:", llm.invoke("Capital of France?"))

# Chat Models — multi-provider
openai_chat = ChatOpenAI(model="gpt-4o-mini")
# anthropic_chat = ChatAnthropic(model="claude-3-haiku-20240307")
# google_chat = ChatGoogleGenerativeAI(model="gemini-1.5-flash")

msg = [HumanMessage(content="Capital of France?")]

print("OpenAI:", openai_chat.invoke(msg).content)
# print("Anthropic:", anthropic_chat.invoke(msg).content)
# print("Google:", google_chat.invoke(msg).content)