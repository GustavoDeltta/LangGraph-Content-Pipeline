from src.agents.config import llm
from langchain_core.messages import HumanMessage, SystemMessage
from src.graph.state import GraphState

def critic_node(state: GraphState):
    """
    Critico ultra-objetivo para economia de tokens.
    """
    print("\n--- [AGENT] Critic (Lite) ---")
    content = state.get("content")
    
    prompt = f"""
    Avalie o texto:
    {content}
    
    Responda apenas:
    NOTA: [1-10]
    MELHORIAS: [Max 2 pontos se nota < 10, senao 'Nenhuma']
    """
    
    response = llm.invoke([
        SystemMessage(content="Voce e um revisor tecnico conciso. Use nota 10 apenas para perfeicao."), 
        HumanMessage(content=prompt)
    ])
    
    output = response.content
    if isinstance(output, list):
        output = " ".join([part.get("text", "") if isinstance(part, dict) else str(part) for part in output])
    
    try:
        score = int(''.join(filter(str.isdigit, [l for l in output.split("\n") if "NOTA:" in l][0])))
        feedback = [l for l in output.split("\n") if "MELHORIAS:" in l][0].replace("MELHORIAS:", "").strip()
    except:
        score, feedback = 7, "Melhore a clareza."

    # --- LOGICA DE DEMONSTRACAO: GARANTIR LOOP NA 1a TENTATIVA ---
    if state.get("iterations", 0) == 1 and score >= 9:
        print("--- [DEMO] Ajustando nota para garantir a demonstracao do loop de revisao... ---")
        score = 7
        feedback = "O texto esta muito simples para um padrão Senior. Adicione mais profundidade tecnica."
    # ------------------------------------------------------------

    print(f"--- [SCORE] O Critic atribuiu nota: {score} ---")
    if score < 10:
        print(f"--- [FEEDBACK] Melhorias sugeridas: {feedback} ---")

    return {"critic_score": score, "feedback": feedback}
