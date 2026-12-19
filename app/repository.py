from app.models import Recipe
from pathlib import Path
import json

class RecipeBook:
    """Class representing a recipe book
    Attributes:
      _recipes(list): list of recipe objects
    """

    def __init__(self):
        self._recipes = []
        self._filepath = Path(r"data/recipes.json")
        self._load()

    def clear(self) -> None:
        self._recipes.clear()
        self._save()

    def add_recipe(self, recipe: Recipe) -> None:
        self._recipes.append(recipe)
        self._save()

    def get_all(self) -> list[Recipe]:
        return self._recipes

    def get_recipe(self, index) -> Recipe | None:
        try:
            if int(index) - 1 in range(len(self._recipes)):
                return self._recipes[int(index) - 1]
        except ValueError:
            return None

    # getting a recipe with uuid
    def get_by_id(self, recipe_id: str) -> Recipe | None:

        for recipe in self._recipes:
            if recipe.id == recipe_id:
                return recipe

        return None


    def search_recipe(self, query: str) -> list[Recipe]:
        query = query.strip().lower()
        return list(recipe for recipe in self._recipes if query in recipe.title.lower())

    # saving recipe data to json file
    def _save(self):
        with open(self._filepath, "w", encoding="utf-8") as recipes_file:
            json.dump([recipe.to_dict() for recipe in self._recipes], recipes_file, indent=4, ensure_ascii=False)

    # loading recipe data from json file
    def _load(self):
        if self._filepath.exists():
            with open(self._filepath, "r", encoding="utf-8") as recipes_file:
                data = json.load(recipes_file)
                for recipe in data:
                    self._recipes.append(Recipe.from_dict(recipe))
