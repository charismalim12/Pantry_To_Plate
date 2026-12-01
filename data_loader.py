
import pandas as pd


def load_data():
    recipes = pd.read_csv("data/recipes.csv")
    ingredients = pd.read_csv("data/ingredients_master.csv")
    recipe_ingredients = pd.read_csv("data/recipe_ingredients.csv")

    return recipes, ingredients, recipe_ingredients
