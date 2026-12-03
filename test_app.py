"""Run actual console input/output checks: python test_app.py."""
import contextlib
from datetime import date
import importlib.util
import io
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('pantry_app', ROOT / 'app.py')
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)
LOW_NAMES = ['Canned Green Beans', 'Tomato Paste', 'Canned Spinach', 'Pinto Beans',
             'Brown Rice', 'Baking Powder', 'Grape Jelly', 'Canned Chicken',
             'Vegetable Soup', 'Applesauce', 'Crackers']
CASES = [
 ('Canned Corn', '12 cans of Canned Corn', ['Canned Corn\n  On hand: 12 cans']),
 ('CANNED CORN', '12 cans, ignoring case', ['Canned Corn\n  On hand: 12 cans']),
 ('  canned corn  ', '12 cans, ignoring edge spaces', ['Canned Corn\n  On hand: 12 cans']),
 ('how many cans of corn do we have', '12 cans of Canned Corn', ['Canned Corn\n  On hand: 12 cans']),
 (' HOW MANY CANS OF CORN DO WE HAVE? ', '12 cans with case, spaces, and punctuation', ['Canned Corn\n  On hand: 12 cans']),
 ('Canned    Corn', '12 cans, ignoring repeated spaces', ['Canned Corn\n  On hand: 12 cans']),
 ('Dragon Fruit', 'Helpful no-match message', ['No matching item found. Try a name such as Canned Corn or Rice.']),
 ('', 'Ask again after a blank entry', ["Please enter an item name, 'what is low', or 'quit'."]),
 ('   ', 'Ask again after spaces only', ["Please enter an item name, 'what is low', or 'quit'."]),
 ('what is low', 'Exactly 11 low or out-of-stock items', LOW_NAMES),
 (' WHAT IS LOW? ', 'Same 11 items with forgiving input', LOW_NAMES),
 ('Canned Spinach', 'Zero cans; OUT OF STOCK', ['Canned Spinach\n  On hand: 0 cans', 'Status: OUT OF STOCK']),
 ('Tomato Paste', '2 cans; LOW STOCK at threshold 2', ['Tomato Paste\n  On hand: 2 cans', 'Low-stock level: 2 cans', 'Status: LOW STOCK']),
 ('Rice', 'Brown Rice: 2 bags; White Rice: 7 bags, separately', ['Multiple items match.', 'White Rice\n  On hand: 7 bags', 'Brown Rice\n  On hand: 2 bags']),
 ('cornmeal', 'No substring match to Corn', ['No matching item found.']),
 ('cans', 'Helpful message for incomplete query', ['No matching item found.']),
 ('quit', 'Goodbye and exit immediately', ['Goodbye!']),
 ('  QUIT  ', 'Goodbye and exit, ignoring case and spaces', ['Goodbye!']),
 ('corn\nblack beans', 'Allow two searches in one session', ['Canned Corn\n  On hand: 12 cans', 'Black Beans\n  On hand: 10 cans']),
]


def run_case(typed, expected, markers):
    is_quit = typed.strip().lower() == 'quit'
    supplied = typed + '\n' + ('Canned Corn\n' if is_quit else 'quit\n')
    result = subprocess.run([sys.executable, str(ROOT / 'app.py')], input=supplied,
                            text=True, capture_output=True, timeout=5)
    output = result.stdout
    ok = result.returncode == 0 and not result.stderr and all(x in output for x in markers)
    if is_quit:
        ok = ok and 'On hand:' not in output and output.count('Pantry> ') == 1
    else:
        ok = ok and output.endswith('Goodbye!\n')
    if typed.strip().lower().rstrip('?').strip() == 'what is low':
        ok = ok and output.count('  On hand:') == 11 and 'Canned Corn\n' not in output
    # Evidence is copied from stdout, with prompts and startup text removed.
    body = output.split('Pantry> ', 1)[1].replace('Pantry> ', '').strip()
    return ok, body


class PantryTests(unittest.TestCase):
    def test_console_cases(self):
        for typed, expected, markers in CASES:
            with self.subTest(typed=typed):
                ok, body = run_case(typed, expected, markers)
                self.assertTrue(ok, body)

    def test_data_rules_available_in_assignment(self):
        self.assertGreaterEqual(len(app.pantry), 30)
        self.assertEqual(len({p['item'].lower() for p in app.pantry}), len(app.pantry))
        for product in app.pantry:
            for field in ('item', 'category', 'quantity', 'low_stock_level', 'best_by_date'):
                self.assertIn(field, product)
            for field in ('quantity', 'low_stock_level'):
                self.assertIs(type(product[field]), int)
                self.assertGreaterEqual(product[field], 0)
            self.assertEqual(date.fromisoformat(product['best_by_date']).isoformat(), product['best_by_date'])

    def test_nothing_low(self):
        original = app.pantry
        try:
            app.pantry = [dict(p, quantity=p['low_stock_level'] + 1) for p in original]
            matches = app.get_low_stock()
            self.assertEqual(matches, [])
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                app.show_results(matches, low_stock=True)
            self.assertIn('Nothing is low.', output.getvalue())
        finally:
            app.pantry = original


if __name__ == '__main__':
    unittest.main()
