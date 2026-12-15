"""LangGraph orchestration; this graph only researches and drafts."""
from typing import TypedDict, Any
try:
    from langgraph.graph import StateGraph, END
except ImportError:
    StateGraph = None
    END = None

class SonuState(TypedDict, total=False):
    task: str
    market: str
    evidence: list[dict[str, Any]]
    draft: dict[str, Any]
    status: str

def research_node(state: SonuState) -> SonuState:
    return {**state, 'evidence': state.get('evidence', []),
            'status': 'research_ready' if state.get('evidence') else 'needs_evidence'}

def draft_node(state: SonuState) -> SonuState:
    return {**state, 'draft': {'task': state.get('task', ''),
            'market': state.get('market', 'GLOBAL'),
            'evidence_count': len(state.get('evidence', [])),
            'external_action_executed': False}, 'status': 'draft_created'}

def build_graph():
    if StateGraph is None:
        return None
    graph = StateGraph(SonuState)
    graph.add_node('research', research_node)
    graph.add_node('draft', draft_node)
    graph.set_entry_point('research')
    graph.add_edge('research', 'draft')
    graph.add_edge('draft', END)
    return graph.compile()
