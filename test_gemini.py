import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
print("Testando Gemini...")
try:
    res = llm.invoke("Diga Ola")
    print(f"Resposta: {res.content}")
except Exception as e:
    print(f"Erro: {e}")
