# Week 6 LangGraph Stateful Agent Checkpoint

## Features

- Stateful workflow
- Conditional routing
- Retry logic
- Human approval checkpoint
- Self-correction loop

## Run

pip install -r requirements.txt

python main.py

## Graph Flow

Input
→ Validation

If invalid:
Validation
→ Retry
→ Validation

If valid:
Validation
→ Human Review

If approved:
Human Review
→ Response

If rejected:
Human Review
→ Retry