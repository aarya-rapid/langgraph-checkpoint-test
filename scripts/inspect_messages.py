import psycopg
import msgpack
from langchain_core.load import load
from langchain_core.load.serializable import Serializable

POSTGRES_URL = "postgresql://langgraph_user:langgraph_user@localhost:5432/langgraph_test"

def ext_hook(code, data):
    """
    Decode LangChain msgpack extension objects.
    """
    try:
        obj = msgpack.unpackb(data, raw=False)
        if isinstance(obj, dict) and "lc" in obj:
            return load(obj)
        return obj
    except Exception:
        return msgpack.ExtType(code, data)


with psycopg.connect(POSTGRES_URL) as conn:
    with conn.cursor() as cur:
        cur.execute("""
            SELECT blob
            FROM checkpoint_blobs
            WHERE channel = 'messages'
            ORDER BY version DESC
            LIMIT 1
        """)
        (blob,) = cur.fetchone()


messages = msgpack.unpackb(
    blob,
    raw=False,
    ext_hook=ext_hook,
)

print("\nDecoded messages:\n")

for entry in messages:
    if isinstance(entry, list) and len(entry) >= 3:
        data = entry[2]
        role = data.get("type", "unknown").upper()
        content = data.get("content", "")
        print(f"{role}: {content}")


