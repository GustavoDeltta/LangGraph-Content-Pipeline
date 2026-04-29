from typing import TypedDict, List, Annotated
import operator

class GraphState(TypedDict):
    """
    Representa o estado do grafo compartilhado entre os agentes.
    """
    topic: str
    facts: List[str]
    content: str
    critic_score: int
    feedback: str
    iterations: int
    revision_history: Annotated[List[str], operator.add]
