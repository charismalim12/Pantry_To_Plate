
def normalize_ingredient(ingredient):
    """
    Make ingredient names consistent before comparing them.
    """
    return str(ingredient).strip().lower()


def find_recipe_matches(user_ingredients, recipes, ingredients, recipe_ingredients):
    """
    Compare a user's pantry ingredients with the recipe database.

    Returns recipes ranked by ingredient match percentage.
    """

    # Step 1: Clean the ingredients entered by the user.
    pantry = {
        normalize_ingredient(item)
        for item in user_ingredients
        if normalize_ingredient(item)
    }

    if not pantry:
        raise ValueError("Please enter at least one ingredient.")

    # Step 2: Match ingredient names to their IDs.
    ingredient_lookup = {
        normalize_ingredient(row["ingredient_name"]): row["ingredient_id"]
        for _, row in ingredients.iterrows()
    }

    # Ignore ingredients that are not in our database.
        # Common names that can refer to ingredients in our database
    ingredient_aliases = {
        "chicken": ["chicken breast", "chicken thigh"],
        "salmon": ["salmon fillet"],
        "rice": ["cooked rice", "brown rice"],
        "sugar": ["brown sugar"],
        "pepper": ["black pepper", "bell pepper"],
        "pasta": ["spaghetti", "penne pasta"],
    }

    pantry_ids = set()

    for item in pantry:
        # Check for an exact ingredient match
        if item in ingredient_lookup:
            pantry_ids.add(ingredient_lookup[item])

        # Check for common alternative names
        for alias in ingredient_aliases.get(item, []):
            if alias in ingredient_lookup:
                pantry_ids.add(ingredient_lookup[alias])

    if not pantry_ids:
        return []

    # Step 3: Connect recipe ingredients to their names.
    recipe_data = recipe_ingredients.merge(
        ingredients,
        on="ingredient_id",
        how="inner"
    )

    # Step 4: Examine each recipe.
    results = []

    for _, recipe in recipes.iterrows():

        recipe_id = recipe["recipe_id"]

        # Find all ingredients required by this recipe.
        required = recipe_data[
            recipe_data["recipe_id"] == recipe_id
        ]

        required_ids = set(required["ingredient_id"])

        if not required_ids:
            continue

        # Find ingredients the user already has.
        matched_ids = required_ids.intersection(pantry_ids)


        # Find ingredients the user is missing.
        missing_ids = required_ids - pantry_ids

        # Calculate the match percentage.
        percentage = (len(matched_ids) / len(required_ids)) * 100

        # Convert IDs back into readable ingredient names.
        matched_names = required[
            required["ingredient_id"].isin(matched_ids)
        ]["ingredient_name"].tolist()

        missing_names = required[
            required["ingredient_id"].isin(missing_ids)
        ]["ingredient_name"].tolist()

        # Save the recipe results.
        results.append({
            "recipe_id": recipe_id,
            "recipe_name": recipe["recipe_name"],
            "cuisine": recipe["cuisine"],
            "cooking_time_minutes": recipe["cooking_time_minutes"],
            "difficulty": recipe["difficulty"],
            "servings": recipe["servings"],
            "instructions": recipe["instructions"],
            "match_percentage": round(percentage, 1),
            "matched_ingredients": matched_names,
            "missing_ingredients": missing_names,
            "total_ingredients": len(required_ids)
        })

    # Step 5: Rank recipes from best match to lowest match.
    results.sort(
        key=lambda recipe: (
            -recipe["match_percentage"],
            recipe["recipe_name"]
        )
    )

    return results