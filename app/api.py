from fastapi import FastAPI

from app.models import Recipe
from app.repository import RecipeBook

app = FastAPI()
recipe_book = RecipeBook()

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/recipes")
def get_recipes():
    recipes = recipe_book.get_all()
    return [recipe.to_dict() for recipe in recipes]


