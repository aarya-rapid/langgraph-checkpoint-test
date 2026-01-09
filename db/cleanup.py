def cleanup_old_checkpoints(conn, thread_id, keep_checkpoint_id):
    """
    Deletes all checkpoints for a thread except the latest one.
    Must be called ONLY after a successful graph invocation.
    """
    with conn.cursor() as cur:
        cur.execute(
            """
            DELETE FROM checkpoints
            WHERE thread_id = %s
              AND checkpoint_id != %s
            """,
            (thread_id, keep_checkpoint_id),
        )

def get_latest_checkpoint_id(conn, thread_id):
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT checkpoint_id
            FROM checkpoints
            WHERE thread_id = %s
            ORDER BY checkpoint_id DESC
            LIMIT 1
            """,
            (thread_id,),
        )
        row = cur.fetchone()
        return row["checkpoint_id"] if row else None
