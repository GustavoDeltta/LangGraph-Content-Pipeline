# 🤖 Sistema Multi-Agente de Conteudo Tecnico com LangGraph

Este projeto demonstra a implementacao de um sistema robusto de geracao de conteudo tecnico utilizando **LangGraph** e a familia de modelos **Google Gemini (v3.1 Flash Lite)**. O sistema utiliza uma arquitetura de grafos ciclicos com **Human-in-the-loop**, permitindo supervisao humana em pontos criticos do pipeline.

## 🏗️ Arquitetura Modular (Enterprise Ready)

O projeto segue padroes de modularidade de software senior para facilitar a escalabilidade e manutencao:

*   **`src/agents/`**: Modulos individuais para cada agente (Researcher, Writer, Critic, Human, Saver).
*   **`src/graph/`**: Orquestracao do estado (`state.py`) e o blueprint do fluxo (`blueprint.py`).
*   **`outputs/`**: Repositorio automatico de artefatos gerados.

### Os Agentes:

1.  **Researcher**: Especialista em extracao de fatos tecnicos precisos.
2.  **Writer (Evolutivo)**: Inicia com um rascunho direto e evolui para um estilo "Senior Assertivo" apos receber feedback (da IA ou do Humano).
3.  **Critic (Guardiao)**: Analisa o texto com rigor, fornecendo notas e feedbacks tecnicos.
4.  **Human Supervisor (HIL)**: Permite a intervencao humana para aprovacao final ou correcoes manuais personalizadas.
5.  **Saver (Persistencia)**: Finaliza o pipeline gerando arquivos Markdown (.md) estruturados.

## 🔄 Fluxo de Decisao e Triagem Hibrida

Diferente de pipelines lineares, este sistema utiliza **Gates Condicionais**:

-   **AI Quality Gate**: Uma triagem automatica. Se a nota do Critic for < 8 e houver tentativas disponiveis, a IA tenta se corrigir sozinha.
-   **Human Gate**: Quando a IA atinge qualidade suficiente ou esgota as tentativas, o sistema solicita aprovacao humana. O humano pode aprovar (Nota 10) ou enviar o texto de volta para o Writer com instrucoes manuais.

## 🔍 Observabilidade com LangSmith

O projeto possui integracao nativa com o **LangSmith** para rastreamento completo:
- Visualize a latencia, o custo de tokens e o "raciocinio" dos agentes em tempo real.
- Analise cada transicao de estado e as revisoes feitas no texto.

## 📊 Visualizacao do Workflow

O projeto inclui um utilitario para gerar a representacao visual do grafo em formato Mermaid:
```bash
python visualize_workflow.py
```
Copie o output e cole em [Mermaid.live](https://mermaid.live) para visualizar o fluxo.

## 🚀 Como Executar

1.  **Instale as dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Configure o arquivo `.env`:**
    ```env
    GOOGLE_API_KEY=sua_chave_aqui
    LANGCHAIN_TRACING_V2=true
    LANGCHAIN_API_KEY=sua_chave_langsmith
    ```

3.  **Inicie o Pipeline:**
    ```bash
    python -u main.py "Arquitetura de Microservicos"
    ```

## 📝 Exemplo de Logs no Terminal

O sistema exibe a transicao entre a correcao automatica e a supervisao humana:

```text
--- [GATE] Nota 7 insuficiente. IA tentando se corrigir automaticamente... ---
--- [GATE] Nota 9 atingida ou limite de tentativas exaurido. Chamando Supervisor... ---

👤 INTERVENCAO HUMANA REQUERIDA
Opcoes: [A] - Aprovar | [R] - Requisitar Revisao
```

---
*Desenvolvido para demonstrar maestria em LangGraph, Orquestracao de LLMs e Engenharia de Prompt.*

