import json
from pathlib import Path
import os

from database import engine, Base, SessionLocal
from model import Question

RAW_QUESTIONS_DIR = os.path.join(os.path.dirname(__file__), "raw_questions")


def load_questions():
    for path in sorted((Path(RAW_QUESTIONS_DIR)).glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for q in data["questions"]:
            yield q


def main():
    Base.metadata.create_all(bind=engine)

    session = SessionLocal()
    try:
        inserted = 0
        updated = 0
        for q in load_questions():
            existing = session.get(Question, q["id"])
            if existing:
                existing.question_text = q["question"]
                existing.options = q["options"]
                existing.answer = q["answer"]
                existing.chapter = q["chapter"]
                updated += 1
            else:
                session.add(
                    Question(
                        id=q["id"],
                        question_text=q["question"],
                        options=q["options"],
                        answer=q["answer"],
                        chapter=q["chapter"],
                    )
                )
                inserted += 1
        session.commit()
        print(f"Inserted {inserted} questions, updated {updated} questions.")
    finally:
        session.close()


if __name__ == "__main__":
    main()
