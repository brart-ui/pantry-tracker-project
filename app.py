"""A small pantry tracker using fictional, in-memory sample data."""

# Quantity means unopened packages, not servings or weight.
# Dates are fictional quality labels, not food-safety decisions.
pantry = [{'item': 'Canned Corn',
  'category': 'Vegetables',
  'quantity': 12,
  'low_stock_level': 4,
  'best_by_date': '2028-06-30',
  'unit': 'cans'},
 {'item': 'Canned Green Beans',
  'category': 'Vegetables',
  'quantity': 3,
  'low_stock_level': 4,
  'best_by_date': '2028-04-30',
  'unit': 'cans'},
 {'item': 'Canned Peas',
  'category': 'Vegetables',
  'quantity': 6,
  'low_stock_level': 3,
  'best_by_date': '2028-05-31',
  'unit': 'cans'},
 {'item': 'Canned Carrots',
  'category': 'Vegetables',
  'quantity': 5,
  'low_stock_level': 2,
  'best_by_date': '2028-03-31',
  'unit': 'cans'},
 {'item': 'Canned Tomatoes',
  'category': 'Vegetables',
  'quantity': 8,
  'low_stock_level': 4,
  'best_by_date': '2028-07-31',
  'unit': 'cans'},
 {'item': 'Tomato Paste',
  'category': 'Vegetables',
  'quantity': 2,
  'low_stock_level': 2,
  'best_by_date': '2028-02-29',
  'unit': 'cans'},
 {'item': 'Canned Potatoes',
  'category': 'Vegetables',
  'quantity': 4,
  'low_stock_level': 2,
  'best_by_date': '2028-08-31',
  'unit': 'cans'},
 {'item': 'Canned Spinach',
  'category': 'Vegetables',
  'quantity': 0,
  'low_stock_level': 2,
  'best_by_date': '2028-01-31',
  'unit': 'cans'},
 {'item': 'Black Beans',
  'category': 'Beans',
  'quantity': 10,
  'low_stock_level': 4,
  'best_by_date': '2028-09-30',
  'unit': 'cans'},
 {'item': 'Kidney Beans',
  'category': 'Beans',
  'quantity': 4,
  'low_stock_level': 3,
  'best_by_date': '2028-10-31',
  'unit': 'cans'},
 {'item': 'Pinto Beans',
  'category': 'Beans',
  'quantity': 2,
  'low_stock_level': 3,
  'best_by_date': '2028-11-30',
  'unit': 'cans'},
 {'item': 'Chickpeas',
  'category': 'Beans',
  'quantity': 6,
  'low_stock_level': 3,
  'best_by_date': '2028-12-31',
  'unit': 'cans'},
 {'item': 'White Rice',
  'category': 'Grains',
  'quantity': 7,
  'low_stock_level': 3,
  'best_by_date': '2027-11-30',
  'unit': 'bags'},
 {'item': 'Brown Rice',
  'category': 'Grains',
  'quantity': 2,
  'low_stock_level': 3,
  'best_by_date': '2027-05-31',
  'unit': 'bags'},
 {'item': 'Spaghetti',
  'category': 'Grains',
  'quantity': 9,
  'low_stock_level': 4,
  'best_by_date': '2028-01-31',
  'unit': 'boxes'},
 {'item': 'Macaroni',
  'category': 'Grains',
  'quantity': 5,
  'low_stock_level': 3,
  'best_by_date': '2028-02-29',
  'unit': 'boxes'},
 {'item': 'Rolled Oats',
  'category': 'Grains',
  'quantity': 4,
  'low_stock_level': 2,
  'best_by_date': '2027-08-31',
  'unit': 'containers'},
 {'item': 'All Purpose Flour',
  'category': 'Baking',
  'quantity': 3,
  'low_stock_level': 2,
  'best_by_date': '2027-06-30',
  'unit': 'bags'},
 {'item': 'White Sugar',
  'category': 'Baking',
  'quantity': 6,
  'low_stock_level': 2,
  'best_by_date': '2028-06-30',
  'unit': 'bags'},
 {'item': 'Baking Powder',
  'category': 'Baking',
  'quantity': 1,
  'low_stock_level': 1,
  'best_by_date': '2027-03-31',
  'unit': 'containers'},
 {'item': 'Peanut Butter',
  'category': 'Spreads',
  'quantity': 5,
  'low_stock_level': 2,
  'best_by_date': '2027-09-30',
  'unit': 'jars'},
 {'item': 'Grape Jelly',
  'category': 'Spreads',
  'quantity': 2,
  'low_stock_level': 2,
  'best_by_date': '2027-10-31',
  'unit': 'jars'},
 {'item': 'Canned Tuna',
  'category': 'Protein',
  'quantity': 8,
  'low_stock_level': 4,
  'best_by_date': '2028-11-30',
  'unit': 'cans'},
 {'item': 'Canned Chicken',
  'category': 'Protein',
  'quantity': 3,
  'low_stock_level': 4,
  'best_by_date': '2028-12-31',
  'unit': 'cans'},
 {'item': 'Canned Salmon',
  'category': 'Protein',
  'quantity': 4,
  'low_stock_level': 2,
  'best_by_date': '2028-10-31',
  'unit': 'cans'},
 {'item': 'Chicken Soup',
  'category': 'Soup',
  'quantity': 6,
  'low_stock_level': 3,
  'best_by_date': '2028-05-31',
  'unit': 'cans'},
 {'item': 'Vegetable Soup',
  'category': 'Soup',
  'quantity': 2,
  'low_stock_level': 3,
  'best_by_date': '2028-06-30',
  'unit': 'cans'},
 {'item': 'Canned Peaches',
  'category': 'Fruit',
  'quantity': 7,
  'low_stock_level': 3,
  'best_by_date': '2028-04-30',
  'unit': 'cans'},
 {'item': 'Canned Pears',
  'category': 'Fruit',
  'quantity': 4,
  'low_stock_level': 2,
  'best_by_date': '2028-03-31',
  'unit': 'cans'},
 {'item': 'Applesauce',
  'category': 'Fruit',
  'quantity': 3,
  'low_stock_level': 3,
  'best_by_date': '2027-12-31',
  'unit': 'jars'},
 {'item': 'Olive Oil',
  'category': 'Cooking',
  'quantity': 2,
  'low_stock_level': 1,
  'best_by_date': '2027-07-31',
  'unit': 'bottles'},
 {'item': 'Crackers',
  'category': 'Snacks',
  'quantity': 0,
  'low_stock_level': 2,
  'best_by_date': '2027-02-28',
  'unit': 'boxes'}]


def normalize(text):
    """Ignore case, extra whitespace, and common question punctuation."""
    return " ".join(text.lower().strip().rstrip("?!. ").split())


def find_item(question):
    """Match whole words, allowing a few common quantity questions."""
    name = normalize(question)
    for prefix in ("how many ", "how much of ", "how much "):
        if name.startswith(prefix):
            name = name[len(prefix):]
            break
    for suffix in (" do we have on hand", " do we have", " is on hand"):
        if name.endswith(suffix):
            name = name[:-len(suffix)]
            break
    # Package words let 'cans of corn' match 'Canned Corn'.
    ignored = {"can", "cans", "bag", "bags", "box", "boxes", "jar", "jars",
               "bottle", "bottles", "container", "containers", "of", "the", "canned"}
    words = set(name.split()) - ignored
    if not words:
        return []
    return [product for product in pantry
            if words.issubset(set(normalize(product["item"]).split()))]


def get_low_stock():
    """Include zero quantities and items exactly at their threshold."""
    return [product for product in pantry
            if product["quantity"] <= product["low_stock_level"]]


def show_results(matches, low_stock=False):
    """Print readable results, including empty-result messages."""
    if not matches:
        if low_stock:
            print("Nothing is low. All items are above their low-stock levels.")
        else:
            print("No matching item found. Try a name such as Canned Corn or Rice.")
        return
    if low_stock:
        print("Low stock (on hand is at or below the low-stock level):")
    elif len(matches) > 1:
        print("Multiple items match. Quantities are shown separately:")
    for product in matches:
        print(product["item"])
        print(f"  On hand: {product['quantity']} {product['unit']}")
        print(f"  Category: {product['category']}")
        print(f"  Low-stock level: {product['low_stock_level']} {product['unit']}")
        print(f"  Best by: {product['best_by_date']}")
        if product["quantity"] == 0:
            print("  Status: OUT OF STOCK")
        elif product["quantity"] <= product["low_stock_level"]:
            print("  Status: LOW STOCK")
        else:
            print("  Status: In stock")
        print()


def main():
    print("Pantry Tracker — fictional sample pantry")
    print("Enter an item or ask: how many cans of corn do we have")
    print("Type 'what is low' to see low stock, or 'quit' to exit.")
    print("Quantities count unopened packages. Best-by dates describe quality.")
    while True:
        try:
            question = input("Pantry> ")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        command = normalize(question)
        if not command:
            print("Please enter an item name, 'what is low', or 'quit'.")
        elif command == "quit":
            print("Goodbye!")
            break
        elif command in ("what is low", "what's low", "low", "low stock"):
            show_results(get_low_stock(), low_stock=True)
        else:
            show_results(find_item(question))


if __name__ == "__main__":
    main()
