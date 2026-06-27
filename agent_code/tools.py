# tools.py — All tools the AI agent can call
# ───────────────────────────────────────────
# Each function decorated with @tool becomes a "superpower" for the agent.
# The LLM reads the docstring to decide WHEN and HOW to call the tool.
#
# Key rule: write clear, specific docstrings — the LLM uses them as instructions.

import subprocess
import os
from langchain.tools import tool


# ══════════════════════════════════════════════════════════
# PYTHON DEVELOPER TOOLS
# ══════════════════════════════════════════════════════════

@tool
def run_tests(test_file: str) -> str:
    """
    Run pytest on the given test file and return the full output.
    Use this to check which tests are passing or failing.
    Returns stdout + stderr including tracebacks and error messages.
    Example: run_tests('tests/test_api.py')
    """
    result = subprocess.run(
        ["pytest", test_file, "-v", "--tb=short"],
        capture_output=True,
        text=True
    )
    return result.stdout + result.stderr


@tool
def read_file(filepath: str) -> str:
    """
    Read any file from the filesystem and return its full contents as a string.
    Use this to inspect source code, config files, logs, CSV data, or any text file.
    Example: read_file('src/api.py') or read_file('data/sales.csv')
    """
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"ERROR: File not found: {filepath}"
    except Exception as e:
        return f"ERROR reading file: {str(e)}"


@tool
def write_file(filepath: str, content: str) -> str:
    """
    Write content to a file. Creates the file if it does not exist.
    Use this to apply code fixes, generate new files, or save reports.
    Returns a confirmation message with the number of characters written.
    Example: write_file('src/api.py', '...fixed code...')
    """
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True) if os.path.dirname(filepath) else None
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        return f"✓ Successfully written {len(content)} characters to {filepath}"
    except Exception as e:
        return f"ERROR writing file: {str(e)}"


@tool
def search_web(query: str) -> str:
    """
    Search the web for documentation, error solutions, best practices, or news.
    Use this when you need external information not available in local files.
    Example: search_web('BME280 SPI CPOL errata fix')
    """
    try:
        from langchain_community.tools import DuckDuckGoSearchRun
        return DuckDuckGoSearchRun().run(query)
    except ImportError:
        return "ERROR: Install duckduckgo-search → pip install duckduckgo-search"
    except Exception as e:
        return f"Search failed: {str(e)}"


# ══════════════════════════════════════════════════════════
# DEVOPS TOOLS
# ══════════════════════════════════════════════════════════

@tool
def query_logs(service: str, last_n_lines: int = 100) -> str:
    """
    Fetch the last N log lines for a given Linux service using journalctl.
    Use this to investigate incidents, find errors, or trace CPU/memory issues.
    Example: query_logs('svc-auth', last_n_lines=500)
    """
    try:
        result = subprocess.run(
            ["journalctl", "-u", service, "-n", str(last_n_lines), "--no-pager"],
            capture_output=True, text=True
        )
        return result.stdout or f"No logs found for service: {service}"
    except FileNotFoundError:
        # journalctl not available — return mock for demo purposes
        return f"[DEMO MODE] Mock logs for {service}:\n2024-01-15 02:14:33 ERROR token_refresh() — 429 Too Many Requests\n2024-01-15 02:14:33 WARNING Retrying immediately (no backoff configured)\n2024-01-15 02:14:34 ERROR Memory usage: 847MB (+80MB/min)"


@tool
def scale_pod(service: str, replicas: int) -> str:
    """
    Scale a Kubernetes deployment to the given number of replicas.
    Use this during incident response when a service needs more capacity.
    Example: scale_pod('svc-auth', 4)
    """
    try:
        result = subprocess.run(
            ["kubectl", "scale", "deployment", service, f"--replicas={replicas}"],
            capture_output=True, text=True
        )
        return result.stdout or f"Scaled {service} to {replicas} replicas"
    except FileNotFoundError:
        # kubectl not available — return mock for demo purposes
        return f"[DEMO MODE] ✓ Scaled {service} from 2 → {replicas} replicas. CPU stabilising..."


@tool
def create_jira_ticket(title: str, description: str, priority: str = "High") -> str:
    """
    Create a Jira incident ticket with the given title, description, and priority.
    Use this during incident response to document what happened and why.
    Priority options: Low, Medium, High, Critical
    Example: create_jira_ticket('CPU spike on svc-auth', 'Root cause: ...', 'Critical')
    """
    # In production: replace with real Jira API call using atlassian-python-api
    ticket_id = f"INC-{hash(title) % 9000 + 1000}"
    return f"✓ Ticket {ticket_id} created — Priority: {priority}\nTitle: {title}"


@tool
def send_slack_alert(channel: str, message: str) -> str:
    """
    Send an alert message to a Slack channel.
    Use this to notify the team about incidents or completed tasks.
    Example: send_slack_alert('#on-call', 'CPU spike resolved on svc-auth')
    """
    # In production: replace with real Slack SDK call
    return f"✓ Alert sent to {channel}: {message[:80]}..."


# ══════════════════════════════════════════════════════════
# DATA ANALYST TOOLS
# ══════════════════════════════════════════════════════════

@tool
def run_sql(query: str, database: str = "sales.db") -> str:
    """
    Run a SQL query against a SQLite database and return results as a markdown table.
    Use this to analyse data, find anomalies, or compute aggregations.
    Example: run_sql('SELECT region, SUM(revenue) FROM sales WHERE quarter=3 GROUP BY region')
    """
    try:
        import sqlite3, io
        conn = sqlite3.connect(database)
        cursor = conn.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()
        cols = [desc[0] for desc in cursor.description]
        conn.close()
        # Format as markdown table
        header = " | ".join(cols)
        sep = " | ".join(["---"] * len(cols))
        body = "\n".join(" | ".join(str(v) for v in row) for row in rows)
        return f"{header}\n{sep}\n{body}"
    except Exception as e:
        return f"SQL Error: {str(e)}"
