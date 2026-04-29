from src.graph.state import GraphState

def human_node(state: GraphState):
    """
    No que permite a intervencao humana para aprovacao ou revisao manual.
    """
    print("\n" + "="*40)
    print(" 👤 INTERVENCAO HUMANA REQUERIDA ")
    print("="*40)
    
    current_content = state.get("content")
    ai_feedback = state.get("feedback")
    ai_score = state.get("critic_score")
    
    print(f"\n--- CONTEUDO ATUAL ---\n{current_content}")
    print(f"\n--- AVALIACAO DA IA ---\nNota: {ai_score}/10\nFeedback: {ai_feedback}")
    
    print("\nOpcoes:")
    print("[A] - Aprovar Totalmente (Segue para salvamento)")
    print("[R] - Requisitar Revisao (Adicione seu feedback manual)")
    
    choice = input("\nSua escolha (A/R): ").strip().upper()
    
    if choice == "A":
        print("--- [HUMAN] Aprovado pelo usuario. ---")
        return {"critic_score": 10, "feedback": "Aprovado manualmente pelo editor."}
    
    elif choice == "R":
        user_feedback = input("Digite as instrucoes de revisao: ").strip()
        print(f"--- [HUMAN] Revisao solicitada: {user_feedback} ---")
        # Mesclamos o feedback da IA com o do Humano
        combined_feedback = f"Feedback da IA: {ai_feedback} | Instrucao do Humano: {user_feedback}"
        return {"critic_score": 1, "feedback": combined_feedback}
    
    else:
        print("--- [AVISO] Opcao invalida. Seguindo com a decisao da IA. ---")
        return {}
