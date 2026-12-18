# ForgeAI - The Agent That Builds Agents
**Candidate: Aryan Sharma**

ForgeAI turns a one-paragraph brief plus a document folder into a declarative, runnable RAG-style agent, automatically generates an evaluation set, scores it, diagnoses failures, and applies targeted fixes for at most three iterations.

## Core requirements covered
1. Intake interviewer (max 5 clarifying questions)
2. Groundability guard before generation
3. Agent definition: prompt, retrieval, tools, output contract
4. Auto-generated eval set (>=20 cases)
5. Hybrid deterministic judge with grounding/correctness/refusal checks
6. Targeted critic-optimizer loop, max 3 iterations, full change log
7. Honest report with residual failures
8. Generic CLI chat runner
9. Two complete demonstrations: HR policy + marine procurement

## Architecture
`brief + docs -> intake -> groundability -> generator -> eval generator -> runner -> judge -> critic -> targeted patch -> report`

The implementation is deliberately local/offline-friendly. A deterministic heuristic backend is included so the factory works without API keys; the interfaces are designed so a local/open LLM can replace the heuristic generator/judge later.

## Quick start
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python main.py demo
```

Run a custom factory job:
```bash
python main.py build --brief "I need an assistant that answers HR policy questions for shore staff" --docs demos/hr_policy/docs --out runs/my_agent --non-interactive
```

Run a produced agent:
```bash
python chat_runner.py --agent runs/my_agent/agent_definition.yaml
```

Run tests:
```bash
pytest -q
```

## Outputs per run
- `requirements.json`
- `groundability.json`
- `agent_definition.yaml`
- `eval_set.json`
- `iteration_log.json`
- `scorecard.json`
- `quality_report.md`

## Model integration
Set `FORGEAI_MODEL_ENDPOINT` to an OpenAI-compatible local endpoint if desired. The current submission remains runnable with no model/network dependency.

## Design choices
- TF-IDF retrieval keeps the baseline transparent and reproducible.
- Sentence/chunk provenance is retained for grounding evidence.
- The judge combines expected-fact matching, citation/grounding checks, and refusal checks instead of trusting a single LLM score.
- Optimizer patches only the component implicated by failure category.
- The report never converts a weak score into a success claim.
