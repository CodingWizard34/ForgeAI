# Architecture - Aryan Sharma

```text
Brief + Document Folder
        |
        v
Intake Interviewer (<=5 questions)
        |
        v
Groundability Guard ----unsupported----> Flag / constrain
        |
        v
Agent Generator -----> Declarative YAML (prompt/retrieval/tools/contract)
        |
        +----------------------+
        v                      v
Eval Generator            Generic Runner
        |                      |
        +-----------> Judge <--+
                       |
                 Failure classifier
                       |
             Targeted Critic/Optimizer
                       |
                 max 3 iterations
                       |
          Scorecard + Honest Report
```

The baseline uses transparent TF-IDF retrieval and deterministic evaluation. This reduces judge self-preference and verbosity bias and makes failures reproducible. The interfaces are intentionally replaceable by a local open model.
