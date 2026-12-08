"""AI Agent Starter Kit - simple terminal agent with tools and memory."""
import os
from datetime import datetime

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


def calc(expression):
    """Safe calculator for simple maths like 12 * 4 + 3."""
    allowed = set("0123456789+-*/(). ")
    if not set(expression) <= allowed:
        return "Sorry, I can only calculate numbers and + - * / ( )."
    try:
        return str(eval(expression, {"__builtins__": {}}, {}))
    except Exception:
        return "That calculation did not work, try again."


def get_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def reply(message, history):
    """Demo reply: uses tools when asked, otherwise echoes with context."""
    low = message.lower()
    if low.startswith("calc ") or low.startswith("calculate "):
        expr = message.split(" ", 1)[1] if " " in message else ""
        return f"Result: {calc(expr)}"
    if "time" in low:
        return f"Current time is {get_time()}."
    if history:
        return f"You said earlier: {history[-1]}. I am a demo agent, add your LLM key in .env to get full replies."
    return "Hello, I am your AI agent starter. Try: calc 12 * 4, or ask for the time."


def main():
    print("AI Agent Starter Kit - type 'exit' to stop.")
    print("Demo mode. Add OPENAI_API_KEY in .env for full LLM replies.")
    history = []
    while True:
        try:
            user = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if user.lower() in ("exit", "quit"):
            break
        if not user:
            continue
        answer = reply(user, history)
        print(f"Agent: {answer}")
        history.append(user)
        history = history[-6:]


if __name__ == "__main__":
    main()
