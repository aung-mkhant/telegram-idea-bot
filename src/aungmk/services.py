import html
import psycopg
from .utils import DB_URL

def save_item(chat_id: int, user_id: int, content: str) -> int:
    with psycopg.connect(DB_URL) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO items (chat_id, user_id, content)
                VALUES (%s, %s, %s)
                RETURNING id;   
                """,
                (chat_id, user_id, content),
            )
            row = cur.fetchone()
            return row[0]
def get_items(
    chat_id: int,
    user_id: int
) -> list[tuple]:
    with psycopg.connect(DB_URL) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT content
                FROM items
                WHERE chat_id = %s AND user_id = %s
                ORDER BY id DESC
                """,
                (chat_id, user_id),
            )
            return cur.fetchall()
def format_ideas(rows: list[tuple[int, str]]) -> str:
    if not rows:
        return "No saved ideas yet. Add one with <code>/idea your idea</code>"

    lines = ["<b>💡 Saved Ideas</b>", ""]
    for index, ( raw_content,) in enumerate( rows, start=1):
        safe_content = html.escape(raw_content.strip())
        if len(safe_content) > 120:
            safe_content = f"{safe_content[:117]}..."
        lines.append(f"<code>{index}.</code>  {safe_content.title()}")

    return "\n".join(lines)