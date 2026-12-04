#"Track income and expenses for a monthly budget."

class Monthlybudget:
  #"Store the information for one monthly budget."
 def __init__(self, month, spending_limit):
        #"""Create a budget with empty income and expense records."""
        self.month = month
        self.spending_limit = spending_limit
        self.income = 
        self.expenses = 












#Earl's Function

def calculate_balance(total_income, total_expenses):
  final_total = total_income - total_expense
  return final_balence
# Takes the total income and subtracts the total expenses to return the final balance.

def check_budget(total_expenses, spending_limit):
  """Checks whether expenses are within the monthly limit."""
  if total_expenses < spending_limit:
    return "Within yout budget"
  elif total_expenses == spending_limits:
    return "At your budget limit"
  else:
    return "Over your budget"

def generate_summary(month, total_income, total_expenses, spending_limit, expenses):
  """Displays a readable monthly budget report."""

  balance = calculate_balance(total_income, total_expenses)
  budget_status = check_budget(total_expenses, spending_limit)
  print("\n==============================")
  text= "MONTHLY SUMMARY"
  print(f"{text:^30}")
  print("="*30)
  print("Month:", month)
  print("-"*30)
  print(f"Total Income:{f'${total_income:,.2f}':>17}")
  print(f"Total Expenses:{f'${total_expenses:,.2f}':>15}")
  print(f"Remaining:{f'${balance:,.2f}':>20}")
  print(f"Spending Limit:{f'${spending_limit:,.2f}':>15}")
  print(f"Budget Status:{f'${budget_status:,.2f}':>16}")

  print("\nSpending by Category:")
  for category, amount in expenses.items():
    left_part = f"{category}: "
    right_part = f"${amount:.2f}"
    print(f"{left_part}{right_part:>{30 - len(left_part)}}")
    """left_part is used to determine the length of the category
    so that the amount can be formated to the right without exceeding 30 spaces."""
  print("==============================\n")
