# db/checkpoint.py
import os
from dotenv import load_dotenv
from langgraph.checkpoint.postgres import PostgresSaver

load_dotenv()

def get_checkpointer_cm():
    postgres_url = os.getenv("POSTGRES_URL")
    if not postgres_url:
        raise RuntimeError("POSTGRES_URL not set")

    return PostgresSaver.from_conn_string(postgres_url)
