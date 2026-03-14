from fastapi import FastAPI, Request
from fastapi.routing import APIRouter
from fastapi.responses import HTMLResponse
from models.note import Note
from config.db import conn
from schemas.note import NoteEntity, NotesEntity
from fastapi.templating import Jinja2Templates



note = APIRouter()
templates = Jinja2Templates(directory="templates")

@note.get("/", response_class=HTMLResponse)
async def read_item(request: Request):
  
    docs = conn.notes.notes.find({})
    # for doc in docs:
    #   print(doc)
  
    # docs2 = conn.notes.notes.find_one({})
    # print(docs2)
    
    newDocx = []
    for doc in docs:
      newDocx.append({
        "id": doc["_id"],
        "title": doc["title"],
        "desc": doc["content"],
        "important": doc["important"]
      })
    
    return templates.TemplateResponse(
        "index.html", {"request": request, "newDocx": newDocx}
    )
    
    
@note.post("/")
async def create_item(request: Request):
    form = await request.form()
    newNote = {
        "title": form.get("title"),
        "content": form.get("content"),
        "important": True if form.get("important") == "on" else False
    }
    result = conn.notes.notes.insert_one(newNote)
    return {"Success": True}
  
  
@note.post("/delete/{id}")
async def delete_item(id: str):
    from bson import ObjectId
    result = conn.notes.notes.delete_one({"_id": ObjectId(id)})
    if result.deleted_count == 1:
        return {"Success": True}
    else:
        return {"Success": False, "Message": "Note not found"}