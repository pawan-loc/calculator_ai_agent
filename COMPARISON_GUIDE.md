# 🔍 Comparison Feature Documentation

## Overview

The Financial Calculator API now supports **intelligent comparisons** in addition to single calculations. The AI agent automatically detects comparison requests and routes them appropriately.

## 🎯 Features

### Comparison Types Supported:

1. **Mortgage Rate Comparison** - Compare different interest rates
2. **Loan Term Comparison** - Compare 15-year vs 30-year mortgages
3. **Affordability Income Comparison** - Compare different income levels
4. **Down Payment Comparison** - Compare different down payment amounts
5. **Mixed Comparisons** - Any combination of the above

## 🚀 Usage

### Single Endpoint for Everything

The API uses the same `/api/calculate` endpoint for both calculations and comparisons. The agent automatically detects your intent!

### Example Queries

#### Mortgage Rate Comparison
```bash
curl -X POST "http://localhost:8001/api/calculate" \
  -H "Content-Type: application/json" \
  -d '{"query": "Compare $300,000 loan at 6% vs 7% interest for 30 years"}'
```

#### Loan Term Comparison
```bash
curl -X POST "http://localhost:8001/api/calculate" \
  -H "Content-Type: application/json" \
  -d '{"query": "Compare 15-year vs 30-year mortgage for $250,000 loan at 6.5%"}'
```

#### Affordability Income Comparison
```bash
curl -X POST "http://localhost:8001/api/calculate" \
  -H "Content-Type: application/json" \
  -d '{"query": "Compare affordability with $80k vs $100k income, $500 debt, $50k down at 6.5%"}'
```

## 📊 Response Format

All comparisons return a **unified response structure**:

```json
{
  "request_type": "comparison",
  "comparison_type": "mortgage",
  "scenarios": [
    {
      "id": "scenario_1",
      "description": "$300,000 loan at 6.0% for 30 years",
      "results": {
        "monthly_payment": 1798.65,
        "total_payment": 647514.57,
        "total_interest": 347514.57,
        "loan_amount": 300000.0,
        "interest_rate": 6.0,
        "loan_term_years": 30
      }
    },
    {
      "id": "scenario_2",
      "description": "$300,000 loan at 7.0% for 30 years",
      "results": {
        "monthly_payment": 1995.91,
        "total_payment": 718526.69,
        "total_interest": 418526.69,
        "loan_amount": 300000.0,
        "interest_rate": 7.0,
        "loan_term_years": 30
      }
    }
  ],
  "analysis": {
    "best_option": "scenario_1",
    "key_differences": {
      "monthly_payment_difference": 197.26,
      "total_payment_difference": 71012.12,
      "total_interest_difference": 71012.12
    },
    "recommendation": "Scenario 1 saves you $197.26 per month and $71,012.12 total over the loan term"
  }
}
```

## 🎨 Natural Language Examples

The agent understands various ways to ask for comparisons:

- "Compare $300k loan at 6% vs 7%"
- "What's the difference between 15 and 30 year mortgages?"
- "Compare affordability: $80k versus $100k income"
- "Which is better: 6% or 7% interest rate?"
- "Show me comparison of $40k vs $80k down payment"

## 🏗️ Architecture

```
User Query → API Endpoint → Routing Logic
                                ↓
                    ┌───────────────────────┐
                    ↓                       ↓
          Calculator Agent          Comparison Agent
                    ↓                       ↓
          Calculator Tools          Comparison Tools
                    ↓                       ↓
          Single Result            Unified Comparison
```

### How It Works:

1. **Detection**: API checks for comparison keywords (compare, vs, versus, etc.)
2. **Routing**: Routes to appropriate workflow (calculation or comparison)
3. **Processing**: Agent extracts parameters for all scenarios
4. **Calculation**: Uses existing calculators for each scenario
5. **Analysis**: Compares results and generates recommendations
6. **Response**: Returns unified JSON structure

## 📂 New Files

- `comparison_tools.py` - Comparison tools that use existing calculators
- `comparison_agent.py` - AI agent for handling comparison requests
- `comparisons.py` - LangGraph workflow for comparisons
- Updated `calculator_api.py` - Routing logic

## 🧪 Testing

### Test Comparison Tools
```bash
python comparison_tools.py
```

### Test Interactive Comparison
```bash
python comparisons.py
```

### Test API
```bash
# Start server
python calculator_api.py

# Test calculation
curl -X POST "http://localhost:8001/api/calculate" \
  -H "Content-Type: application/json" \
  -d '{"query": "Calculate mortgage for $300k at 6.5%"}'

# Test comparison
curl -X POST "http://localhost:8001/api/calculate" \
  -H "Content-Type: application/json" \
  -d '{"query": "Compare $300k loan at 6% vs 7%"}'
```

## 💡 Use Cases

1. **Rate Shopping**: Compare different interest rate offers from lenders
2. **Term Decision**: Decide between 15-year and 30-year mortgages
3. **Income Planning**: See how salary changes affect home affordability
4. **Down Payment Strategy**: Compare saving more vs buying sooner
5. **Scenario Planning**: Evaluate multiple financial scenarios side-by-side

## 🔑 Key Benefits

- ✅ **Single Endpoint**: No need for separate comparison endpoint
- ✅ **Unified Format**: Consistent response structure for all comparisons
- ✅ **Natural Language**: Ask questions naturally, the AI understands
- ✅ **Smart Analysis**: Automatic recommendation based on results
- ✅ **Flexible**: Compare any financial scenarios you can imagine

## 🎯 Example Scenarios

### Scenario 1: First-Time Buyer
"I'm deciding between a 15-year and 30-year mortgage for a $350k home. Compare them at 6.5% interest."

### Scenario 2: Rate Shopping
"I got two mortgage offers: 6.25% and 6.75% on a $400k loan for 30 years. Which is better?"

### Scenario 3: Income Growth
"I currently make $75k but expect to make $95k next year. Compare my affordability with $500 monthly debt and $60k down payment."

### Scenario 4: Down Payment Decision
"Should I buy now with $30k down or wait until I save $60k? Compare for a $300k home at 7% interest."

---

Built with ❤️ using LangGraph, FastAPI, and OpenAI
