# Financial Calculator API

AI-powered REST API for mortgage payment and home affordability calculations using LangGraph agents.

## 🚀 Features

- **AI-Powered Agent**: Uses OpenAI GPT-4o-mini to understand natural language queries
- **Two Calculators**:
  - **Mortgage Calculator**: Calculate monthly payments, total costs, and interest
  - **Affordability Calculator**: Determine how much home you can afford
- **REST API**: FastAPI with automatic OpenAPI documentation
- **Smart Parameter Extraction**: Agent extracts values from natural language

## 📋 Prerequisites

- Python 3.8+
- OpenAI API key

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/pawan-loc/calculator_ai_agent.git
cd calculator_ai_agent
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate  # On Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```bash
OPENAI_API_KEY=your-openai-api-key-here
```

Get your OpenAI API key from: https://platform.openai.com/api-keys

## 🚀 Usage

### Start the API Server

```bash
python calculator_api.py
```

The API will be available at: `http://localhost:8000`

### Interactive Documentation

Open your browser: `http://localhost:8000/docs`

## 📡 API Endpoints

### 1. Calculate (Main Endpoint)

**POST** `/api/calculate`

Send natural language queries about mortgage or affordability calculations.

**Request Body:**
```json
{
  "query": "What's my monthly payment on a $300,000 loan at 6.5% for 30 years?"
}
```

**Response (Mortgage):**
```json
{
  "calculation_type": "mortgage",
  "monthly_payment": 1896.20,
  "total_payment": 682633.47,
  "total_interest": 382633.47,
  "loan_amount": 300000,
  "interest_rate": 6.5,
  "loan_term_years": 30
}
```

**Request Body (Affordability):**
```json
{
  "query": "I make $80,000 per year with $500 in monthly debts and $50,000 down payment. How much home can I afford at 6.5% interest?"
}
```

**Response (Affordability):**
```json
{
  "calculation_type": "affordability",
  "max_home_price": 316789.45,
  "max_loan_amount": 266789.45,
  "down_payment": 50000,
  "estimated_monthly_payment": 1400.00,
  "annual_income": 80000,
  "monthly_income": 6666.67,
  "monthly_debt": 500,
  "debt_to_income_ratio": 28.5,
  "interest_rate": 6.5,
  "loan_term_years": 30
}
```

### 2. Health Check

**GET** `/health`

Returns server status.

## 🧪 Testing with cURL

### Mortgage Calculator
```bash
curl -X POST "http://localhost:8000/api/calculate" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "Calculate mortgage for $300,000 loan at 6.5% for 30 years"
  }'
```

### Affordability Calculator
```bash
curl -X POST "http://localhost:8000/api/calculate" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "I make $80,000 per year with $500 monthly debt and $50,000 down payment at 6.5% rate"
  }'
```

## 💡 Example Queries

The AI agent understands natural language. Try these:

- "What's my monthly payment on a $400k home loan at 7%?"
- "Calculate mortgage for 250000 dollars at 6 percent interest"
- "I earn 90k annually with 600 in monthly debts, 60k down payment, 6.5% interest rate"
- "How much house can I afford making $100,000/year?"

## 🏗️ Architecture

### Single Calculation Flow
```
User Query (Natural Language)
    ↓
Keyword Detection (API Layer)
    ↓
Calculator Agent (GPT-4o-mini)
    ↓
Extracts parameters & selects tool
    ↓
Mortgage Calculator OR Affordability Calculator
    ↓
Structured JSON Response
```

### Comparison Flow
```
User Query with Comparison Keywords ("compare", "vs", etc.)
    ↓
Keyword Detection (API Layer)
    ↓
Comparison Agent (GPT-4o-mini)
    ↓
Extracts parameters for BOTH scenarios
    ↓
Comparison Tool (Mortgage OR Affordability)
    ↓
Runs both calculations & generates analysis
    ↓
Structured Comparison JSON Response
  - Scenario 1 results
  - Scenario 2 results
  - Analysis (best option, differences, recommendation)
```

## 📂 Project Structure

```
calculator_ai_agent/
├── calculator_api.py       # FastAPI application
├── calculator_agent.py     # AI agent with LLM
├── calculator_tools.py     # Calculator tools (mortgage & affordability)
├── calculators.py          # LangGraph workflow
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (API keys)
├── .env.example           # Example environment file
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## 🔧 Development

### Run Interactive Mode

Test the calculator agent in terminal:

```bash
python calculators.py
```

### Test Calculator Tools

```bash
python calculator_tools.py
```

### Test Agent

```bash
python calculator_agent.py
```

## 🛡️ Security Notes

- Never commit your `.env` file
- Keep your OpenAI API key secure
- Use environment variables for sensitive data

## 📝 License

MIT License - feel free to use this project for personal or commercial purposes.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

Built with ❤️ using LangGraph, FastAPI, and OpenAI
