import os
from datetime import datetime
from src.graph.state import GraphState

def saver_node(state: GraphState):
    """
    No responsavel por persistir o conteudo final em um arquivo Markdown.
    """
    print("\n--- [AGENT] Saver esta preparando o arquivo final... ---")
    
    topic = state.get("topic", "sem_titulo")
    content = state.get("content", "")
    iterations = state.get("iterations", 0)
    score = state.get("critic_score", 0)
    
    # 1. Garantir que a pasta outputs existe
    output_dir = "outputs"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"--- [INFO] Diretorio '{output_dir}' criado com sucesso. ---")
    
    # 2. Gerar nome do arquivo dinamico (post_timestamp.md)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"post_{timestamp}.md"
    file_path = os.path.join(output_dir, filename)
    
    # 3. Formatar o conteudo em Markdown
    markdown_content = f"""# {topic.capitalize()}

> **Metadados de Geracao**
> - **Data:** {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}
> - **Iteracoes de Revisao:** {iterations}
> - **Nota Final do Critic:** {score}/10

---

{content}

---
*Gerado automaticamente pelo Sistema Multi-Agente LangGraph.*
"""
    
    # 4. Escrita segura do arquivo
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(markdown_content)
        
        print(f"--- [SUCESSO] Conteudo salvo em: {os.path.abspath(file_path)} ---")
    except Exception as e:
        print(f"--- [ERRO] Falha ao salvar arquivo: {e} ---")
        
    return state # Retorna o estado inalterado para finalizacao
