from langgraph.graph import StateGraph, END
from src.graph.state import GraphState
from src.agents.researcher import researcher_node
from src.agents.writer import writer_node
from src.agents.critic import critic_node
from src.agents.saver import saver_node

from src.agents.human import human_node

def ai_quality_gate(state: GraphState):
    """
    Triagem automatica: decide se a IA deve se corrigir sozinha ou pedir aprovacao.
    """
    score = state.get("critic_score", 0)
    iterations = state.get("iterations", 0)
    
    # Se a nota for baixa, a IA tenta se corrigir sozinha (ate 3 vezes)
    if score < 8 and iterations < 3:
        print(f"\n--- [GATE] Nota {score} insuficiente. IA tentando se corrigir automaticamente... ---")
        return "continue_auto"
    
    # Se atingiu a qualidade ou o limite de tentativas, vai para o Humano
    print(f"\n--- [GATE] Nota {score} atingida ou limite de tentativas exaurido. Chamando Supervisor... ---")
    return "ask_human"

def human_decision_gate(state: GraphState):
    """
    Decisao final do humano: salvar ou mandar revisar mais uma vez.
    """
    score = state.get("critic_score", 0)
    
    if score >= 10: # No nosso human_node, "A" retorna nota 10
        return "save"
    else:
        return "revise"

def create_graph():
    """
    Constroi o StateGraph com Triagem Automatica + Human-in-the-loop.
    """
    workflow = StateGraph(GraphState)

    # Adicionando os Nos
    workflow.add_node("researcher", researcher_node)
    workflow.add_node("writer", writer_node)
    workflow.add_node("critic", critic_node)
    workflow.add_node("human", human_node)
    workflow.add_node("saver", saver_node)

    # Definindo as Arestas
    workflow.set_entry_point("researcher")
    workflow.add_edge("researcher", "writer")
    workflow.add_edge("writer", "critic")

    # 1. Aresta Condicional de Triagem (Saindo do Critic)
    workflow.add_conditional_edges(
        "critic",
        ai_quality_gate,
        {
            "continue_auto": "writer",
            "ask_human": "human"
        }
    )

    # 2. Aresta Condicional de Decisao Humana (Saindo do Humano)
    workflow.add_conditional_edges(
        "human",
        human_decision_gate,
        {
            "save": "saver",
            "revise": "writer"
        }
    )

    workflow.add_edge("saver", END)

    return workflow.compile()
