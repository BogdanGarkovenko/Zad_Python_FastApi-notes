from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Note(BaseModel):
    text: str

notes = []
current_id = 1


@app.get("/notes")
def get_notes():
    return notes

@app.post("/notes")
def add_note(note: Note):
    global current_id
    new_note = {"id": current_id, "text": note.text}
    notes.append(new_note)
    current_id += 1
    return {"message": "Note added", "note": new_note}

@app.put("/notes/{note_id}")
def update_note(note_id: int, note: Note):
    for n in notes:
        if n["id"] == note_id:
            n["text"] = note.text
            return {"message": "Note updated", "note": n}
    raise HTTPException(status_code=404, detail="Note not found")

@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    for n in notes:
        if n["id"] == note_id:
            notes.remove(n)
            return {"message": "Note deleted"}
    raise HTTPException(status_code=404, detail="Note not found")