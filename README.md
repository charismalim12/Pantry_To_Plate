# Pantry to Plate 🍽️

## Project Overview

Pantry to Plate is a Python-based recipe recommendation application designed to help users make meals using ingredients they already have available.

Instead of deciding what to cook and then shopping for every ingredient, users can enter the ingredients in their pantry and receive recipe recommendations based on what they already own.

The goal is to make everyday meal planning easier, reduce food waste, and encourage people to explore different cuisines.

## Features

- Add ingredients to a virtual pantry.
- Prevent blank and duplicate ingredient entries.
- Remove individual ingredients or clear the entire pantry.
- Find recipes based on available ingredients.
- Display recipe match percentages.
- Identify ingredients the user already has and ingredients they are missing.
- Display recipe names, cooking times, and instructions.
- Present recipe recommendations in a scrollable, organized interface.
- Use a custom pastel-inspired interface with lavender, blush pink, cream, and sage colors.

## Technologies Used

- Python
- Pandas
- Tkinter
- CSV files
- Git and GitHub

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

Additional draft datasets and local backups may exist during development and are not necessarily part of the active application.

## Main Python Files

- **main.py:** Launches the application.
- **interface.py:** Contains the Tkinter graphical user interface and user interactions.
- **recipe_matcher.py:** Contains the logic used to compare pantry ingredients with recipe requirements.
- **data_loader.py:** Loads recipe and ingredient information from CSV files.
- **check_data.py:** Helps validate the consistency and quality of the recipe database.
- **tests/:** Contains automated tests for the recipe-matching functionality.

## Database

The application currently uses three primary CSV files:

- `recipes.csv` — Stores recipe information.
- `ingredients_master.csv` — Stores the ingredient database.
- `recipe_ingredients.csv` — Connects recipes to their required ingredients and quantities.

An expanded recipe and ingredient database is also being developed. These additional datasets are undergoing review and validation before being integrated into the active application.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/charismalim12/Pantry_To_Plate.git
```

### 2. Navigate into the project directory

```bash
cd Pantry_To_Plate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python3 main.py
```

## Running Tests

To run the automated tests:

```bash
python3 -m unittest discover -s tests -v
```

## Python Concepts Demonstrated

This project demonstrates several Python programming concepts:

- **Functions:** Used to organize application behavior, including ingredient management and recipe matching.
- **Lists:** Used to store and manage ingredients entered by the user.
- **Conditional statements and loops:** Used to validate input, compare ingredients, and display recipe recommendations.
- **Exception handling:** Used to handle potential errors during application execution.
- **Data handling:** Pandas is used to read and process CSV datasets.

## Current Development Status

The application currently has a functioning Tkinter interface and a recipe-matching foundation.

Development is ongoing, with a focus on:

- Expanding and validating the recipe database.
- Improving ingredient relationships and aliases.
- Integrating the expanded datasets into the application.
- Testing recipe recommendations for accuracy.
- Improving the overall user experience.

## Future Improvements

- Expand the recipe collection.
- Improve ingredient substitutions and alias recognition.
- Add more detailed recipe information.
- Improve recipe filtering and sorting.
- Continue refining the interface and user experience.

## Limitations

Recipe recommendations depend on the accuracy and completeness of the ingredient database. A recipe may not appear if the user's pantry ingredients do not sufficiently match its requirements.

## AI Assistance

AI tools were used as development support for brainstorming, troubleshooting, reviewing data structures, and improving the user interface and documentation. Suggested changes were reviewed and tested during development. The application logic, implementation decisions, and final project verification remain part of the development process.

## Author

Charisma Lim
