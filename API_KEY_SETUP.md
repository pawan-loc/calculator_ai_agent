# ⚠️ API Key Required

## The API returned a 401 error because no valid OpenAI API key was provided.

### To fix this:

1. **Get your OpenAI API key**:
   - Go to: https://platform.openai.com/api-keys
   - Log in to your OpenAI account
   - Click "Create new secret key"
   - Copy the key (starts with `sk-proj-...`)

2. **Add your API key to the `.env` file**:
   ```bash
   # Edit the .env file
   nano .env
   
   # Replace the placeholder with your actual key:
   OPENAI_API_KEY=sk-proj-your-actual-key-here
   ```

3. **Test the API again**:
   ```bash
   # Start the server
   cd /Users/pawan/pawan/dev/python/calculator_ai_agent
   source venv/bin/activate
   python calculator_api.py
   
   # Test with curl
   curl -X POST "http://localhost:8001/api/calculate" \
     -H "Content-Type: application/json" \
     -d '{"query": "What is my monthly payment on a $300,000 loan at 6.5% for 30 years?"}'
   ```

### Alternative: Test without AI (Calculator Tools Only)
```bash
# Test the raw calculator functions (no AI needed)
python calculator_tools.py
```

### Note:
- The OpenAI API requires a valid API key and may have usage costs
- You can test the calculator logic without the AI agent using `calculator_tools.py`
- The `.env` file is in `.gitignore` so your API key won't be committed to git