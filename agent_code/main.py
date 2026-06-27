# main.py — Run the AI agent with different goals per role
# ──────────────────────────────────────────────────────────
# This is the entry point. Change the `goal` variable at the
# bottom to switch between different domain demonstrations.
#
# Run: python main.py

from agent import executor


# ══════════════════════════════════════════════════════════
# GOAL DEFINITIONS — one per role
# ══════════════════════════════════════════════════════════

# 🐍 Python Developer — Auto-fix failing tests
GOAL_PYTHON_DEV = """
Run the test suite in tests/test_api.py.
Read each failing test carefully, understand the root cause in the source code.
Fix the issues in src/api.py without breaking any currently passing tests.
Re-run the tests to verify all pass.
Finally, write a short summary of what you found and fixed.
"""

# ⚙️ DevOps Engineer — Incident response
GOAL_DEVOPS = """
ALERT: The service 'svc-auth' is showing 98% CPU usage.
1. Query the last 200 log lines for svc-auth
2. Identify the root cause of the CPU spike
3. Scale the pod to 4 replicas if needed to stabilise the service
4. Read the source file of the affected function and suggest a code fix
5. Write a 5-sentence incident report covering: timeline, root cause, remediation, prevention
"""

# 🔌 Embedded Engineer — Sensor init from datasheet
GOAL_EMBEDDED = """
I need to initialise a BME280 sensor over SPI on an STM32.
1. Read the datasheet at docs/BME280_datasheet.pdf
2. Extract the SPI mode, register addresses, and initialization sequence
3. Search for any known errata or issues with BME280 SPI initialization
4. Generate a complete C init function: bme280_init() with all register writes
5. Save the code to output/bme280_init.c and explain any errata workarounds applied
"""

# 📊 Data Analyst — Revenue drop investigation
GOAL_DATA_ANALYST = """
Our Q3 revenue dropped compared to Q2. Find out why.
1. Read data/sales_q2.csv and data/sales_q3.csv
2. Compare revenue by region and by product SKU
3. Identify the region and product with the biggest percentage drop
4. Search the web for any external events (supply chain, economic) that may explain it
5. Write an executive summary (max 200 words) with 3 actionable recommendations for Q4
Save the report to output/Q3_revenue_analysis.md
"""

# 🖥️ Backend Developer — Generate CRUD API
GOAL_BACKEND_DEV = """
Generate a complete FastAPI User management CRUD API.
The User entity should have: id (UUID), name, email, created_at, updated_at, is_active.
1. Create Pydantic models in models/user.py (UserBase, UserCreate, UserResponse, UserUpdate)
2. Create CRUD routes in routers/users.py (GET list, GET by id, POST create, PUT update, DELETE)
3. Add proper HTTP error handling (404 for not found, 422 for validation errors)
4. Write a test file tests/test_users.py with at least 10 test cases
5. Run the tests and fix any failures
6. Generate an OpenAPI-compatible description of all endpoints
"""

# 📧 General — Email triage agent
GOAL_GENERAL = """
I have a folder of unread emails in data/emails/.
1. Read all .txt files in that folder
2. Classify each email as: Urgent / Normal / FYI / Spam
3. For Urgent emails, draft a reply
4. Generate a summary table: filename | subject | classification | action needed
Save the summary to output/email_triage.md
"""


# ══════════════════════════════════════════════════════════
# ▶ PICK YOUR GOAL AND RUN
# ══════════════════════════════════════════════════════════

# Change this to any goal above to switch the demo:
SELECTED_GOAL = GOAL_PYTHON_DEV

if __name__ == "__main__":
    print("\n" + "═" * 60)
    print("  🤖 AI MASTERCLASS — AGENT DEMO")
    print("═" * 60)
    print(f"\n📋 Goal:\n{SELECTED_GOAL.strip()}\n")
    print("─" * 60)
    print("⚡ Agent starting... (verbose=True shows all reasoning steps)\n")

    result = executor.invoke({"input": SELECTED_GOAL})

    print("\n" + "═" * 60)
    print("  ✅ AGENT FINAL ANSWER")
    print("═" * 60)
    print(result["output"])
    print("═" * 60 + "\n")
