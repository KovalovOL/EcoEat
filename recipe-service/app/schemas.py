from pydantic import BaseModel
from typing import List, Optional

class Step(BaseModel):
    step_number: int
    action: str

class RecipeIngredient(BaseModel):
    name: str
    count_gram: int

class RecipeBase(BaseModel):
    title: str
    ingredients: List[RecipeIngredient]
    steps: List[Step]
    list_restrictions: List[str]
    calories: int
    weidth_grams: int  # ← Виправлено на weidth_grams
    time_to_cook_minutes: int

class RecipeCreate(RecipeBase):
    pass

class RecipeResponse(RecipeBase):
    id: int
    owner_id: int
    
    class Config:
        from_attributes = True

class UserResponse(BaseModel):
    user_id: dict