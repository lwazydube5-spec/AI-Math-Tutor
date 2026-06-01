# High School Math Tutor Agent — Nolwazi2.0

An AI-powered math tutor for Grade 10–12 students (South African CAPS curriculum),
built with the **Strands Agents SDK** and backed by **Amazon Bedrock (Amazon Nova Pro)**.

Built at the **AWS Agentic AI Demo Day** workshop.

## Architecture

```
User / AgentCore Runtime
         │
         ▼
  Strands Agent  ◄──── System Prompt (MathBot persona)
         │
         ├── Tool: calculator            (general arithmetic)
         ├── Tool: solve_quadratic       (ax² + bx + c = 0)
         ├── Tool: trig_values           (sin/cos/tan/sec/cosec/cot)
         ├── Tool: statistics_summary    (mean, median, mode, std dev)
         ├── Tool: check_student_answer  (answer verification with feedback)
         └── Tool: get_past_papers       (DBE NSC past paper links by grade & year)
                  │
                  ▼
          Amazon Bedrock
          Amazon Nova Pro
                  │
                  ▼
    Bedrock AgentCore Runtime
       (Docker + ECR + IAM)
```

The agent follows the Strands **reason → select tool → execute → respond** loop automatically.

## Topics covered

- Algebra: expressions, equations, inequalities, functions
- Trigonometry: trig ratios, identities, solving triangles
- Statistics: descriptive statistics, probability
- Calculus: derivatives, integration basics
- Geometry: Euclidean, analytical, circle geometry

## Setup

### 1. Prerequisites

- Python 3.10+
- AWS account with Bedrock access enabled for Amazon Nova Pro
- AWS credentials configured (`aws configure` or environment variables)
- Docker (for AgentCore deployment)

### 2. Install dependencies

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate.bat

pip install -r requirements.txt
```

### 3. Configure AWS credentials

```bash
export AWS_ACCESS_KEY_ID=your_key
export AWS_SECRET_ACCESS_KEY=your_secret
export AWS_DEFAULT_REGION=us-east-1
```

Or use `aws configure` if you have the AWS CLI installed.

### 4. Run locally

```bash
python agent.py
```

### 5. Deploy to Bedrock AgentCore

```bash
pip install bedrock-agentcore-starter-toolkit
agentcore configure --entrypoint agent.py
agentcore deploy
```

Once deployed, invoke via the AWS Console under **Amazon Bedrock → AgentCore → Runtime**
using the payload:

```json
{"prompt": "Solve x squared minus 5x + 6 = 0"}
```

## Sample session

```
You: Solve x² - 5x + 6 = 0

MathBot:
  Equation: 1x² + -5x + 6 = 0
  Discriminant: Δ = (-5)² - 4(1)(6) = 1
  Δ > 0 → Two real roots
  x₁ = 3.0
  x₂ = 2.0

  Quick check: substitute back — does 3² - 5(3) + 6 = 0? Yes!
  Now you try: solve x² - 7x + 12 = 0 using the same method.

[Tokens: 412 | Tools used: ['solve_quadratic']]
```

## Project structure

```
AI-Math-Tutor/
├── agent.py   # Main agent, model config, AgentCore entrypoint, CLI loop
├── tools.py   # Custom @tool functions
├── requirements.txt
└── README.md
```

