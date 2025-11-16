# Quick Start Guide

## Setup (One-time)

### 1. Activate Virtual Environment
```bash
cd /Users/pawan/pawan/dev/python/calculator_ai_agent
source venv/bin/activate
```

### 2. Configure API Key
Edit the `.env` file and add your OpenAI API key:
```bash
OPENAI_API_KEY=sk-proj-your-actual-key-here
```

## Running the API

### Start the Server
```bash
python calculator_api.py
```

The API will start at: `http://localhost:8000`

### Test the API

#### Option 1: Open in Browser
Visit: `http://localhost:8000/docs`

#### Option 2: Use cURL
```bash
# Mortgage Calculator
curl -X POST "http://localhost:8000/api/calculate" \
  -H "Content-Type: application/json" \
  -d '{"query": "Calculate mortgage for $300,000 loan at 6.5% for 30 years"}'

# Affordability Calculator
curl -X POST "http://localhost:8000/api/calculate" \
  -H "Content-Type: application/json" \
  -d '{"query": "I make $80,000 per year with $500 monthly debt and $50,000 down payment at 6.5%"}'
```

## Interactive Mode (Terminal)

Run the calculator directly in your terminal:
```bash
python calculators.py
```

## Testing Individual Components

### Test Calculator Tools
```bash
python calculator_tools.py
```

### Test Calculator Agent
```bash
python calculator_agent.py
```

## Deactivate Virtual Environment
```bash
deactivate
```

## Quick Example Queries

Try these natural language queries:
- "What's my monthly payment on a $400k loan at 7%?"
- "Calculate mortgage for 250000 at 6 percent"
- "I earn 90k annually with 600 monthly debts and 60k down payment"
- "How much house can I afford making $100,000/year?"

## Project Structure
```
calculator_ai_agent/
├── calculator_api.py       # FastAPI REST API
├── calculator_agent.py     # AI agent (GPT-4o-mini)
├── calculator_tools.py     # Calculator tools
├── calculators.py          # LangGraph workflow
├── requirements.txt        # Dependencies
├── .env                    # API keys (not in git)
├── .env.example           # Example env file
└── README.md              # Full documentation
```

## Troubleshooting

### "Module not found" error
Make sure virtual environment is activated:
```bash
source venv/bin/activate
```

### API Key error
Check that `.env` file exists and contains valid OpenAI API key

### Port already in use
Change port in `calculator_api.py`:
```python
uvicorn.run(app, host="0.0.0.0", port=8001)  # Change to 8001 or any other port
```
