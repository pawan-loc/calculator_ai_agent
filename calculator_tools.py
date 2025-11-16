#!/usr/bin/env python3
"""
Calculator Tools - Financial calculation tools for agents
"""

from typing import Dict
from langchain_core.tools import tool


@tool
def mortgage_calculator(
    loan_amount: float,
    annual_interest_rate: float,
    loan_term_years: int
) -> dict:
    """
    Calculate monthly mortgage payment and total costs.
    
    Use this tool to calculate:
    - Monthly mortgage payment
    - Total amount paid over loan term
    - Total interest paid
    
    Args:
        loan_amount: The principal loan amount in dollars
        annual_interest_rate: Annual interest rate as a percentage (e.g., 6.5 for 6.5%)
        loan_term_years: Loan term in years (typically 15 or 30)
    
    Returns:
        Dictionary with mortgage calculation results
    """
    try:
        # Convert annual rate to monthly rate
        monthly_rate = (annual_interest_rate / 100) / 12
        
        # Total number of payments
        num_payments = loan_term_years * 12
        
        # Calculate monthly payment using mortgage formula
        # M = P[r(1+r)^n]/[(1+r)^n-1]
        if monthly_rate == 0:
            monthly_payment = loan_amount / num_payments
        else:
            monthly_payment = loan_amount * (monthly_rate * (1 + monthly_rate) ** num_payments) / \
                            ((1 + monthly_rate) ** num_payments - 1)
        
        # Calculate totals
        total_payment = monthly_payment * num_payments
        total_interest = total_payment - loan_amount
        
        # Return structured data
        return {
            "calculation_type": "mortgage",
            "monthly_payment": round(monthly_payment, 2),
            "total_payment": round(total_payment, 2),
            "total_interest": round(total_interest, 2),
            "loan_amount": loan_amount,
            "interest_rate": annual_interest_rate,
            "loan_term_years": loan_term_years
        }
        
    except Exception as e:
        return {"error": f"Error calculating mortgage: {str(e)}"}


@tool
def affordability_calculator(
    annual_income: float,
    monthly_debt: float,
    down_payment: float,
    annual_interest_rate: float,
    loan_term_years: int = 30
) -> dict:
    """
    Calculate how much home you can afford based on income and debts.
    
    Use this tool to determine:
    - Maximum home price you can afford
    - Maximum loan amount
    - Estimated monthly payment
    - Debt-to-income ratio
    
    Args:
        annual_income: Your gross annual income in dollars
        monthly_debt: Your total monthly debt payments (credit cards, car loans, etc.)
        down_payment: Amount you have for down payment in dollars
        annual_interest_rate: Expected mortgage interest rate (e.g., 6.5 for 6.5%)
        loan_term_years: Expected loan term in years (default: 30)
    
    Returns:
        Dictionary with affordability calculation results
    """
    try:
        # Calculate monthly income
        monthly_income = annual_income / 12
        
        # Use 28/36 rule: Housing expense should not exceed 28% of gross monthly income
        # and total debt (including housing) should not exceed 36%
        max_housing_expense = monthly_income * 0.28
        max_total_debt = monthly_income * 0.36
        
        # Calculate max monthly payment (lower of the two constraints)
        max_payment_by_housing = max_housing_expense
        max_payment_by_debt = max_total_debt - monthly_debt
        max_monthly_payment = min(max_payment_by_housing, max_payment_by_debt)
        
        # Ensure positive payment
        if max_monthly_payment <= 0:
            return {
                "error": "Your monthly debt is too high relative to your income. You may not qualify for a mortgage."
            }
        
        # Calculate max loan amount using mortgage formula in reverse
        # M = P[r(1+r)^n]/[(1+r)^n-1]
        # Solve for P: P = M * [(1+r)^n-1] / [r(1+r)^n]
        monthly_rate = (annual_interest_rate / 100) / 12
        num_payments = loan_term_years * 12
        
        if monthly_rate == 0:
            max_loan_amount = max_monthly_payment * num_payments
        else:
            max_loan_amount = max_monthly_payment * ((1 + monthly_rate) ** num_payments - 1) / \
                            (monthly_rate * (1 + monthly_rate) ** num_payments)
        
        # Calculate max home price
        max_home_price = max_loan_amount + down_payment
        
        # Calculate debt-to-income ratio
        dti_ratio = ((max_monthly_payment + monthly_debt) / monthly_income) * 100
        
        # Return structured data
        return {
            "calculation_type": "affordability",
            "max_home_price": round(max_home_price, 2),
            "max_loan_amount": round(max_loan_amount, 2),
            "down_payment": down_payment,
            "estimated_monthly_payment": round(max_monthly_payment, 2),
            "annual_income": annual_income,
            "monthly_income": round(monthly_income, 2),
            "monthly_debt": monthly_debt,
            "debt_to_income_ratio": round(dti_ratio, 2),
            "interest_rate": annual_interest_rate,
            "loan_term_years": loan_term_years
        }
        
    except Exception as e:
        return {"error": f"Error calculating affordability: {str(e)}"}


# List of all calculator tools
CALCULATOR_TOOLS = [mortgage_calculator, affordability_calculator]


def get_calculator_tools():
    """
    Get all available calculator tools.
    
    Returns:
        List of calculator tools
    """
    return CALCULATOR_TOOLS


if __name__ == "__main__":
    # Test the calculators
    print("🧪 Testing Calculator Tools\n")
    
    print("=" * 60)
    print("TEST 1: Mortgage Calculator")
    print("=" * 60)
    result1 = mortgage_calculator.invoke({
        "loan_amount": 300000,
        "annual_interest_rate": 6.5,
        "loan_term_years": 30
    })
    print(result1)
    
    print("\n" + "=" * 60)
    print("TEST 2: Affordability Calculator")
    print("=" * 60)
    result2 = affordability_calculator.invoke({
        "annual_income": 80000,
        "monthly_debt": 500,
        "down_payment": 50000,
        "annual_interest_rate": 6.5,
        "loan_term_years": 30
    })
    print(result2)
