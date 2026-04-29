from src.agents.config import llm
from langchain_core.messages import HumanMessage, SystemMessage
from src.graph.state import GraphState

def writer_node(state: GraphState):
    """
    Escritor com prompt comprimido.
    """
    print("\n--- [AGENT] Writer (Lite) ---")
    facts_str = "\n".join(state.get("facts", []))
    feedback = state.get("feedback", "")
    iterations = state.get("iterations", 0)
    
    if iterations == 0:
        system = "Escritor direto."
        prompt = f"Fatos:\n{facts_str}\n\nCrie um paragrafo tecnico simples com estes fatos."
    else:
        print("--- [REVISAO] Otimizando com base no feedback... ---")
        prev = state.get("content", "")
        system = "Escritor Senior. Melhore o texto usando o feedback."
        prompt = f"Texto anterior: {prev}\nFatos: {facts_str}\nFeedback: {feedback}\n\nMelhore o texto seguindo o feedback. Seja assertivo."

    response = llm.invoke([SystemMessage(content=system), HumanMessage(content=prompt)])
    
    content = response.content
    if isinstance(content, list):
        content = " ".join([part.get("text", "") if isinstance(part, dict) else str(part) for part in content])
        
    return {
        "content": content, 
        "iterations": iterations + 1,
        "revision_history": [content]
    }
