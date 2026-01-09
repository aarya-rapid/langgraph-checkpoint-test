from langgraph.graph import StateGraph, START, END
from app.state import AgentState
from app.nodes import chatbot_node
from app.trim import trim_state

def build_graph(checkpointer):
    graph = StateGraph(AgentState)

    graph.add_node("chatbot", chatbot_node)
    graph.add_node("trim", trim_state)

    graph.add_edge(START, "chatbot")
    graph.add_edge("chatbot", "trim")
    graph.add_edge("trim", END)

    return graph.compile(checkpointer=checkpointer)
