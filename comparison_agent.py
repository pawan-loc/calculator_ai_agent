#!/usr/bin/env python3
"""
Comparison Agent - AI agent that handles comparison requests
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage


class ComparisonAgent:
    """
    Agent that helps users compare different financial scenarios.
    Detects comparison intent and extracts parameters for both scenarios.
    """
    
    def __init__(self, tools=None):
        """
        Initialize the comparison agent with LLM and optional tools.
        
        Args:
            tools: List of LangChain comparison tools to bind to the agent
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
        
        self.system_prompt = """You are a helpful financial comparison assistant.

You have access to these comparison tools:
1. compare_mortgage_scenarios - Compare two mortgage scenarios
   Required for each scenario: loan_amount, annual_interest_rate, loan_term_years
   
2. compare_affordability_scenarios - Compare two affordability scenarios
   Required for each scenario: annual_income, monthly_debt, down_payment, annual_interest_rate, loan_term_years

IMPORTANT: Extract parameters for BOTH scenarios from the user's query and call the appropriate tool.

Examples:
- "Compare $300k loan at 6% vs 7% interest for 30 years"
  → Call compare_mortgage_scenarios with both scenarios
  
- "Compare 15-year vs 30-year mortgage for $250k loan at 6.5%"
  → Call compare_mortgage_scenarios with loan_term_years=15 and loan_term_years=30
  
- "Compare affordability with $80k vs $100k income, $500 debt, $50k down at 6.5%"
  → Call compare_affordability_scenarios with both income scenarios

If ANY required information is missing, ask the user for it. Otherwise, call the tool immediately with both scenarios."""
    
    def compare(self, user_input: str):
        """
        Process user input and perform comparisons using bound tools.
        
        Args:
            user_input: The user's comparison request
            
        Returns:
            Agent's response (may include tool calls)
        """
        messages = [
            SystemMessage(content=self.system_prompt),
            HumanMessage(content=user_input)
        ]
        
        response = self.llm.invoke(messages)
        
        print(f"🤖 Comparison Agent responding...")
        
        # Check if the agent made tool calls
        if hasattr(response, 'tool_calls') and response.tool_calls:
            print(f"🔧 Agent using comparison tool(s)")
        
        return response


def create_comparison_agent(tools=None):
    """
    Factory function to create a comparison agent.
    
    Args:
        tools: Optional list of comparison tools to bind to the agent
    
    Returns:
        ComparisonAgent instance
    """
    return ComparisonAgent(tools=tools)


if __name__ == "__main__":
    # Test the comparison agent
    from comparison_tools import get_comparison_tools
    
    tools = get_comparison_tools()
    agent = create_comparison_agent(tools=tools)
    
    test_inputs = [
        "Compare $300,000 loan at 6% vs 7% interest for 30 years",
        "Compare 15-year vs 30-year mortgage for $250,000 loan at 6.5%"
    ]
    
    print("🧪 Testing Comparison Agent\n" + "=" * 60)
    
    for user_input in test_inputs:
        print(f"\n📝 User: {user_input}")
        response = agent.compare(user_input)
        print(f"🤖 Response: {response.content if hasattr(response, 'content') else response}")
