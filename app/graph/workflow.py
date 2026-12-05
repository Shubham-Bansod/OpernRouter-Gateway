
from langgraph.graph import StateGraph, START, END

from app.graph.state import RouterState

from app.graph.nodes import (
    analyze_query,
    route_model,
    generate_answer
)


def build_graph():

    graph = StateGraph(RouterState)

    # Register nodes
    graph.add_node("analyze", analyze_query)
    graph.add_node("router", route_model)
    graph.add_node("generate", generate_answer)

    # Connect nodes
    graph.add_edge(START, "analyze")
    graph.add_edge("analyze", "router")
    graph.add_edge("router", "generate")
    graph.add_edge("generate", END)

    return graph.compile()


router_graph = build_graph()
