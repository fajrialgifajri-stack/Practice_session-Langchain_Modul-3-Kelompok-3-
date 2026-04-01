from langgraph.graph import StateGraph, START, END
from graph.state import State
from graph.nodes import (
    filter_agent,
    classify_flow,
    product_agent,
    promo_agent,
    basic_agent,
)


def build_graph():
    """
    Merakit semua komponen menjadi satu compiled graph.

    Struktur:
        START → filter_agent → (classify_flow) → product_agent ┐
                                                → promo_agent   ├→ END
                                                → basic_agent  ┘
    """
    # 1. Inisialisasi graph dengan State class
    workflow = StateGraph(State)

    # 2. Daftarkan semua node
    workflow.add_node("filter_agent",  filter_agent)
    workflow.add_node("product_agent", product_agent)
    workflow.add_node("promo_agent",   promo_agent)
    workflow.add_node("basic_agent",   basic_agent)

    # 3. Hubungkan START ke filter_agent (semua input masuk sini dulu)
    workflow.add_edge(START, "filter_agent")

    # 4. Dari filter_agent, routing kondisional via classify_flow
    workflow.add_conditional_edges("filter_agent", classify_flow)

    # 5. Semua specialized agent langsung ke END
    workflow.add_edge("product_agent", END)
    workflow.add_edge("promo_agent",   END)
    workflow.add_edge("basic_agent",   END)

    # 6. Compile dan return
    return workflow.compile()


# Compile sekali saat modul di-import
graph_app = build_graph()
