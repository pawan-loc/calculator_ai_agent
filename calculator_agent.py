#!/usr/bin/env python3
"""
Calculator Agent - Financial calculator agent that helps with mortgage and affordability calculations
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage


class CalculatorAgent:
    """
    Agent that helps users with financial calculations.
    Asks for necessary inputs and uses calculator tools.
    """
    
    def __init__(self, tools=None):
        """
        Initialize the calculator agent with LLM and optional tools.
        
        Args:
            tools: List of LangChain calculator tools to bind to the agent
        """
        load_dotenv()
        
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in .env file")
        
        self.llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0,
            api_key=api_key
        )
        
        # Bind tools if provided
        if tools:
            self.llm = self.llm.bind_tools(tools)
            self.has_tools = True
        else:
            self.has_tools = False
        
        self.system_prompt = """You are a helpful financial calculator assistant.

You have access to these calculator tools:
1. mortgage_calculator - Calculate monthly mortgage payments
   Required: loan_amount, annual_interest_rate, loan_term_years
   
2. affordability_calculator - Calculate how much home someone can afford
   Required: annual_income, monthly_debt, down_payment, annual_interest_rate, loan_term_years (optional, defaults to 30)

IMPORTANT: When the user provides information in their message, extract the numbers and call the appropriate tool directly.

Examples:
- "Calculate mortgage for $300,000 loan at 6.5% for 30 years" 
  → Call mortgage_calculator with loan_amount=300000, annual_interest_rate=6.5, loan_term_years=30

- "I make $80,000/year, have $500 monthly debt, $50,000 down payment, 6.5% rate"
  → Call affordability_calculator with those values

- "What's my monthly payment on a 400k home loan at 7%?"
  → Call mortgage_calculator (assume 30 years if not specified)

If ANY required information is missing or unclear, ask the user for it. Otherwise, call the tool immediately."""
    
    def calculate(self, user_input: str):
        """
        Process user input and perform calculations using bound tools.
        
        Args:
            user_input: The user's question or request
            
        Returns:
            Agent's response (may include tool calls)
        """
        messages = [
            SystemMessage(content=self.system_prompt),
            HumanMessage(content=user_input)
        ]
        
        response = self.llm.invoke(messages)
        
        print(f"🤖 Calculator Agent responding...")
        
        # Check if the agent made tool calls
        if hasattr(response, 'tool_calls') and response.tool_calls:
            print(f"🔧 Agent using {len(response.tool_calls)} calculator(s)")
        
        return response


def create_calculator_agent(tools=None):
    """
    Factory function to create a calculator agent.
    
    Args:
        tools: Optional list of calculator tools to bind to the agent
    
    Returns:
        CalculatorAgent instance
    """
    return CalculatorAgent(tools=tools)


if __name__ == "__main__":
    # Test the calculator agent
    from calculator_tools import get_calculator_tools
    
    tools = get_calculator_tools()
    agent = create_calculator_agent(tools=tools)
    
    test_inputs = [
        "I want to calculate my monthly mortgage payment for a $300,000 loan at 6.5% for 30 years",
        "How much home can I afford with $80,000 annual income, $500 monthly debt, and $50,000 down payment at 6.5%?"
    ]
    
    print("🧪 Testing Calculator Agent\n" + "=" * 60)
    
    for user_input in test_inputs:
        print(f"\n📝 User: {user_input}")
        response = agent.calculate(user_input)
        print(f"🤖 Response: {response.content if hasattr(response, 'content') else response}")
