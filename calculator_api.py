#!/usr/bin/env python3
"""
Calculator API - REST API for mortgage and affordability calculations
Uses the Calculator Agent and Tools workflow
Supports both single calculations and comparisons
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import uvicorn
import re

# Import the calculator workflow (agent + tools)
from calculators import run_calculator
# Import the comparison workflow (agent + tools)
from comparisons import run_comparison

app = FastAPI(
    title="Financial Calculator API",
    description="API for mortgage payment, home affordability calculations, and comparisons using AI Agent",
    version="2.0.0"
)


# Request Models
class CalculateRequest(BaseModel):
    """Request model for any calculation query"""
    query: str = Field(
        ..., 
        description="Natural language question about mortgage or affordability",
        examples=[
            "What's my monthly payment on a $300,000 loan at 6.5% for 30 years?",
            "I make $80,000 per year with $500 in monthly debts and $50,000 down payment. How much home can I afford at 6.5% interest?"
        ]
    )


# API Endpoints
@app.get("/")
def root():
    """Root endpoint with API information"""
    return {
        "message": "Financial Calculator API with AI Agent",
        "version": "1.0.0",
        "endpoints": {
            "calculate": "/api/calculate (Main endpoint - handles any query)",
            "docs": "/docs",
            "health": "/health"
        },
        "example_queries": [
            "What's my monthly payment on a $300,000 loan at 6.5%?",
            "I make $80k/year with $500 monthly debt and $50k down payment. How much home can I afford?",
            "Calculate mortgage for 400000 loan at 7% for 15 years",
            "Compare $300k loan at 6% vs 7% interest",
            "Compare 15-year vs 30-year mortgage for $250k",
            "Compare affordability: $80k vs $100k income"
        ]
    }


@app.post("/api/calculate")
def calculate(request: CalculateRequest):
    """
    Calculate or compare using natural language query.
    The agent will automatically determine if it's a calculation or comparison request.
    
    **Calculation Examples:**
    ```json
    {
        "query": "What's my monthly payment on a $300,000 loan at 6.5% for 30 years?"
    }
    ```
    
    **Comparison Examples:**
    ```json
    {
        "query": "Compare $300k loan at 6% vs 7% interest"
    }
    
    {
        "query": "Compare 15-year vs 30-year mortgage for $250k loan at 6.5%"
    }
    
    {
        "query": "Compare affordability: $80k vs $100k income with $500 debt and $50k down"
    }
    ```
    
    Returns structured JSON with calculation or comparison results.
    """
    try:
        # Detect if this is a comparison request
        comparison_keywords = [
            'compare', 'comparison', 'versus', 'vs', 'vs.', 
            'difference between', 'which is better', 'better than'
        ]
        
        query_lower = request.query.lower()
        is_comparison = any(keyword in query_lower for keyword in comparison_keywords)
        
        if is_comparison:
            # Route to comparison workflow
            result = run_comparison(request.query, silent=True)
        else:
            # Route to calculation workflow
            result = run_calculator(request.query, silent=True)
        
        # Return the structured result from the agent/tools
        return result
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error: {str(e)}")


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    print("🚀 Starting Financial Calculator API...")
    print("📖 API Documentation: http://localhost:8001/docs")
    print("🧮 Calculator Endpoint: POST http://localhost:8001/api/calculate")
    print("\n" + "=" * 60)
    print("Supports both calculations and comparisons!")
    print("=" * 60 + "\n")
    
    uvicorn.run(app, host="0.0.0.0", port=8001)
