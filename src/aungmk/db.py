import psycopg 
from .utils import DB_URL

CREATE_SCHEMA_SQL="""
CREATE TABLE IF NOT EXISTS items (
    id SERIAL PRIMARY KEY,
    chat_id BIGINT NOT NULL,
    user_id BIGINT NOT NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
"""

def pg_connect() -> None:
    with psycopg.connect(DB_URL) as conn:
        # Open a cursor to perform database operations
        with conn.cursor() as cur:
            cur.execute(CREATE_SCHEMA_SQL)