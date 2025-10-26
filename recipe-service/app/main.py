from fastapi import FastAPI, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import RecipeCreate, RecipeResponse
import app.crud as crud
import requests
from typing import Optional

# Вимкнути автоматичний redirect з /path на /path/
app = FastAPI(redirect_slashes=False)

USER_SERVICE_URL = "http://user-service:30080/me"

async def get_current_user(authorization: Optional[str] = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Authorization header missing")
    
    headers = {"Authorization": authorization}
    try:
        response = requests.get(USER_SERVICE_URL, headers=headers)
        response.raise_for_status()
        user_data = response.json()
        return user_data
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=401, detail=f"Authentication failed: {str(e)}")

# Тепер достатньо одного endpoint без дублікатів
@app.post("/recipes/", response_model=RecipeResponse)
async def create_recipe(
    recipe: RecipeCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user_id = current_user["user_id"]["id"]
    return crud.create_recipe(db=db, recipe=recipe, owner_id=user_id)

@app.get("/recipes/", response_model=list[RecipeResponse])
async def get_all_recipes(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user_id = current_user["user_id"]["id"]
    return crud.get_user_recipes(db=db, owner_id=user_id)

@app.get("/recipes/{recipe_id}", response_model=RecipeResponse)
async def get_recipe(
    recipe_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user_id = current_user["user_id"]["id"]
    recipe = crud.get_recipe_by_id(db=db, recipe_id=recipe_id, owner_id=user_id)
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return recipe