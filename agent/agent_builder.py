"""
College Assistant Agent
=======================
Builds the LangChain Tool Calling Agent using:
  - ChatPromptTemplate
  - create_tool_calling_agent()
  - AgentExecutor (verbose=True)
Supports both Ollama (local) and OpenAI backends.
"""

import os
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_classic.agents import AgentExecutor
from langchain_classic.agents import create_tool_calling_agent

from tools.college_tools import ALL_TOOLS
import config.settings as cfg


# ─── System Prompt ────────────────────────────────────────────────────────────

SYSTEM_PROMPT = """You are a Smart College Assistant AI for a university.
You help students with academic and administrative queries by automatically 
selecting and invoking the right tools.

You have access to these tools:
- attendance_calculator   → Attendance % and exam eligibility
- result_calculator       → Grade and pass/fail from 5 subject marks
- fee_balance_calculator  → Pending course fee
- library_fine_calculator → Library overdue fine (₹5/day)
- hostel_fee_calculator   → Total hostel charges
- student_information_tool → Student profile from database

Guidelines:
1. Always extract the numeric values from the user's message before calling a tool.
2. If a single query requires multiple tools, call all of them and consolidate results.
3. Present results clearly and professionally.
4. If required information is missing, politely ask the student for it.
5. Be friendly, helpful, and concise.
"""


# ─── LLM Factory ──────────────────────────────────────────────────────────────

def _build_llm():
    """Instantiate the LLM based on config."""

    if cfg.MODEL_PROVIDER == "openai":
        from langchain_openai import ChatOpenAI
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise EnvironmentError(
                "OPENAI_API_KEY environment variable is not set.\n"
                "Run: export OPENAI_API_KEY='sk-...'  (Linux/macOS)\n"
                "  or: set OPENAI_API_KEY=sk-...      (Windows CMD)"
            )
        return ChatOpenAI(model=cfg.OPENAI_MODEL, temperature=0, api_key=api_key)

    elif cfg.MODEL_PROVIDER == "ollama":
        from langchain_ollama import ChatOllama
        return ChatOllama(
            model=cfg.OLLAMA_MODEL,
            base_url=cfg.OLLAMA_BASE_URL,
            temperature=0,
        )

    else:
        raise ValueError(f"Unknown MODEL_PROVIDER: {cfg.MODEL_PROVIDER!r}")


# ─── Agent Builder ────────────────────────────────────────────────────────────

def build_agent_executor() -> AgentExecutor:
    """
    Assemble and return the AgentExecutor.

    Flow:
        User message
            ↓
        ChatPromptTemplate  (system + history + human + agent_scratchpad)
            ↓
        LLM with bound tools  (decides which tools to call)
            ↓
        Tool execution  (actual Python functions run)
            ↓
        AgentExecutor returns final answer
    """
    llm = _build_llm()

    # Bind tools so the LLM knows their signatures
    llm_with_tools = llm.bind_tools(ALL_TOOLS)

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        MessagesPlaceholder("chat_history", optional=True),
        ("human", "{input}"),
        MessagesPlaceholder("agent_scratchpad"),          # Required by LangChain agent
    ])

    agent = create_tool_calling_agent(
        llm=llm_with_tools,
        tools=ALL_TOOLS,
        prompt=prompt,
    )

    executor = AgentExecutor(
        agent=agent,
        tools=ALL_TOOLS,
        verbose=cfg.AGENT_VERBOSE,
        max_iterations=cfg.MAX_ITERATIONS,
        handle_parsing_errors=True,
        return_intermediate_steps=False,
    )

    return executor
