from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv

load_dotenv()

# Mudando para a versao LITE (Economia extrema de tokens em 2026)
llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite-preview", 
    temperature=0,
    max_output_tokens=500 # Limitando o tamanho da resposta para economizar
)
