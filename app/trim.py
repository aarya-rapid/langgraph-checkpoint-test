from langchain_core.messages.utils import (
    trim_messages,
    count_tokens_approximately,
)
from app.state import AgentState

MAX_TOKENS = 1000

def trim_state(state: AgentState) -> AgentState:
    state["messages"] = trim_messages(
        messages=state["messages"],
        strategy="last",
        max_tokens=MAX_TOKENS,
        token_counter=count_tokens_approximately,
    )
    return state
