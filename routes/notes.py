from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from starlette.responses import RedirectResponse

from config.db import conn

note = APIRouter()
templates = Jinja2Templates(directory="templates")

@note.get("/", response_class=HTMLResponse)
async def read_item(request: Request):
    try:
        docs = conn.notesDB.notes.find({})
        newDocs = [
            {"id": str(doc["_id"]), "title": doc.get("title", ""), "desc": doc.get("desc", "")}
            for doc in docs
        ]
        return templates.TemplateResponse("index.html", {"request": request, "newDocs": newDocs})
    except Exception as e:
        print("READ ERROR:", e)
        raise HTTPException(status_code=500, detail=str(e))


@note.post("/")
async def create_item(request: Request):
        form_dict = dict(await request.form())
        result = conn.notesDB.notes.insert_one(form_dict)
        # Redirect back to home so user sees new note
        return RedirectResponse(url="/?msg=Note+added+successfully", status_code=303)


@note.post("/delete/{note_id}")
async def delete_item_via_post(note_id: str, request: Request):
    try:
        # Ensure that ObjectId is used correctly
        from bson import ObjectId
        object_id = ObjectId(note_id)

        # Delete the note from the database by its ObjectId
        result = conn.notesDB.notes.delete_one({"_id": object_id})

        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Note not found")

        return RedirectResponse(url="/?msg=Note+deleted+successfully", status_code=303)

    except Exception as e:
        print(f"Error deleting note: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")