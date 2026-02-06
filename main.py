from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

chat_object = ChatOpenAI(model="gpt-4o-mini")

response = chat_object.invoke("Tell me how to cook chicken on the stovetop")
print(response.content)