#"Track income and expenses for a monthly budget."

class MonthlyBudget:
  #"Store the information for one monthly budget."
  def __init__(self, month, spending_limit):
    #"""Create a budget with empty income and expense records."""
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

#Issac's Functions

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

        
#Earl's Function

def get_spending_limit():
  """Asks for the user's monthly spending limit"""

  while True:
    try:
      spending_limit = float(input("Enter your monthly spending limit: $"))

      if 0 < spending_limit < float("inf"):
        return spending_limit

      else:
        print("Please enter a valid positive amount")

    except ValueError:
      print("Invalid input. Please enter a number.")

def calculate_balance(total_income, total_expenses):
  final_balance = total_income - total_expenses
  return final_balance
# Takes the total income and subtracts the total expenses to return the final balance.

def check_budget(total_expenses, spending_limit):
  """Checks whether expenses are within the monthly limit."""
  if total_expenses < spending_limit:
    return "Within your budget"
  elif total_expenses == spending_limit:
    return "At your budget limit"
  else:
    return "Over your budget"

def get_expenses_by_category(budget):
  """Organize expenses into a dictionary by category."""
  categories = {}

  for expense in budget.expenses:
    category = expense["category"]

    categories[category]= (categories.get(category, 0) + expense["amount"])
  return categories

def generate_summary(month, total_income, total_expenses, spending_limit, expenses):
  """Displays a readable monthly budget report."""


  
  balance = calculate_balance(total_income, total_expenses)
  budget_status = check_budget(total_expenses, spending_limit)
  print("\n========================================")
  text= "MONTHLY SUMMARY"
  print(f"{text:^40}")
  print("="*40)
  print("Month:", month)
  print("-"*40)
  print(f"Total Income:{f'${total_income:,.2f}':>27}")
  print(f"Total Expenses:{f'${total_expenses:,.2f}':>25}")
  print(f"Balance:{f'${balance:,.2f}':>32}")
  print(f"Spending Limit:{f'${spending_limit:,.2f}':>25}")
  print(f"Budget Status:{budget_status:>26}")

  print("\nSpending by Category:")
  for category, amount in expenses.items():
    left_part = f"{category}: "
    right_part = f"${amount:.2f}"
    print(f"{left_part}{right_part:>{40 - len(left_part)}}")
    """left_part is used to determine the length of the category
    so that the amount can be formatted to the right without exceeding 40 spaces."""
  print("="*40 + "\n")

  
"""Main function"""
def main():
  print("MONTHLY BUDGET TRACKER")

  valid_months = (
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
  )

  while True:
    month = input("Enter the month: ").strip().capitalize()

    if month in valid_months:
      print(month) 
      break
    print("Please enter a valid month.")
    """Makes sure the month input is a valid month and capitalizes the input."""

  spending_limit = get_spending_limit()

  budget = MonthlyBudget(month, spending_limit)

  """Enters income"""
  print("\nEnter your income.")
  print("Type 'next' when finished.")

  while True:
    amount = input("Enter income amount: $")    
    if amount.lower() == "next":
      break

    if add_income(budget, amount):
      print("Succesfull income addition.")

    else:
      print("Failed income addition. Please try again with a positive real number.")
  
  """Enters expenses"""
  print("\nEnter your your expenses.")
  print("Type 'finish' when finished.")

  while True:
    amount = input("\nEnter expense amount: $")    
    if amount.lower() == "finish":
      break

    category = input("Enter expense category: ")

    if add_expense(budget, amount, category):
      print("Succesfull expense addition. ")
    else:
      print("Failed expense addition. Please try again with a positive real number.")

  """ Calculate Totals"""
  total_income = calculate_total_income(budget)
  total_expenses = calculate_total_expenses(budget)
  expenses = get_expenses_by_category(budget)

  """Display final summary"""
  generate_summary(
    month, 
    total_income, 
    total_expenses, 
    spending_limit, 
    expenses
  )
"""Runs the program"""

if __name__ == "__main__":
  main()
