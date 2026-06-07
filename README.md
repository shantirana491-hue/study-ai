# AI Study Assistant 📚

A creative and innovative AI-powered study assistant that explains concepts in multiple ways to help students understand better.

## Features

✨ **Multiple Explanation Styles** - Get concepts explained in different ways
📖 **Real-World Examples** - Learn through practical analogies and examples  
🎯 **Adaptive Learning** - AI adjusts explanations based on your understanding
💡 **Interactive Chat** - Conversational interface for seamless learning
🔄 **Concept Connections** - Links new ideas to prior knowledge
📝 **Summary & Practice** - Key points summarized with practice questions

## Requirements

- Python 3.8+
- OpenAI API Key

## Setup Instructions

### 1. Clone/Setup Project
```bash
cd "c:\Users\aakas\study assistant"
```

### 2. Create Virtual Environment (Recommended)
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up OpenAI API Key

#### Option A: Using .env file (Recommended)
1. Copy `.env.example` to `.env`:
```bash
copy .env.example .env
```

2. Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)

3. Edit `.env` and add your key:
```
OPENAI_API_KEY=sk-xxxxxxxxxx...
```

#### Option B: Set Environment Variable Directly
**Windows (PowerShell):**
```powershell
$env:OPENAI_API_KEY="sk-xxxxxxxxxx..."
```

**Windows (Command Prompt):**
```cmd
set OPENAI_API_KEY=sk-xxxxxxxxxx...
```

**Mac/Linux:**
```bash
export OPENAI_API_KEY="sk-xxxxxxxxxx..."
```

### 5. Run the Application
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## How to Use

1. **Type Your Question** - Ask any concept you want to understand
2. **Get Creative Explanations** - AI provides innovative explanations with examples
3. **Adjust Creativity Level** - Use the slider in settings to control response style
4. **Choose Model** - Switch between GPT-4 and GPT-3.5-turbo in settings
5. **Continue Conversation** - Ask follow-up questions for deeper understanding

## Usage Examples

- "Explain photosynthesis in simple terms with an analogy"
- "What is machine learning? Explain it like I'm 10"
- "Explain quantum entanglement using a real-world example"
- "Teach me calculus derivatives step by step"
- "Compare and contrast DNA and RNA"

## Settings

### Model Selection
- **GPT-4**: More advanced, better understanding (recommended)
- **GPT-3.5-turbo**: Faster, cost-effective

### Creativity Level
- **0.0 (Factual)**: More precise, factual explanations
- **0.7 (Balanced)**: Default, good mix of creativity and accuracy
- **1.0 (Creative)**: Most creative, unique perspectives

## Cost Considerations

- This uses OpenAI's paid API
- GPT-3.5-turbo: ~$0.50 per 1 million tokens
- GPT-4: ~$3.00 per 1 million tokens
- Monitor your usage at [OpenAI Usage Dashboard](https://platform.openai.com/account/usage/overview)

## Troubleshooting

### "Error: API key not found"
- Make sure `.env` file exists with `OPENAI_API_KEY` set
- Verify the API key is correct and not expired
- Check key is active on OpenAI platform

### "Connection Error"
- Verify internet connection
- Check OpenAI API status at [status.openai.com](https://status.openai.com)

### "Rate Limited"
- You've hit the API rate limit
- Wait a moment and try again
- Upgrade your OpenAI plan if frequently rate limited

## Tips for Better Learning

1. **Ask Follow-Up Questions** - Deepen your understanding
2. **Request Different Explanations** - "Explain this another way"
3. **Ask for Examples** - "Give me a real-world example"
4. **Test Your Knowledge** - "Give me a practice question"
5. **Make Connections** - "How does this relate to [other topic]?"

## Project Structure

```
study assistant/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment template
├── .env                  # Your API key (don't commit!)
└── README.md            # This file
```

## Security

⚠️ **Important**: Never commit your `.env` file with API keys to version control!
- Add `.env` to `.gitignore`
- Keep API keys private and secure
- Regenerate keys if accidentally exposed

## Support

For issues with:
- **OpenAI API**: Visit [OpenAI Docs](https://platform.openai.com/docs)
- **Streamlit**: Visit [Streamlit Docs](https://docs.streamlit.io)
- **This Project**: Check code comments or create an issue

## License

This project is for educational purposes.

---

**Happy Learning! 🎓**
