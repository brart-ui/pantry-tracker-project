# Pantry Tracker

## The Client and the Problem

The sample client is a fictional household that wants to keep track of its pantry.
Before shopping or cooking, the household needs to know how much food is on hand
and which items are running low. Checking shelves by hand can lead to missed items
and duplicate purchases. Pantry Tracker answers simple questions in one place.
This household is a sample client assumption because the complete client description
was not included in the supplied assignment excerpt.

## Why It Matters

1. USDA explains that a “Best if Used By/Before” date describes best flavor or
   quality rather than a food-safety deadline. Showing the recorded date with that
   meaning helps the client avoid treating a quality label as a safety verdict.
   Sources: [USDA FSIS: Food Product Dating](https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/food-product-dating)
   and [USDA FSIS: explanation of product dates](https://ask.fsis.usda.gov/article/Can-I-keep-meat-or-poultry-that-has-a-use-by-date-in-my-refrigerator-until-the-use-by-date).
2. EPA reports that about one-third of food in the United States goes uneaten.
   EPA also recommends checking pantry supplies before shopping to avoid buying
   food already on hand. This tool makes that inventory check easier.
   Source: [EPA: Preventing Wasted Food at Home](https://www.epa.gov/recycle/preventing-wasted-food-home).

Sources checked November 16, 2026. The tool helps organize supplies; these facts
are not a claim that its use guarantees savings or prevents waste.

## What the Tool Does

This version lets the client:

- Look up a full item name or a useful whole word, such as `Corn` or `Rice`.
- Ask `how many cans of corn do we have` or `how much peanut butter do we have`.
- Ask `what is low` to see items at or below their low-stock levels.
- See quantity, package unit, category, best-by date, and stock status.
- Search repeatedly until typing `quit`.

The completed project is intended to help the client check quantities and plan
restocking. Milestone 3 will move the starting data into an editable CSV file and
add the features required in the remaining Project Overview.

This version reads a built-in sample inventory. It does not change quantities,
save purchases, handle partial packages, compare package sizes, order groceries,
plan meals, or decide whether food is safe to eat. It understands the listed
question patterns rather than every possible sentence. With several matches, it
shows each item separately instead of adding unlike products together.

## About the Data

All 32 products, quantities, low-stock levels, and dates are invented for this
assignment. Generic product names are used; no real household records, business
records, people, brands, or accounts are included. The sources above explain the
problem; they are not sources of inventory records or sample date values.

The program stores its data as a Python list of dictionaries, one per product:

| Field | Meaning | Example |
| --- | --- | --- |
| `item` | Clear product name | `Canned Corn` |
| `category` | Product group | `Vegetables` |
| `quantity` | Number of unopened packages on hand | `12` |
| `low_stock_level` | Restocking threshold, in the same package unit | `4` |
| `best_by_date` | Fictional best-by date in YYYY-MM-DD form | `2028-06-30` |
| `unit` | Package unit, added to make quantities clear | `cans` |

Quantities and thresholds are nonnegative whole numbers. Names are unique and
consistent. Dates are valid calendar dates in the required format. Each row
represents one product and one sample batch with one date. Counts do not represent
servings or weights. Low stock means `quantity <= low_stock_level`, including zero.
There are 11 low or out-of-stock sample items. Canned Spinach and Crackers have zero
packages; Tomato Paste is exactly at its threshold. All dates are fictional labels,
not estimates of how long food can be stored. These choices follow the Data Rules
visible in the supplied excerpt; the full Project Overview Data Rules still need
to be checked before submission.

## How to Run

1. Install Python 3 if needed.
2. Open the project folder in VS Code.
3. Open **Terminal > New Terminal** in that folder.
4. Run `python app.py`. On Windows, `py app.py` also works. On systems that use
   the `python3` command, run `python3 app.py`.
5. Type an item or one of the example questions. Type `quit` to close the program.

No extra Python packages are needed. See `GITHUB_SETUP.txt` for creating the public
repository, restoring the included branches, and opening the required Issues.

### Sample Run

```text
Pantry Tracker — fictional sample pantry
Enter an item or ask: how many cans of corn do we have
Type 'what is low' to see low stock, or 'quit' to exit.
Quantities count unopened packages. Best-by dates describe quality.
Pantry> how many cans of corn do we have
Canned Corn
  On hand: 12 cans
  Category: Vegetables
  Low-stock level: 4 cans
  Best by: 2028-06-30
  Status: In stock

Pantry> Tomato Paste
Tomato Paste
  On hand: 2 cans
  Category: Vegetables
  Low-stock level: 2 cans
  Best by: 2028-02-29
  Status: LOW STOCK

Pantry> Dragon Fruit
No matching item found. Try a name such as Canned Corn or Rice.
Pantry> quit
Goodbye!
```

## Test Results

The following 19 console cases were executed on November 16, 2026. Each case
runs the actual program as a separate process. Most supply `quit` after the input
to confirm a clean exit. The two quit cases supply a later search to confirm the
program exits before processing it. Python string notation preserves spaces;
`''` means pressing Enter, and `\n` separates two entries in the same session.
The actual-result column condenses recorded output. Full captured output is in
`TEST_TRANSCRIPT.txt`.

| What you typed | Expected result | Actual result | Pass or fail |
| --- | --- | --- | --- |
| `'Canned Corn'` | 12 cans of Canned Corn | Canned Corn; On hand: 12 cans | Pass |
| `'CANNED CORN'` | 12 cans, ignoring case | Canned Corn; On hand: 12 cans | Pass |
| `'  canned corn  '` | 12 cans, ignoring edge spaces | Canned Corn; On hand: 12 cans | Pass |
| `'how many cans of corn do we have'` | 12 cans of Canned Corn | Canned Corn; On hand: 12 cans | Pass |
| `' HOW MANY CANS OF CORN DO WE HAVE? '` | 12 cans with case, spaces, and punctuation | Canned Corn; On hand: 12 cans | Pass |
| `'Canned    Corn'` | 12 cans, ignoring repeated spaces | Canned Corn; On hand: 12 cans | Pass |
| `'Dragon Fruit'` | Helpful no-match message | No matching item found. Try a name such as Canned Corn or Rice.; Goodbye! | Pass |
| `''` | Ask again after a blank entry | Please enter an item name, 'what is low', or 'quit'.; Goodbye! | Pass |
| `'   '` | Ask again after spaces only | Please enter an item name, 'what is low', or 'quit'.; Goodbye! | Pass |
| `'what is low'` | Exactly 11 low or out-of-stock items | 11 items; includes Tomato Paste and Canned Spinach | Pass |
| `' WHAT IS LOW? '` | Same 11 items with forgiving input | 11 items; includes Tomato Paste and Canned Spinach | Pass |
| `'Canned Spinach'` | Zero cans; OUT OF STOCK | Canned Spinach; On hand: 0 cans; OUT OF STOCK | Pass |
| `'Tomato Paste'` | 2 cans; LOW STOCK at threshold 2 | Tomato Paste; On hand: 2 cans; LOW STOCK | Pass |
| `'Rice'` | Brown Rice: 2 bags; White Rice: 7 bags, separately | White Rice: 7 bags; Brown Rice: 2 bags; separate entries | Pass |
| `'cornmeal'` | No substring match to Corn | No matching item found. Try a name such as Canned Corn or Rice.; Goodbye! | Pass |
| `'cans'` | Helpful message for incomplete query | No matching item found. Try a name such as Canned Corn or Rice.; Goodbye! | Pass |
| `'quit'` | Goodbye and exit immediately | Goodbye! | Pass |
| `'  QUIT  '` | Goodbye and exit, ignoring case and spaces | Goodbye! | Pass |
| `'corn\nblack beans'` | Allow two searches in one session | Canned Corn: 12 cans; Black Beans: 10 cans; Goodbye! | Pass |

Additional checks passed: at least 30 dictionaries, unique names, required fields,
nonnegative integer counts, valid YYYY-MM-DD dates, and an empty low-stock result.
The empty-result check temporarily supplies an inventory with every quantity above
its threshold, then restores the sample data. The test suite contains three test
methods, including one that runs all 19 console cases.

To repeat the checks, run `python test_app.py` (or `py test_app.py` /
`python3 test_app.py`). Successful output ends with `OK`.

### Input Problems Handled

Case and spaces could otherwise prevent a match. The program uses `.lower()` and
`.strip()`, and collapses repeated spaces. It also handles a blank entry by asking
again. Whole-word matching prevents `cornmeal` from incorrectly matching `Corn`.
A zero count displays OUT OF STOCK rather than looking like an absent record.
These are implemented edge-case protections, not claims about bugs observed in an
earlier version. The remainder of Part E was not supplied, so any additional
required reflection must be checked against the complete assignment.
