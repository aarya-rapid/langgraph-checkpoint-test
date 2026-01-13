# --------------------------------------------
# Initial implementation using LLM directly
# -------------------------------------------- 

# from langchain_core.messages import AIMessage
# from app.state import AgentState
# from app.llm import get_llm

# def chatbot_node(state: AgentState) -> AgentState:
#     llm = get_llm()
#     response = llm.invoke(state["messages"])
#     state["messages"].append(response)
#     return state

# --------------------------------------------
# Mock implementation for testing without LLM
# -------------------------------------------- 

# from langchain_core.messages import AIMessage
# from app.state import AgentState

# def chatbot_node(state: AgentState) -> AgentState:
#     last_user_msg = state["messages"][-1].content

#     response = AIMessage(
#         content=f"[Mock response] You said: {last_user_msg}"
#     )

#     state["messages"].append(response)
#     return state


# --------------------------------------------
# Final implementation with message conversion
# -------------------------------------------- 

from app.state import AgentState
from app.llm import get_llm

def chatbot_node(state: AgentState) -> AgentState:
    llm = get_llm()

    # Convert minimal messages to LangChain format for the LLM
    messages_for_llm = [
        m["content"] if m["role"] == "user" else m["content"]
        for m in state["messages"]
    ]

    response = llm.invoke(messages_for_llm)

    # Store ONLY minimal data
    state["messages"].append({
        "role": "assistant",
        "content": response.content
    })

    return state

