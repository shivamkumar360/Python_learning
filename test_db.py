from db_session import SessionLocal
from models import Note

db = SessionLocal()

try:
    notes = db.query(Note).all()

    for note in notes:
        print(note.id, note.title, note.content, note.created_at)

finally:
    db.close()