import json
import os
import sqlite3

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak

DB_PATH = os.path.join(os.path.dirname(__file__), "question_db", "questions.db")
chapters = ["F4C1", "F4C2"]


def query(db_path, chapters: list[str]):
    if not chapters:
        raise ValueError("Chapters list cannot be empty.")

    conn = sqlite3.connect(db_path)

    for i in chapters:
        processed_chapters = tuple(chapters)

    query = f"""
    SELECT id, question_text, options, answer, chapter
    FROM QUESTIONS
    WHERE CHAPTER IN {processed_chapters}"""

    conn.row_factory = sqlite3.Row
    cur = conn.execute(query)
    rows = cur.fetchall()
    conn.close()

    return rows


print(query(DB_PATH, chapters))
