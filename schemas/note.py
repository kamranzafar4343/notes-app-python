def noteEntity(item) -> dict:
    return {
        "id": str(item["_id"]),
        "title": item.get("title"),
        "desc": item.get("desc"),
    }

def notesEntity(items) -> list:
    return [noteEntity(item) for item in items]