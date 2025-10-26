from sqlalchemy.orm import Session
from app.models import Recipe
from app.schemas import RecipeCreate

def create_recipe(db: Session, recipe: RecipeCreate, owner_id: int):
    db_recipe = Recipe(
        title=recipe.title,
        ingredients=[ingredient.dict() for ingredient in recipe.ingredients],
        steps=[step.dict() for step in recipe.steps],
        list_restrictions=recipe.list_restrictions,
        calories=recipe.calories,
        weidth_grams=recipe.weidth_grams,  # ← Виправлено
        time_to_cook_minutes=recipe.time_to_cook_minutes,
        owner_id=owner_id
    )
    db.add(db_recipe)
    db.commit()
    db.refresh(db_recipe)
    return db_recipe

# Решта функцій залишаються незмінними
def get_user_recipes(db: Session, owner_id: int, skip: int = 0, limit: int = 100):
    return db.query(Recipe).filter(Recipe.owner_id == owner_id).offset(skip).limit(limit).all()

def get_recipe_by_id(db: Session, recipe_id: int, owner_id: int):
    return db.query(Recipe).filter(Recipe.id == recipe_id, Recipe.owner_id == owner_id).first()