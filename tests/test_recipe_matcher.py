import unittest
import pandas as pd

from recipe_matcher import find_recipe_matches


class TestRecipeMatcher(unittest.TestCase):

    def setUp(self):

        # Create sample recipes.
        self.recipes = pd.DataFrame([
            {
                "recipe_id": 1,
                "recipe_name": "Chicken Rice Bowl",
                "cuisine": "American",
                "cooking_time_minutes": 25,
                "difficulty": "Easy",
                "servings": 2,
                "instructions": "Cook everything together."
            },
            {
                "recipe_id": 2,
                "recipe_name": "Garlic Pasta",
                "cuisine": "Italian",
                "cooking_time_minutes": 20,
                "difficulty": "Easy",
                "servings": 2,
                "instructions": "Cook pasta and add garlic."
            }
        ])

        # Create sample ingredients.
        self.ingredients = pd.DataFrame([
            {"ingredient_id": 1, "ingredient_name": "chicken breast"},
            {"ingredient_id": 2, "ingredient_name": "garlic"},
            {"ingredient_id": 3, "ingredient_name": "rice"},
            {"ingredient_id": 4, "ingredient_name": "pasta"}
        ])

        # Connect ingredients to recipes.
        self.recipe_ingredients = pd.DataFrame([
            {"recipe_id": 1, "ingredient_id": 1},
            {"recipe_id": 1, "ingredient_id": 2},
            {"recipe_id": 1, "ingredient_id": 3},
            {"recipe_id": 2, "ingredient_id": 2},
            {"recipe_id": 2, "ingredient_id": 4}
        ])

    def test_perfect_match(self):

        results = find_recipe_matches(
            ["chicken breast", "garlic", "rice"],
            self.recipes,
            self.ingredients,
            self.recipe_ingredients
        )

        self.assertEqual(results[0]["match_percentage"], 100.0)

    def test_missing_ingredients(self):

        results = find_recipe_matches(
            ["garlic"],
            self.recipes,
            self.ingredients,
            self.recipe_ingredients
        )

        self.assertEqual(results[0]["match_percentage"], 50.0)
        self.assertEqual(
            results[0]["missing_ingredients"],
            ["pasta"]
        )

    def test_empty_pantry(self):

        with self.assertRaises(ValueError):
            find_recipe_matches(
                [],
                self.recipes,
                self.ingredients,
                self.recipe_ingredients
            )

    def test_unknown_ingredient(self):

        results = find_recipe_matches(
            ["dragon fruit"],
            self.recipes,
            self.ingredients,
            self.recipe_ingredients
        )

        self.assertEqual(results, [])


if __name__ == "__main__":
    unittest.main()
