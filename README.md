# AmbiguityGate

**Deterministic Z3 Constraint-Solving & Epistemic Risk Router for AI Agent Tool Calls**

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-00E5FF.svg?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Z3 Theorem Prover](https://img.shields.io/badge/solver-Z3_SMT-0A192F.svg?style=flat-square)](https://github.com/Z3Prover/z3)
[![License: MIT](https://img.shields.io/badge/license-MIT-00E5FF.svg?style=flat-square)](LICENSE)
[![Zero LLM Calls](https://img.shields.io/badge/runtime-zero_LLM_tokens-00C853.svg?style=flat-square)](#architecture)

---

## The Problem

Autonomous agents fail silently at two extremes when executing tool calls with underspecified or ambiguous parameters:

1. **Blind Guessing:** Frontier agents frequently infer missing arguments on high-stakes or irreversible mutations (contract renewals, financial settlements, database writes), turning linguistic ambiguity into silent data corruption.
2. **Approval Fatigue:** Naive "always-ask" permission popups interrupt operators on harmless read-only queries, training users to blindly click *Approve* without inspecting payloads.

**AmbiguityGate** sits deterministically between the agent's proposed tool call and tool execution—mathematically proving whether multiple valid interpretations exist and routing execution based on financial and operational reversibility.

---

## Architecture

```text
  Agent Tool Call (Partial / Ambiguous JSON)
                     │
                     ▼
  ┌─────────────────────────────────────────────────────┐
  │  1. Z3 SMT Constraint & Business Rule Solver        │
  │     • Enumerates valid parameter assignments        │
  │     • Prunes candidates via Python domain rules     │
  └──────────────────┬──────────────────────────────────┘
                     │
         ┌───────────┼───────────┐
         ▼           ▼           ▼
    0 Models      1 Model    ≥2 Models
  (Unsatisfiable) (Unique)   (Ambiguous)
         │           │           │
         ▼           │           ▼
  ┌─────────────┐    │   ┌──────────────────────────────┐
  │BLOCK_INVALID│    │   │ 2. Epistemic Risk Matrix     │
  └─────────────┘    │   │    Risk = Ambiguity × Tier   │
                     │   │           × Financial Impact │
                     │   └───────┬──────────────┬───────┘
                     │           │              │
                     │     Risk < Threshold   Risk ≥ Threshold
                     │           │              │
                     ▼           ▼              ▼
               ┌───────────────────┐    ┌───────────────┐
               │   AUTO_EXECUTE    │    │ MICRO_CLARIFY │
               │ (Zero Friction)   │    │  (2 Options)  │
               └───────────────────┘    └───────────────┘