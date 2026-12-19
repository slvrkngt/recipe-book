from fastapi import FastAPI
from app.models import Recipe
from app.repository import RecipeBook
from pydantic import BaseModel

app = FastAPI()

class NewRecipe(BaseModel):
    title: str
    ingredients: dict[str,str]
    instructions: str

class RecipeOut(NewRecipe):
    id: str

recipe_book = RecipeBook()

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/recipes", response_model=list[RecipeOut])
def get_recipes():
    recipes = recipe_book.get_all()
    return [recipe.to_dict() for recipe in recipes]

@app.post("/recipes", status_code=201, response_model=RecipeOut)
def add_recipe(recipe: NewRecipe):
    new_recipe = Recipe(recipe.title, recipe.ingredients, recipe.instructions)
    recipe_book.add_recipe(new_recipe)
    return new_recipe.to_dict()

