from app.models import Recipe
from app.repository import RecipeBook

if __name__ == "__main__":
    user_input = ""
    recipe_book = RecipeBook()

    while user_input != "exit":
        menu = "Actions: ADD, CLEAR, LIST, GET, SEARCH, EXIT"
        print(menu)
        user_input = input("Choose action: ").lower().strip()

        if user_input == "add":
            title = input("Enter title: ")
            ingredient_name = ''
            ingredients = dict()
            while True:
                ingredient_name = input("Enter ingredient name (EX to end): ").lower()
                if ingredient_name == 'ex':
                    break
                ingredient_quantity = input("Enter ingredient quantity: ")
                ingredients[ingredient_name] = ingredient_quantity
            instructions = input("Enter instructions: ")
            recipe_book.add_recipe(Recipe(title, ingredients, instructions))

        elif user_input == "clear":
            recipe_book.clear()

        elif user_input == "list":
            print("List of recipes:")
            for n, r in enumerate([recipe.title for recipe in recipe_book.get_all()], 1):
                print(f"{n}. {r}")

        elif user_input == "get":
            index = input("Enter recipe index: ")
            recipe = recipe_book.get_recipe(index)
            print(recipe)

        elif user_input == "search":
            result = recipe_book.search_recipe(input("Enter recipe name: "))
            if result:
                for elem in result:
                    print(f"{elem}")
            else:
                print("Recipe not found")