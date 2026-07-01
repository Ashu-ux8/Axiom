# Axiom

> A stateful multi-agent AI software engineering framework built with LangGraph, PostgreSQL, and OpenRouter.

🚧 **Status:** Active Development

---

## Overview

Axiom is an AI software engineering framework that orchestrates multiple specialized AI agents to transform software requirements into production-ready code through deterministic, stateful workflows.

Unlike traditional prompt-based AI assistants, Axiom persists execution state, supports workflow recovery after failures, and coordinates multiple agents using LangGraph.

---

## Motivation

Modern LLMs are powerful but inherently stateless. Long-running software engineering tasks often fail because:

- execution state is lost
- prompts become too large
- failures require restarting from the beginning
- reasoning is difficult to verify

Axiom addresses these challenges by introducing persistent state management and workflow orchestration for AI agents.

---

## Planned Architecture

```text
                User Prompt
                      │
                      ▼
             Requirement Analysis
                      │
                      ▼
               Planning Agent
                      │
                      ▼
              LangGraph Workflow
        ┌─────────────┴─────────────┐
        ▼                           ▼
  Code Generation Agent      Test Generation Agent
        │                           │
        └─────────────┬─────────────┘
                      ▼
              Verification Agent
                      │
                      ▼
             PostgreSQL Checkpoints
```

---

## Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python 3.11 |
| Workflow Engine | LangGraph |
| LLM Provider | OpenRouter |
| Backend | FastAPI |
| Database | PostgreSQL |
| Validation | Pydantic |
| Version Control | Git |
| Testing | Pytest |

---

## Planned Features

- Stateful AI workflow orchestration
- Multi-agent execution pipeline
- Persistent PostgreSQL checkpointing
- Automatic workflow recovery
- Modular agent architecture
- Tool execution framework
- Code generation
- Test generation
- Verification pipeline
- Git integration
- FastAPI interface

---

## Current Progress

### Sprint 1 — Foundation

- [x] Repository initialized
- [x] Project structure created
- [ ] Global state model
- [ ] LangGraph workflow
- [ ] OpenRouter integration
- [ ] PostgreSQL checkpointing

---

## Project Structure

```text
axiom/
│
├── agents/
├── core/
├── graph/
├── sandbox/
├── tests/
│
├── main.py
├── requirements.txt
├── JOURNAL.md
└── README.md
```

---

## Learning Goals

This project is being built to deeply understand:

- AI agent orchestration
- LangGraph
- Stateful workflows
- Fault-tolerant AI systems
- Backend system design
- LLM integration
- Production-grade software engineering

---

## Roadmap

### Sprint 1
- Infrastructure
- State management
- LangGraph
- OpenRouter
- PostgreSQL

### Sprint 2
- Planner Agent
- Code Generator
- Test Generator

### Sprint 3
- Verification pipeline
- Retry logic
- Git integration

### Sprint 4
- FastAPI
- Deployment
- Documentation
- Observability

---

## Development Journal

Progress is documented in **JOURNAL.md**, including architecture decisions, implementation notes, and lessons learned during development.

---

## License

MIT
