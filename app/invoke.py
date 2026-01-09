def invoke_graph(graph, state, thread_id):
    """
    Single safe entry point for invoking the LangGraph graph.
    Enforces durability='exit' so checkpoint frequency stays controlled.
    """
    return graph.invoke(
        state,
        config={"thread_id": thread_id},
        durability="exit",
    )
