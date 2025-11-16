#!/usr/bin/env python3
"""
Calculator API - REST API for mortgage and affordability calculations
Uses the Calculator Agent and Tools workflow
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import uvicorn

# Import the calculator workflow (agent + tools)
from calculators import run_calculator

app = FastAPI(
    title="Financial Calculator API",
    description="API for mortgage payment and home affordability calculations using AI Agent",
    version="1.0.0"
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
            "Calculate mortgage for 400000 loan at 7% for 15 years"
        ]
    }


@app.post("/api/calculate")
def calculate(request: CalculateRequest):
    """
    Calculate using natural language query.
    The agent will determine what calculation to perform and extract parameters.
    
    Example requests:
    ```json
    {
        "query": "What's my monthly payment on a $300,000 loan at 6.5% for 30 years?"
    }
    
    {
        "query": "I make $80,000 per year with $500 in monthly debts. I have $50,000 for down payment. Interest rates are 6.5%. How much home can I afford?"
    }
    ```
    
    Returns structured JSON with calculation results.
    """
    try:
        # Pass to calculator workflow - agent decides which tool to use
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
    print("📖 API Documentation: http://localhost:8000/docs")
    print("🧮 Calculator Endpoint: POST http://localhost:8000/api/calculate")
    print("\n" + "=" * 60)
    
    uvicorn.run(app, host="0.0.0.0", port=8001)
