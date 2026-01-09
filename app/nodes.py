from langchain_core.messages import AIMessage
from app.state import AgentState
from app.llm import get_llm

def chatbot_node(state: AgentState) -> AgentState:
    llm = get_llm()
    response = llm.invoke(state["messages"])
    state["messages"].append(response)
    return state



# from langchain_core.messages import AIMessage
# from app.state import AgentState

# def chatbot_node(state: AgentState) -> AgentState:
#     last_user_msg = state["messages"][-1].content

#     response = AIMessage(
#         content=f"[Mock response] You said: {last_user_msg}"
#     )

#     state["messages"].append(response)
#     return state
