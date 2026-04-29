from src.graph.blueprint import create_graph

def generate_visual():
    """
    Gera a representacao visual do fluxo do LangGraph em formato Mermaid.
    """
    print("Gerando representacao visual do workflow...")
    
    try:
        app = create_graph()
        
        # Obtem o grafo e gera o Mermaid
        # Nota: app.get_graph().draw_mermaid() retorna a string de definicao do diagrama
        mermaid_graph = app.get_graph().draw_mermaid()
        
        print("\n" + "="*50)
        print(" COPIE O CODIGO ABAIXO PARA O SITE MERMAID.LIVE ")
        print("="*50 + "\n")
        print(mermaid_graph)
        print("\n" + "="*50)
        
        # Salva o arquivo localmente
        with open("workflow_diagram.mmd", "w", encoding="utf-8") as f:
            f.write(mermaid_graph)
            
        print(f"\n[SUCESSO] Arquivo 'workflow_diagram.mmd' gerado com sucesso!")
        
    except Exception as e:
        print(f"[ERRO] Falha ao gerar visualizacao: {e}")

if __name__ == "__main__":
    generate_visual()
