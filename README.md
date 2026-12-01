# Pantry to Plate

## Project Overview

Pantry to Plate is a Python-based recipe recommendation application designed to help users make meals using ingredients they already have available.

Users can enter ingredients from their pantry, and the application recommends recipes based on how closely the available ingredients match each recipe. Recipes are ranked by match percentage, helping users find meals they can prepare right away or with only a few additional ingredients.

## Project Goals

- Help users make better use of ingredients they already have.
- Reduce food waste by encouraging users to cook with available ingredients.
- Recommend recipes based on pantry ingredients.
- Calculate recipe match percentages.
- Identify ingredients that are missing from each recipe.
- Support convenient and budget-conscious meal planning.

## Features

- **Ingredient input:** Add ingredients to a pantry list.
- **Ingredient management:** Prevent duplicate or blank entries and remove ingredients from the list.
- **Recipe matching:** Compare pantry ingredients against recipe requirements.
- **Match percentages:** Rank recipes based on the percentage of ingredients available.
- **Missing ingredients:** Show which ingredients are still needed.
- **Recipe details:** Display cooking time, difficulty, servings, and instructions.
- **Graphical interface:** Use a simple desktop interface built with Tkinter.

## Technologies

- Python
- Pandas
- Tkinter
- Git and GitHub

The application currently uses local CSV files to store recipe and ingredient data. Snowflake integration is not currently implemented.

## Dataset

The project uses three CSV datasets:

| File | Description |
|---|---|
| `recipes.csv` | Stores recipe details, cuisine, cooking time, servings, difficulty, and instructions. |
| `ingredients_master.csv` | Stores the master list of ingredients and their categories. |
| `recipe_ingredients.csv` | Connects recipes to their required ingredients, quantities, and units. |

## Project Structure

```text
Pantry_To_Plate/
│
├── data/
│   ├── recipes.csv
│   ├── ingredients_master.csv
│   └── recipe_ingredients.csv
│
├── tests/
│   └── test_recipe_matcher.py
│
├── main.py
├── interface.py
├── recipe_matcher.py
├── data_loader.py
├── check_data.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/charismalim12/Pantry_To_Plate.git
   ```

2. Navigate to the project folder:

   ```bash
   cd Pantry_To_Plate
   ```

3. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

Start the application from the project folder:

```bash
python3 main.py
```

Enter ingredients you have available, add them to your pantry list, and select the option to find recipe matches.

## Running Tests

Run the automated tests from the project folder:

```bash
python3 -m unittest discover -s tests -v
```

The tests cover recipe matching, missing ingredients, empty pantry input, and unknown ingredients.

## Current Project Status

Pantry to Plate is currently in development. The core recipe-matching functionality and desktop interface have been implemented.

Future improvements may include:
- Expanding the recipe database.
- Improving ingredient matching and substitutions.
- Adding more filtering and sorting options.
- Exploring database integration.

## Limitations

- Recipe recommendations are limited to the recipes included in the local datasets.
- Ingredient matching currently relies on ingredient names and a set of common alternative names.
- The application does not currently include nutritional analysis or personalized dietary recommendations.

## AI Use Statement

AI tools were used as a learning and development aid during this project, including help with understanding Python concepts, debugging, improving code, and organizing project documentation. The project was developed and tested by the author, who reviewed and incorporated the suggestions.

## Author

Charisma Lim