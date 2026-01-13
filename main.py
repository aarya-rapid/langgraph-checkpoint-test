# main.py
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage

from app.graph import build_graph
from app.invoke import invoke_graph
from db.cleanup import cleanup_old_checkpoints, get_latest_checkpoint_id
from db.checkpoint import get_checkpointer_cm

load_dotenv()

def main():
    checkpointer_cm = get_checkpointer_cm()

    with checkpointer_cm as checkpointer:
        checkpointer.setup()  # safe, connection is open

        graph = build_graph(checkpointer)

        thread_id = "test-thread-1"
        state = {"messages": []}

        print("LangGraph Chatbot (type 'exit' to quit)\n")

        while True:
            user_input = input("You: ")
            if user_input.lower() in {"exit", "quit"}:
                break

            # state["messages"].append(HumanMessage(content=user_input)) # Unedited LangChain message

            state = {
                "messages": [
                    {"role": "user", "content": user_input}
                ]
            }


            state = invoke_graph(graph, state, thread_id)

            # cleanup logic
            conn = checkpointer.conn  # PostgresSaver internal connection
            latest_id = get_latest_checkpoint_id(conn, thread_id)
            if latest_id:
                cleanup_old_checkpoints(conn, thread_id, latest_id)

            print("Bot:", state["messages"][-1].content)

if __name__ == "__main__":
    main()
