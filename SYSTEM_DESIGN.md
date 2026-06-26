# System Design

## Goal

Create a research workbench that guides users through Genesis analysis and stores structured, auditable outputs.

```mermaid
flowchart LR
    U[User] --> I[Domain Brief]
    I --> A[Analysis Engine]
    A --> J[Structured JSON]
    J --> V[Validation Review]
    V --> R[Research Report]
    J --> D[Evidence Database]
```

## Core services

- Input capture
- Schema validation
- Structured analysis generation
- Evidence and provenance storage
- Human review
- Report export
