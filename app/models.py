import uuid


class Recipe:
    """Class representing a recipe
    Attributes:
      id (uuid.UUID): Unique ID for the recipe
      title (str): Title of the recipe
      ingredients (dict): Dictionary of ingredients
      instructions (str): Ingredient instructions
    """

    def __init__(
        self,
        title: str,
        ingredients: dict,
        instructions: str,
        recipe_id: str | None = None,
    ) -> None:
        self.id = recipe_id if recipe_id else str(uuid.uuid4())
        self.title = title
        self.ingredients = ingredients
        self.instructions = instructions

    def __str__(self):
        description = f'{self.title}\n'.upper()
        description += 'Ingredients:\n'
        for k, v in self.ingredients.items():
            description += f'\u2022 {k}: {v}\n'
        description += 'Instructions:\n'
        description += self.instructions
        description += '\n'
        return description

    def to_dict(self) -> dict:
        return {
            "id": str(self.id),
            "title": self.title,
            "ingredients": self.ingredients,
            "instructions": self.instructions,
        }

    @classmethod
    def from_dict(cls, data: dict):
        title = data["title"]
        ingredients = data["ingredients"]
        instructions = data["instructions"]
        if "id" in data.keys():
            return Recipe(title, ingredients, instructions, data["id"])
        else:
            return Recipe(title, ingredients, instructions)


