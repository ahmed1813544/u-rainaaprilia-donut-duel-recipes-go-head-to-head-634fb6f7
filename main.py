"""Donut Duel entry: writes one donut recipe to /output/entry.txt."""

import os

RECIPE = """BROWN BUTTER VANILLA BEAN DONUTS (makes 8)

DOUGH: 240g bread flour (2 cups), 7g instant yeast (2 1/4 tsp), 30g sugar (2 tbsp), 4g fine salt (3/4 tsp), 120ml whole milk at 43C (110F), 1 large egg, room temp, 30g unsalted butter, softened, 1 tsp vanilla.

GLAZE: 30g butter, 120g powdered sugar (1 cup), 2 tbsp milk, 1 tsp vanilla, pinch of salt.

1. Whisk flour, yeast, sugar and salt. Add warm milk, egg and vanilla; stir to a shaggy dough.
2. Knead 8 minutes until smooth, then knead in the butter until soft and glossy.
3. Cover and rise 60-75 minutes until doubled.
4. Roll 1.5cm thick. Cut 8cm rings with 2.5cm holes. Rest 30 minutes until puffy.
5. Brown the glaze butter in a small pan, 2-3 minutes, until amber and nutty; cool 2 minutes.
6. Heat oil to 175C (350F). Fry 2-3 at a time, 60-75 seconds a side, until deep golden. Drain on a rack.
7. Whisk browned butter, sugar, milk, vanilla and salt until smooth. Dip warm donuts; set 10 minutes. Eat same day."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
