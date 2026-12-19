from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.models import Recipe
from app.repository import RecipeBook
from pydantic import BaseModel

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins = list,
    allow_methods = ["*"],
    allow_headers = ["*"]
)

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

@app.get("/recipes/{recipe_id}", response_model=RecipeOut)
def get_recipe(recipe_id: str):
    recipe = recipe_book.get_by_id(recipe_id)
    if recipe is None:
        raise HTTPException(status_code=404, detail=f"Recipe {recipe_id} not found")
    return recipe.to_dict()


