from src.agents.config import llm
from langchain_core.messages import HumanMessage, SystemMessage
from src.graph.state import GraphState

def researcher_node(state: GraphState):
    """
    Pesquisa 3 fatos tecnicos curtos. (Otimizado)
    """
    print("\n--- [AGENT] Researcher (Lite) ---")
    topic = state.get("topic")
    
    # Prompt comprimido
    prompt = f"Tema: {topic}. Liste 3 fatos tecnicos curtos e precisos. Apenas a lista."
    
    response = llm.invoke([
        SystemMessage(content="Voce e um pesquisador tecnico objetivo."), 
        HumanMessage(content=prompt)
    ])
    
    content = response.content
    if isinstance(content, list):
        content = " ".join([part.get("text", "") if isinstance(part, dict) else str(part) for part in content])
    
    facts = [f.strip("- ").strip() for f in content.split("\n") if f.strip()][:3]
    return {"facts": facts}
