
from project import calculate_balance, check_budget, generate_summary

# Test 1: Calculate balance.
def test_calculate_balance():
  assert calculate_balance(3000,2000) == 1000
  assert calculate_balance(1500,500) == 1000
  assert calculate_balance(1000,1200) == -200

# Test 2: Check total expenses against spending limit.
def test_check_budget():
  assert check_budget(500, 1000) == ""
  assert check_budget(1000, 1000) == ""
  assert check_budget(1200, 1000) == ""

from project import (
    MonthlyBudget,
    validate_amount,
    add_income,
    calculate_total_income,
)


def test_validate_amount():
    """Check valid amounts and invalid inputs."""
    assert validate_amount("100") == 100.0
    assert validate_amount("25.50") == 25.5
    assert validate_amount("hello") is None
    assert validate_amount("") is None
    assert validate_amount("0") is None
    assert validate_amount("-10") is None
    assert validate_amount("inf") is None
    assert validate_amount("nan") is None


def test_add_income():
    """Check that valid income is added and invalid income is rejected."""
    budget = MonthlyBudget("December", 1000)

    assert add_income(budget, 500) is True
    assert add_income(budget, "200.50") is True
    assert budget.income == [500.0, 200.5]

    assert add_income(budget, -20) is False
    assert add_income(budget, "hello") is False
    assert budget.income == [500.0, 200.5]


def test_calculate_total_income():
    """Check totals for empty and multiple income entries."""
    budget = MonthlyBudget("December", 1000)

    assert calculate_total_income(budget) == 0

    add_income(budget, 500)
    add_income(budget, 250.50)

    assert calculate_total_income(budget) == 750.5
main
