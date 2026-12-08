#"Track income and expenses for a monthly budget."

class Monthlybudget:
  #"Store the information for one monthly budget."
 def __init__(self, month, spending_limit):
        """Create a budget with empty income and expense records."""
        self.month = month
        self.spending_limit = spending_limit
        self.income = []
        self.expenses = []


# Gurraj's function 
def validate_amount(text):
    """Return a positive amount, or None if the input is invalid."""
    try:
        amount = float(text)
    except (ValueError, TypeError):
        return None

    if 0 < amount < float("inf"):
        return amount

    return None


def add_income(budget, amount):
    """Add valid income and return whether it was added."""
    valid_amount = validate_amount(amount)

    if valid_amount is None:
        return False

    budget.income.append(valid_amount)
    return True


def calculate_total_income(budget):
    """Return the total of all recorded income."""
    total = 0

    for amount in budget.income:
        total = total + amount

    return total


def add_expense(budget, amount, category):
    """Record a valid expense and return whether it was added."""
    valid_amount = validate_amount(amount)
    if valid_amount is None:
        return False

    if not isinstance(category, str):
        return False

    category = category.strip().lower()
    if not category:
        return False

    expense = {"amount": valid_amount, "category": category}
    budget.expenses.append(expense)
    return True


def calculate_total_expenses(budget):
    """Return the total amount of all recorded expenses."""
    total = 0
    for expense in budget.expenses:
        total = total + expense["amount"]
    return total


def calculate_category_total(budget, category):
    """Return the total amount spent in the requested category."""
    if not isinstance(category, str):
        return 0

    category = category.strip().lower()
    total = 0
    for expense in budget.expenses:
        if expense["category"] == category:
            total = total + expense["amount"]
    return total
