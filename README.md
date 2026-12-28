# Risk Model Validation Analytics

Synthetic-data learning project built to practise the skills in the target job description. Not production or employer work.

Validates risk model outputs with calibration, segment error and stability checks, documenting limitations and management actions in a consulting ready evidence pack.

## Stack
Python, Statistics, Risk Modelling, SQL

## Architecture
```mermaid
flowchart LR
 A[Synthetic input] --> B[Validation and scoring]
 B --> C[Guardrails and evaluation]
 C --> D[Ranked output and monitoring]
```

## Run
`python main.py` and `python -m pytest test_main.py -v`

## Limitations
Synthetic examples only; thresholds need real data, stakeholder review and security approval before operational use.
