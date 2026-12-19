from app.models import Recipe


class RecipeBook:
    """Class representing a recipe book
    Attributes:
      _recipes(list): list of recipe objects
    """

    def __init__(self):
        self._recipes = []

    def clear(self) -> None:
        self._recipes.clear()

    def add_recipe(self, recipe: Recipe) -> None:
        self._recipes.append(recipe)

    def get_all(self) -> list[Recipe]:
        return self._recipes

    def get_recipe(self, index) -> Recipe | None:
        try:
            if int(index) - 1 in range(len(self._recipes)):
                return self._recipes[int(index) - 1]
        except ValueError:
            return None

    def search_recipe(self, query: str) -> list[Recipe]:
        query = query.strip().lower()
        return list(recipe for recipe in self._recipes if query in recipe.title.lower())
