
import tkinter as tk
from tkinter import messagebox

from data_loader import load_data
from recipe_matcher import find_recipe_matches


# --------------------------------------------------
# PANTRY TO PLATE — COLOR PALETTE
# --------------------------------------------------

LAVENDER = "#E9DDF7"
LIGHT_LAVENDER = "#F5EFFB"
BLUSH = "#F7E4EC"
CREAM = "#FFF9F2"
SAGE = "#A8B99C"
PLUM = "#62536F"
DARK_PLUM = "#45364F"
WHITE = "#FFFFFF"
MUTED = "#93869C"


# --------------------------------------------------
# PANTRY DATA
# --------------------------------------------------

pantry_ingredients = []


# --------------------------------------------------
# INGREDIENT FUNCTIONS
# --------------------------------------------------

def update_ingredient_count():
    ingredient_count.config(
        text=f"{len(pantry_ingredients)} ingredients in your pantry"
    )


def add_ingredient(event=None):
    ingredient = ingredient_entry.get().strip()

    if not ingredient:
        messagebox.showwarning(
            "Missing Ingredient",
            "Please enter an ingredient."
        )
        return

    if ingredient.lower() in [
        item.lower() for item in pantry_ingredients
    ]:
        messagebox.showwarning(
            "Duplicate Ingredient",
            "That ingredient is already in your pantry."
        )
        return

    pantry_ingredients.append(ingredient)
    ingredient_listbox.insert(tk.END, f"  {ingredient}")

    ingredient_entry.delete(0, tk.END)
    ingredient_entry.focus_set()

    update_ingredient_count()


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

    update_ingredient_count()


def clear_pantry():
    if not pantry_ingredients:
        return

    pantry_ingredients.clear()
    ingredient_listbox.delete(0, tk.END)

    update_ingredient_count()
    ingredient_entry.focus_set()


# --------------------------------------------------
# RECIPE RESULTS
# --------------------------------------------------

def find_recipes():
    if not pantry_ingredients:
        messagebox.showwarning(
            "Empty Pantry",
            "Add some ingredients before finding recipes."
        )
        return

    try:
        recipes, ingredients, recipe_ingredients = load_data()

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

        results_window = tk.Toplevel(root)
        results_window.title("Your Recipe Matches")
        results_window.geometry("760x720")
        results_window.minsize(550, 500)
        results_window.configure(bg=CREAM)

        # Results heading
        header = tk.Frame(
            results_window,
            bg=LAVENDER,
            padx=25,
            pady=20
        )
        header.pack(fill="x")

        tk.Label(
            header,
            text="Your Recipe Matches",
            font=("Arial", 23, "bold"),
            bg=LAVENDER,
            fg=DARK_PLUM
        ).pack(anchor="w")

        tk.Label(
            header,
            text=f"We found {len(results)} recipes for your pantry.",
            font=("Arial", 11),
            bg=LAVENDER,
            fg=PLUM
        ).pack(anchor="w", pady=(5, 0))

        # Scrollable results area
        content = tk.Frame(results_window, bg=CREAM)
        content.pack(fill="both", expand=True, padx=15, pady=15)

        canvas = tk.Canvas(
            content,
            bg=CREAM,
            highlightthickness=0
        )

        scrollbar = tk.Scrollbar(
            content,
            orient="vertical",
            command=canvas.yview
        )

        results_frame = tk.Frame(canvas, bg=CREAM)

        window_id = canvas.create_window(
            (0, 0),
            window=results_frame,
            anchor="nw"
        )

        def update_scroll_region(event=None):
            canvas.configure(scrollregion=canvas.bbox("all"))

        def resize_results_frame(event):
            canvas.itemconfigure(window_id, width=event.width)

        results_frame.bind(
            "<Configure>",
            update_scroll_region
        )

        canvas.bind(
            "<Configure>",
            resize_results_frame
        )

        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Recipe cards
        for recipe in results[:10]:

            card = tk.Frame(
                results_frame,
                bg=WHITE,
                padx=20,
                pady=18,
                highlightbackground=LAVENDER,
                highlightthickness=2
            )
            card.pack(fill="x", padx=5, pady=9)

            tk.Label(
                card,
                text=recipe["recipe_name"],
                font=("Arial", 15, "bold"),
                bg=WHITE,
                fg=DARK_PLUM,
                wraplength=620,
                justify="left"
            ).pack(anchor="w")

            match_row = tk.Frame(card, bg=WHITE)
            match_row.pack(fill="x", pady=(10, 12))

            tk.Label(
                match_row,
                text=f"{recipe['match_percentage']}% MATCH",
                font=("Arial", 11, "bold"),
                bg=LIGHT_LAVENDER,
                fg=PLUM,
                padx=10,
                pady=5
            ).pack(side="left")

            tk.Label(
                match_row,
                text=f"  {recipe['cooking_time_minutes']} minutes",
                font=("Arial", 10),
                bg=WHITE,
                fg=MUTED
            ).pack(side="left", padx=8)

            # Ingredients available
            tk.Label(
                card,
                text="YOU ALREADY HAVE",
                font=("Arial", 9, "bold"),
                bg=WHITE,
                fg=PLUM
            ).pack(anchor="w")

            tk.Label(
                card,
                text=", ".join(recipe["matched_ingredients"]) or "None",
                font=("Arial", 10),
                bg=WHITE,
                fg=DARK_PLUM,
                wraplength=620,
                justify="left"
            ).pack(anchor="w", pady=(4, 10))

            # Missing ingredients
            tk.Label(
                card,
                text="STILL NEEDED",
                font=("Arial", 9, "bold"),
                bg=WHITE,
                fg="#987080"
            ).pack(anchor="w")

            tk.Label(
                card,
                text=", ".join(recipe["missing_ingredients"]) or "Nothing! You have everything.",
                font=("Arial", 10),
                bg=WHITE,
                fg=DARK_PLUM,
                wraplength=620,
                justify="left"
            ).pack(anchor="w", pady=(4, 10))

            # Cooking instructions
            tk.Label(
                card,
                text="HOW TO MAKE IT",
                font=("Arial", 9, "bold"),
                bg=WHITE,
                fg=PLUM
            ).pack(anchor="w")

            tk.Label(
                card,
                text=recipe["instructions"],
                font=("Arial", 10),
                bg=WHITE,
                fg=DARK_PLUM,
                wraplength=620,
                justify="left",
                anchor="w"
            ).pack(anchor="w", pady=(4, 0))

        # Close button
        tk.Button(
            results_window,
            text="Back to My Pantry",
            command=results_window.destroy,
            bg=PLUM,
            fg=WHITE,
            activebackground=DARK_PLUM,
            activeforeground=WHITE,
            relief="flat",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=9,
            cursor="hand2"
        ).pack(pady=(0, 15))

    except Exception as error:
        messagebox.showerror(
            "Something Went Wrong",
            f"Unable to find recipes:\n{error}"
        )


# --------------------------------------------------
# MAIN APPLICATION WINDOW
# --------------------------------------------------

root = tk.Tk()

root.title("Pantry to Plate")
root.geometry("580x690")
root.minsize(480, 600)
root.configure(bg=CREAM)


# Welcome header
header = tk.Frame(
    root,
    bg=LAVENDER,
    padx=25,
    pady=22
)
header.pack(fill="x")

tk.Label(
    header,
    text="Pantry to Plate",
    font=("Arial", 27, "bold"),
    bg=LAVENDER,
    fg=DARK_PLUM
).pack(anchor="w")

tk.Label(
    header,
    text="A little inspiration for what's in your kitchen.",
    font=("Arial", 11),
    bg=LAVENDER,
    fg=PLUM
).pack(anchor="w", pady=(5, 0))


# Main content
main_frame = tk.Frame(
    root,
    bg=CREAM,
    padx=28,
    pady=20
)
main_frame.pack(fill="both", expand=True)


# Section heading
tk.Label(
    main_frame,
    text="What's in your pantry today?",
    font=("Arial", 17, "bold"),
    bg=CREAM,
    fg=DARK_PLUM
).pack(anchor="w")

tk.Label(
    main_frame,
    text="Add the ingredients you already have. We'll find recipes for you.",
    font=("Arial", 10),
    bg=CREAM,
    fg=MUTED,
    wraplength=480,
    justify="left"
).pack(anchor="w", pady=(5, 15))


# Ingredient entry
entry_row = tk.Frame(main_frame, bg=CREAM)
entry_row.pack(fill="x")

ingredient_entry = tk.Entry(
    entry_row,
    bg=WHITE,
    fg=DARK_PLUM,
    insertbackground=PLUM,
    relief="flat",
    highlightthickness=2,
    highlightbackground=LAVENDER,
    highlightcolor=PLUM,
    font=("Arial", 12)
)
ingredient_entry.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=10,
    padx=(0, 8)
)

ingredient_entry.bind("<Return>", add_ingredient)


# Add button
tk.Button(
    entry_row,
    text="+ Add",
    command=add_ingredient,
    bg=PLUM,
    fg=WHITE,
    activebackground=DARK_PLUM,
    activeforeground=WHITE,
    relief="flat",
    font=("Arial", 10, "bold"),
    padx=14,
    pady=9,
    cursor="hand2"
).pack(side="right")


# Ingredient counter
ingredient_count = tk.Label(
    main_frame,
    text="0 ingredients in your pantry",
    font=("Arial", 10, "bold"),
    bg=CREAM,
    fg=PLUM
)
ingredient_count.pack(anchor="w", pady=(18, 8))


# Ingredient list
list_frame = tk.Frame(
    main_frame,
    bg=WHITE,
    highlightbackground=LAVENDER,
    highlightthickness=2
)
list_frame.pack(fill="both", expand=True)

ingredient_listbox = tk.Listbox(
    list_frame,
    bg=WHITE,
    fg=DARK_PLUM,
    selectbackground=LAVENDER,
    selectforeground=DARK_PLUM,
    relief="flat",
    borderwidth=0,
    font=("Arial", 12),
    activestyle="none"
)
ingredient_listbox.pack(
    fill="both",
    expand=True,
    padx=8,
    pady=8
)


# Pantry management buttons
management_row = tk.Frame(main_frame, bg=CREAM)
management_row.pack(fill="x", pady=12)

tk.Button(
    management_row,
    text="Remove Selected",
    command=remove_ingredient,
    bg=BLUSH,
    fg=PLUM,
    activebackground=LAVENDER,
    activeforeground=PLUM,
    relief="flat",
    font=("Arial", 9, "bold"),
    padx=12,
    pady=8,
    cursor="hand2"
).pack(side="left")

tk.Button(
    management_row,
    text="Clear Pantry",
    command=clear_pantry,
    bg=LIGHT_LAVENDER,
    fg=PLUM,
    activebackground=BLUSH,
    activeforeground=PLUM,
    relief="flat",
    font=("Arial", 9),
    padx=12,
    pady=8,
    cursor="hand2"
).pack(side="right")


# Find recipes button
tk.Button(
    main_frame,
    text="Find My Recipes",
    command=find_recipes,
    bg=SAGE,
    fg=DARK_PLUM,
    activebackground=LAVENDER,
    activeforeground=DARK_PLUM,
    relief="flat",
    font=("Arial", 13, "bold"),
    padx=25,
    pady=12,
    cursor="hand2"
).pack(fill="x", pady=(5, 12))


# Footer
tk.Label(
    root,
    text="Made with love • Pantry to Plate",
    font=("Arial", 9),
    bg=CREAM,
    fg=MUTED
).pack(pady=(0, 12))


# Start application
if __name__ == "__main__":
    ingredient_entry.focus_set()
    root.mainloop()
