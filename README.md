# 🎓 Smart College Assistant AI

An intelligent conversational college assistant powered by **LangChain Tool Calling Agent**.  
The agent automatically understands student queries and invokes the correct tool(s) — no manual selection needed.

---

## 📁 Project Structure

```
smart_college_assistant/
│
├── main.py                    # Entry point — interactive chat loop
├── run_tests.py               # Automated test runner (all test cases)
├── requirements.txt           # Python dependencies
├── .env.example               # API key template
│
├── config/
│   ├── __init__.py
│   └── settings.py            # MODEL_PROVIDER, model name, verbose flag
│
├── tools/
│   ├── __init__.py
│   └── college_tools.py       # All 6 @tool decorated tools
│
├── agent/
│   ├── __init__.py
│   ├── agent_builder.py       # LLM + Prompt + create_tool_calling_agent()
│   └── assistant.py           # CollegeAssistant class (chat history)
│
└── utils/
    ├── __init__.py
    └── ui.py                  # Terminal banner and formatting helpers
```

---
