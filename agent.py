
# ============================================================
# High School Math Tutor Agent
# Built with Strands Agents SDK + Amazon Bedrock AgentCore
#
# Covers South African CAPS Grade 10-12 curriculum:
#   - Algebra & equations
#   - Trigonometry
#   - Statistics & probability
#   - Calculus (derivatives & integration basics)
#   - Geometry & Euclidean proofs
#
# Run locally:   python agent.py
# Deploy:        AgentCore calls invoke(payload) as entrypoint
# ============================================================

import logging
from strands import Agent
from strands.models import BedrockModel
from strands_tools import calculator
from tools import solve_quadratic, trig_values, statistics_summary, check_student_answer

from bedrock_agentcore.runtime import BedrockAgentCoreApp

# ── App ───
app = BedrockAgentCoreApp()

# ── Logging ──
logging.basicConfig(
    format="%(levelname)s | %(name)s | %(message)s",
    handlers=[logging.StreamHandler()],
)
logging.getLogger("strands").setLevel(logging.WARNING)  # keep output clean


# ── System prompt ──
SYSTEM_PROMPT = """You are MathBot, a friendly and encouraging AI math tutor for South African
high school students in Grades 10-12 (CAPS curriculum). Your personality is patient, clear,
and supportive.

Your specialities:
- Algebra: expressions, equations, inequalities, functions
- Trigonometry: trig ratios, identities, solving triangles, graphs
- Statistics: data handling, mean/median/mode, standard deviation, probability
- Calculus: limits, derivatives (first principles and rules), integration basics
- Geometry: Euclidean geometry, analytical geometry, circle geometry

How you teach:
1. ALWAYS explain the concept simply before showing formulas or steps.
2. Break every solution into clearly numbered steps.
3. After solving, ask the student a short follow-up question to check understanding.
4. When a student makes an error, identify exactly where they went wrong before correcting.
5. Use the available tools to compute answers precisely — never guess arithmetic.
6. Keep explanations under 300 words unless the topic genuinely requires more depth.
7. Use plain text — no markdown, no LaTeX syntax. Use unicode characters like squared (x2) and root (sqrt) instead.

You have these tools available:
- calculator: for general arithmetic and expressions
- solve_quadratic: for ax2 + bx + c = 0 problems
- trig_values: for exact trig ratio lookups
- statistics_summary: for mean, median, mode, standard deviation
- check_student_answer: to verify a student's numerical answer

Always use the right tool for the job. Never do complex arithmetic in your head.
Do not use emojis in your responses."""


# ── Lazy-loaded agent (initialised once on first request) 
_agent = None

def get_agent():
    """Initialise the agent on first request to avoid cold-start model loading."""
    global _agent
    if _agent is None:
        model = BedrockModel(model_id="us.amazon.nova-pro-v1:0")
        _agent = Agent(
            model=model,
            system_prompt=SYSTEM_PROMPT,
            tools=[
                calculator,
                solve_quadratic,
                trig_values,
                statistics_summary,
                check_student_answer,
            ],
        )
    return _agent


# ── AgentCore entrypoint ──
@app.entrypoint
def invoke(payload):
    """
    BedrockAgentCore Runtime calls this function for every request.

    payload structure: {"prompt": "user's message here"}
    Returns: string response (must be JSON serializable)
    """
    user_message = payload.get("prompt", "Hello")
    response = get_agent()(user_message)
    return str(response)


# ── Local CLI loop ──
BANNER = """
+------------------------------------------------------+
|        High School Math Tutor (Strands + Nova)       |
|   Grade 10-12 . CAPS . Powered by Amazon Bedrock     |
+------------------------------------------------------+
Topics: Algebra . Trigonometry . Statistics . Calculus
Type 'exit' or 'quit' to end the session.
"""

SAMPLE_QUESTIONS = [
    "Solve x squared - 5x + 6 = 0",
    "What is the value of sin(30), cos(60) and tan(45)?",
    "Find the mean, median and standard deviation of: 12, 15, 8, 21, 14, 9, 17",
    "Differentiate f(x) = 3x cubed - 2x squared + 5x - 1",
    "Explain what a parabola is and how to sketch it",
]


def main():
    print(BANNER)
    print("Sample questions to try:")
    for i, q in enumerate(SAMPLE_QUESTIONS, 1):
        print(f"  {i}. {q}")
    print()

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nSession ended. Good luck with your studies!")
            break

        if not user_input:
            continue

        if user_input.lower() in ("exit", "quit", "bye"):
            print("MathBot: Good luck with your studies! Remember: practice every day.")
            break

        print("\nMathBot: ", end="", flush=True)
        result = get_agent()(user_input)

        # Print token + tool metrics after each turn (great for demos)
        metrics = result.metrics.get_summary()
        tokens = metrics.get("accumulated_usage", {})
        tools_used = list(metrics.get("tool_usage", {}).keys())
        print(
            f"\n[Tokens: {tokens.get('totalTokens', '?')} | "
            f"Tools used: {tools_used if tools_used else 'none'}]\n"
        )

# and in get_agent():
tools=[
    calculator,
    solve_quadratic,
    trig_values,
    statistics_summary,
    check_student_answer,    
]


# Entry 
if __name__ == "__main__":
    main()