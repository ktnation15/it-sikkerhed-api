from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from datetime import datetime
from . import schemas, database, auth
#    Router for item management endpoints, der inkluderer CRUD-operationer og kræver JWT authentication.
router = APIRouter(prefix="/api/v1", tags=["items"])
#    Endpoints for at oprette, læse, opdatere og slette IT-sikkerheds tips, alle beskyttet med JWT authentication.
@router.post("/items", response_model=schemas.ITSikkerhed, status_code=status.HTTP_201_CREATED)
def create_item(item: schemas.ITSikkerhedCreate, current_user: dict = Depends(auth.get_current_user)):
    data = database.load_data()
    item_dict = item.model_dump()
    item_dict["id"] = database.get_next_id(data)
    item_dict["created_at"] = datetime.now().isoformat()
    data.append(item_dict)
    database.save_data(data)
    return item_dict
#    Endpoints for at oprette, læse, opdatere og slette IT-sikkerheds tips, alle beskyttet med JWT authentication.
@router.get("/items", response_model=List[schemas.ITSikkerhed])
def get_items(current_user: dict = Depends(auth.get_current_user)):
    data = database.load_data()
    return sorted(data, key=lambda x: x["created_at"], reverse=True)
#    Endpoints for at oprette, læse, opdatere og slette IT-sikkerheds tips, alle beskyttet med JWT authentication.
@router.get("/items/{id}", response_model=schemas.ITSikkerhed)
def get_item(id: int, current_user: dict = Depends(auth.get_current_user)):
    data = database.load_data()
    for item in data:
        if item["id"] == id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")
#    Endpoints for at oprette, læse, opdatere og slette IT-sikkerheds tips, alle beskyttet med JWT authentication.
@router.put("/items/{id}", response_model=schemas.ITSikkerhed)
def update_item(id: int, updated_item: schemas.ITSikkerhedCreate, current_user: dict = Depends(auth.get_current_user)):
    data = database.load_data()
    for idx, item in enumerate(data):
        if item["id"] == id:
            item_dict = updated_item.model_dump()
            item_dict["id"] = id
            item_dict["created_at"] = item["created_at"]
            data[idx] = item_dict
            database.save_data(data)
            return item_dict
    raise HTTPException(status_code=404, detail="Item not found")
#    Endpoints for at oprette, læse, opdatere og slette IT-sikkerheds tips, alle beskyttet med JWT authentication.
@router.delete("/items/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(id: int, current_user: dict = Depends(auth.get_current_user)):
    data = database.load_data()
    new_data = [item for item in data if item["id"] != id]
    if len(new_data) == len(data):
        raise HTTPException(status_code=404, detail="Item not found")
    database.save_data(new_data)
    return None
