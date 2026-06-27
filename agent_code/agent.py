# agent.py — Full LangChain Tool-Calling Agent using Groq
# ─────────────────────────────────────────────────────────
# This is the core agent setup used in the AI Masterclass demo.
# It connects an LLM (via Groq) to a set of tools and wraps
# everything in an AgentExecutor that runs the ReAct loop.
#
# Usage:
#   from agent import executor
#   result = executor.invoke({"input": "Your goal here"})
#   print(result["output"])

import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from tools import run_tests, read_file, write_file, search_web, query_logs, scale_pod

load_dotenv()  # loads GROQ_API_KEY from .env file

# ── 1. Initialize the LLM ──────────────────────────────────
# temperature=0 → deterministic output (important for teaching demos)
llm = ChatGroq(
    model="llama3-8b-8192",
    temperature=0,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

# ── 2. Register all tools ──────────────────────────────────
# The agent will automatically choose which tool to call based
# on the tool's docstring — that's how LLM tool-calling works.
tools = [run_tests, read_file, write_file, search_web, query_logs, scale_pod]

# ── 3. System prompt ───────────────────────────────────────
# This tells the agent its persona, how to think, and what format to use.
prompt = ChatPromptTemplate.from_messages([
    ("system", """You are an expert AI assistant for software engineers.

When given a goal:
1. Think step by step BEFORE taking any action
2. Use the available tools to gather information first
3. Apply changes only after you understand the full picture
4. Verify your changes work (re-run tests, check outputs)
5. Report clearly what you did, what you found, and why

Always prefer understanding the full context before making changes.
If a tool returns an error, read it carefully and adjust your approach."""),
    ("human", "{input}"),
    # agent_scratchpad is where the ReAct trace (thought/action/observation) is stored
    ("placeholder", "{agent_scratchpad}"),
])

# ── 4. Create the agent ────────────────────────────────────
# create_tool_calling_agent binds the LLM, tools, and prompt together
agent = create_tool_calling_agent(llm, tools, prompt)

# ── 5. Wrap in AgentExecutor ───────────────────────────────
# AgentExecutor runs the Think → Act → Observe loop automatically
executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,       # prints every reasoning step to console
    max_iterations=15,  # safety limit — prevents infinite loops
    handle_parsing_errors=True  # gracefully handles LLM output issues
)
