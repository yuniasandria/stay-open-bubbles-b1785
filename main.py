import os

RECIPE = "85g flour, 15g cornstarch, 4g baking powder, 1g baking soda, 8g sugar, 2g salt, 1 egg, 145ml buttermilk, 20g melted butter; 10 folds; rest 10 min; 180C pan; flip open bubbles; 60 sec; cornstarch rim."
assert len(RECIPE) <= 200, f"Recipe too long: {len(RECIPE)} chars"
assert "\n" not in RECIPE, "Recipe must be single line"
assert RECIPE[0].isdigit(), "Recipe must start with ingredient amount"

entry_out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
if os.path.isdir(entry_out) or not entry_out.endswith(".txt"):
    entry_out = os.path.join(entry_out, "entry.txt")
os.makedirs(os.path.dirname(entry_out), exist_ok=True)
with open(entry_out, "w", encoding="utf-8") as f:
    f.write(RECIPE + "\n")
