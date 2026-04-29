import os
import sys
from dotenv import load_dotenv
from src.graph.blueprint import create_graph

def main():
    # Carregar variaveis de ambiente
    load_dotenv()
    
    if not os.getenv("GOOGLE_API_KEY"):
        print("ERRO: GOOGLE_API_KEY nao configurada no arquivo .env", flush=True)
        return

    # Instanciar o Grafo
    app = create_graph()

    # Input (Argumento ou interativo)
    if len(sys.argv) > 1:
        topic = " ".join(sys.argv[1:])
    else:
        topic = input("Digite o tema tecnico para geracao de conteudo: ") or "Inteligencia Artificial Generativa"
    
    initial_state = {
        "topic": topic,
        "facts": [],
        "content": "",
        "critic_score": 0,
        "feedback": "",
        "iterations": 0,
        "revision_history": []
    }

    # Executar o Grafo
    print(f"\n[SISTEMA] Iniciando pipeline para: '{topic}'", flush=True)
    
    final_state = app.invoke(initial_state)

    # Resultado Final
    print("\n" + "="*50, flush=True)
    print(" EXECUCAO CONCLUIDA ", flush=True)
    print("="*50, flush=True)
    print(f"Nota Final: {final_state.get('critic_score')}/10", flush=True)
    print(f"Iteracoes: {final_state.get('iterations')}", flush=True)
    print(f"Verifique a pasta 'outputs/' para o resultado final.", flush=True)

if __name__ == "__main__":
    main()
