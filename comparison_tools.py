#!/usr/bin/env python3
"""
Comparison Tools - Tools for comparing different financial scenarios
Uses existing mortgage and affordability calculators
"""

from typing import Dict, List
from langchain_core.tools import tool
from calculator_tools import mortgage_calculator, affordability_calculator


@tool
def compare_mortgage_scenarios(
    scenario_1: Dict,
    scenario_2: Dict
) -> dict:
    """
    Compare two mortgage scenarios side by side.
    
    Use this tool to compare different mortgage options such as:
    - Different interest rates
    - Different loan terms (15 vs 30 years)
    - Different loan amounts
    
    Args:
        scenario_1: First mortgage scenario with keys: loan_amount, annual_interest_rate, loan_term_years
        scenario_2: Second mortgage scenario with keys: loan_amount, annual_interest_rate, loan_term_years
    
    Returns:
        Dictionary with comparison results including both scenarios and analysis
    """
    try:
        # Calculate both scenarios using existing mortgage calculator
        result_1 = mortgage_calculator.invoke(scenario_1)
        result_2 = mortgage_calculator.invoke(scenario_2)
        
        # Check for errors
        if "error" in result_1 or "error" in result_2:
            return {"error": "Error calculating one or both scenarios"}
        
        # Build descriptions
        desc_1 = f"${scenario_1['loan_amount']:,.0f} loan at {scenario_1['annual_interest_rate']}% for {scenario_1['loan_term_years']} years"
        desc_2 = f"${scenario_2['loan_amount']:,.0f} loan at {scenario_2['annual_interest_rate']}% for {scenario_2['loan_term_years']} years"
        
        # Calculate differences
        monthly_diff = abs(result_1['monthly_payment'] - result_2['monthly_payment'])
        total_diff = abs(result_1['total_payment'] - result_2['total_payment'])
        interest_diff = abs(result_1['total_interest'] - result_2['total_interest'])
        
        # Determine best option (lower total payment)
        best_option = "scenario_1" if result_1['total_payment'] < result_2['total_payment'] else "scenario_2"
        
        # Build recommendation
        if best_option == "scenario_1":
            recommendation = f"Scenario 1 saves you ${monthly_diff:,.2f} per month and ${total_diff:,.2f} total over the loan term"
        else:
            recommendation = f"Scenario 2 saves you ${monthly_diff:,.2f} per month and ${total_diff:,.2f} total over the loan term"
        
        # Return unified comparison format
        return {
            "request_type": "comparison",
            "comparison_type": "mortgage",
            "scenarios": [
                {
                    "id": "scenario_1",
                    "description": desc_1,
                    "results": result_1
                },
                {
                    "id": "scenario_2",
                    "description": desc_2,
                    "results": result_2
                }
            ],
            "analysis": {
                "best_option": best_option,
                "key_differences": {
                    "monthly_payment_difference": round(monthly_diff, 2),
                    "total_payment_difference": round(total_diff, 2),
                    "total_interest_difference": round(interest_diff, 2)
                },
                "recommendation": recommendation
            }
        }
        
    except Exception as e:
        return {"error": f"Error comparing mortgages: {str(e)}"}


@tool
def compare_affordability_scenarios(
    scenario_1: Dict,
    scenario_2: Dict
) -> dict:
    """
    Compare two affordability scenarios side by side.
    
    Use this tool to compare how different factors affect home affordability:
    - Different income levels
    - Different debt amounts
    - Different down payments
    
    Args:
        scenario_1: First affordability scenario with keys: annual_income, monthly_debt, down_payment, annual_interest_rate, loan_term_years
        scenario_2: Second affordability scenario with same keys
    
    Returns:
        Dictionary with comparison results including both scenarios and analysis
    """
    try:
        # Calculate both scenarios using existing affordability calculator
        result_1 = affordability_calculator.invoke(scenario_1)
        result_2 = affordability_calculator.invoke(scenario_2)
        
        # Check for errors
        if "error" in result_1 or "error" in result_2:
            return {"error": "Error calculating one or both scenarios"}
        
        # Build descriptions
        desc_1 = f"${scenario_1['annual_income']:,.0f} income, ${scenario_1['monthly_debt']:,.0f} debt, ${scenario_1['down_payment']:,.0f} down payment"
        desc_2 = f"${scenario_2['annual_income']:,.0f} income, ${scenario_2['monthly_debt']:,.0f} debt, ${scenario_2['down_payment']:,.0f} down payment"
        
        # Calculate differences
        home_price_diff = abs(result_1['max_home_price'] - result_2['max_home_price'])
        monthly_diff = abs(result_1['estimated_monthly_payment'] - result_2['estimated_monthly_payment'])
        
        # Determine best option (higher max home price)
        best_option = "scenario_1" if result_1['max_home_price'] > result_2['max_home_price'] else "scenario_2"
        
        # Build recommendation
        if best_option == "scenario_1":
            recommendation = f"Scenario 1 allows you to afford ${home_price_diff:,.2f} more home with ${monthly_diff:,.2f} higher monthly payment"
        else:
            recommendation = f"Scenario 2 allows you to afford ${home_price_diff:,.2f} more home with ${monthly_diff:,.2f} higher monthly payment"
        
        # Return unified comparison format
        return {
            "request_type": "comparison",
            "comparison_type": "affordability",
            "scenarios": [
                {
                    "id": "scenario_1",
                    "description": desc_1,
                    "results": result_1
                },
                {
                    "id": "scenario_2",
                    "description": desc_2,
                    "results": result_2
                }
            ],
            "analysis": {
                "best_option": best_option,
                "key_differences": {
                    "max_home_price_difference": round(home_price_diff, 2),
                    "monthly_payment_difference": round(monthly_diff, 2)
                },
                "recommendation": recommendation
            }
        }
        
    except Exception as e:
        return {"error": f"Error comparing affordability: {str(e)}"}


# List of all comparison tools
COMPARISON_TOOLS = [compare_mortgage_scenarios, compare_affordability_scenarios]


def get_comparison_tools():
    """
    Get all available comparison tools.
    
    Returns:
        List of comparison tools
    """
    return COMPARISON_TOOLS


if __name__ == "__main__":
    # Test the comparison tools
    print("🧪 Testing Comparison Tools\n")
    
    print("=" * 60)
    print("TEST 1: Mortgage Rate Comparison (6% vs 7%)")
    print("=" * 60)
    result1 = compare_mortgage_scenarios.invoke({
        "scenario_1": {
            "loan_amount": 300000,
            "annual_interest_rate": 6.0,
            "loan_term_years": 30
        },
        "scenario_2": {
            "loan_amount": 300000,
            "annual_interest_rate": 7.0,
            "loan_term_years": 30
        }
    })
    print(result1)
    
    print("\n" + "=" * 60)
    print("TEST 2: Loan Term Comparison (15 vs 30 years)")
    print("=" * 60)
    result2 = compare_mortgage_scenarios.invoke({
        "scenario_1": {
            "loan_amount": 300000,
            "annual_interest_rate": 6.5,
            "loan_term_years": 30
        },
        "scenario_2": {
            "loan_amount": 300000,
            "annual_interest_rate": 6.5,
            "loan_term_years": 15
        }
    })
    print(result2)
    
    print("\n" + "=" * 60)
    print("TEST 3: Affordability Income Comparison ($80k vs $100k)")
    print("=" * 60)
    result3 = compare_affordability_scenarios.invoke({
        "scenario_1": {
            "annual_income": 80000,
            "monthly_debt": 500,
            "down_payment": 50000,
            "annual_interest_rate": 6.5,
            "loan_term_years": 30
        },
        "scenario_2": {
            "annual_income": 100000,
            "monthly_debt": 500,
            "down_payment": 50000,
            "annual_interest_rate": 6.5,
            "loan_term_years": 30
        }
    })
    print(result3)
