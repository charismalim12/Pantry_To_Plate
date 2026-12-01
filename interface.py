
import tkinter as tk
from tkinter import messagebox

# Pantry to Plate color palette
LAVENDER = "#E9DDF7"
BLUSH = "#F7E4EC"
CREAM = "#FFF9F2"
SAGE = "#A8B99C"
PLUM = "#62536F"
WHITE = "#FFFFFF"

from data_loader import load_data
from recipe_matcher import find_recipe_matches

# Store the ingredients entered by the user.
pantry_ingredients = []


def add_ingredient():
    ingredient = ingredient_entry.get().strip()

    if not ingredient:
        messagebox.showwarning(
            "Missing Ingredient",
            "Please enter an ingredient."
        )
        return

    if ingredient.lower() in [item.lower() for item in pantry_ingredients]:
        messagebox.showwarning(
            "Duplicate Ingredient",
            "That ingredient is already in your list."
        )
        return

    pantry_ingredients.append(ingredient)
    ingredient_listbox.insert(tk.END, ingredient)

    ingredient_entry.delete(0, tk.END)


def remove_ingredient():
    selected = ingredient_listbox.curselection()

    if not selected:
        messagebox.showwarning(
            "Nothing Selected",
            "Please select an ingredient to remove."
        )
        return

    index = selected[0]
    ingredient_listbox.delete(index)
    pantry_ingredients.pop(index)


def find_recipes():
    if not pantry_ingredients:
        messagebox.showwarning(
            "Empty Pantry",
            "Please add at least one ingredient first."
        )
        return

    try:
        # Load the recipe database.
        recipes, ingredients, recipe_ingredients = load_data()

        # Find recipes that match the pantry ingredients.
        results = find_recipe_matches(
            pantry_ingredients,
            recipes,
            ingredients,
            recipe_ingredients
        )

        if not results:
            messagebox.showinfo(
                "No Matches",
                "No matching recipes were found. Try adding more ingredients."
            )
            return

        # Create a separate window for recipe results.
        results_window = tk.Toplevel(root)
        results_window.title("Your Recipe Matches")
        results_window.geometry("650x650")
        results_window.configure(bg=CREAM)

        # Add a heading.
        tk.Label(
            results_window,
            text="Your Recipe Matches",
            font=("Arial", 20, "bold"),
            bg=CREAM,
            fg=PLUM
        ).pack(pady=15)

        # Create a scrollable results area.
        canvas = tk.Canvas(
            results_window,
            bg=CREAM,
            highlightthickness=0
        )
        scrollbar = tk.Scrollbar(
            results_window,
            orient="vertical",
            command=canvas.yview
        )

        results_frame = tk.Frame(canvas, bg=CREAM)

        results_frame.bind(
            "<Configure>",
            lambda event: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.create_window(
            (0, 0),
            window=results_frame,
            anchor="nw"
        )

        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Display each recipe as its own card.


        # Display each recipe as its own card.
        for recipe in results[:5]:
            card = tk.LabelFrame(
                results_frame,
                text=recipe["recipe_name"],
                font=("Arial", 13, "bold"),
                padx=15,
                pady=10,
                bg=WHITE,
                fg=PLUM,
                relief="groove",
                bd=2
            )
            card.pack(fill="x", padx=15, pady=10)

            tk.Label(
                card,
                text=f"Match: {recipe['match_percentage']}%",
                font=("Arial", 12, "bold"),
                bg=WHITE,
                fg=PLUM
            ).pack(anchor="w")

            tk.Label(
                card,
                text=f"Cooking time: {recipe['cooking_time_minutes']} minutes",
                bg=WHITE,
                fg=PLUM
            ).pack(anchor="w", pady=5)

            tk.Label(
                card,
                text="You have:",
                font=("Arial", 10, "bold"),
                bg=WHITE,
                fg=PLUM
            ).pack(anchor="w")

            tk.Label(
                card,
                text=", ".join(recipe["matched_ingredients"]) or "None",
                wraplength=550,
                justify="left",
                bg=WHITE,
                fg=PLUM
            ).pack(anchor="w")

            tk.Label(
                card,
                text="Still need:",
                font=("Arial", 10, "bold"),
                bg=WHITE,
                fg=PLUM
            ).pack(anchor="w", pady=(8, 0))

            tk.Label(
                card,
                text=", ".join(recipe["missing_ingredients"]) or "None",
                wraplength=550,
                justify="left",
                bg=WHITE,
                fg=PLUM
            ).pack(anchor="w")

            tk.Label(
                card,
                text="Instructions:",
                font=("Arial", 10, "bold"),
                bg=WHITE,
                fg=PLUM
            ).pack(anchor="w", pady=(8, 0))

            tk.Label(
                card,
                text=recipe["instructions"],
                wraplength=550,
                justify="left",
                bg=WHITE,
                fg=PLUM
            ).pack(anchor="w")

        # Add a close button after all recipe cards.
        tk.Button(
            results_window,
            text="Close",
            command=results_window.destroy
        ).pack(pady=10)

    except Exception as error:
        messagebox.showerror(
            "Error",
            f"Something went wrong:\n{error}"
        )

# Create the main application window.
root = tk.Tk()
root.title("Pantry to Plate")
root.geometry("500x500")
root.configure(bg=CREAM)


# Add the application heading.
heading = tk.Label(
    root,
    text="Pantry to Plate",
    font=("Arial", 22, "bold"),
    bg=CREAM,
    fg=PLUM
)
heading.pack(pady=15)


# Add instructions.
instructions = tk.Label(
    root,
    text="Enter the ingredients you currently have:",
    bg=CREAM,
    fg=PLUM,
    font=("Arial", 11)
)
instructions.pack()


# Create the ingredient entry field.
ingredient_entry = tk.Entry(
    root,
    width=35,
    bg=BLUSH,
    fg=PLUM,
    insertbackground=PLUM,
    relief="flat",
    highlightthickness=2,
    highlightbackground=LAVENDER,
    highlightcolor=PLUM,
    font=("Arial", 11)
)
ingredient_entry.pack(pady=10)


# Add the Add Ingredient button.
add_button = tk.Button(
    root,
    text="Add Ingredient",
    command=add_ingredient,
    bg=LAVENDER,
    fg=PLUM,
    activebackground=BLUSH,
    activeforeground=PLUM,
    relief="flat",
    font=("Arial", 10, "bold"),
    padx=12,
    pady=5
)
add_button.pack(pady=5)


# Display the user's ingredients.
ingredient_listbox = tk.Listbox(
    root,
    width=40,
    height=10,
    bg=WHITE,
    fg=PLUM,
    selectbackground=LAVENDER,
    selectforeground=PLUM,
    relief="flat",
    font=("Arial", 11)
)
ingredient_listbox.pack(pady=10)


# Add the Remove Ingredient button.
remove_button = tk.Button(
    root,
    text="Remove Selected Ingredient",
    command=remove_ingredient,
    bg=BLUSH,
    fg=PLUM,
    activebackground=LAVENDER,
    activeforeground=PLUM,
    relief="flat",
    font=("Arial", 10),
    padx=12,
    pady=5
)
remove_button.pack(pady=5)


# Add the Find Recipes button.
find_button = tk.Button(
    root,
    text="Find Recipes",
    command=find_recipes,
    bg=SAGE,
    fg=PLUM,
    activebackground=LAVENDER,
    activeforeground=PLUM,
    relief="flat",
    font=("Arial", 11, "bold"),
    padx=18,
    pady=7
)
find_button.pack(pady=15)


# Start the application.
if __name__ == "__main__":
    root.mainloop()