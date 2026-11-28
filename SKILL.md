---
name: ambiguity-gate
description: Deterministic pre-execution tool call validator using Z3 constraint solving and reversibility risk scoring.
---

# AmbiguityGate Tool Contract

## When to Invoke
Invoke `evaluate_tool_call` before executing any external tool or API mutation where one or more parameters are inferred, omitted, or mapped from natural language.

## Decision Handling Rules
1. **`AUTO_EXECUTE`**: Proceed immediately using `decision.clarifications[0].resolved_payload`.
2. **`MICRO_CLARIFY`**: Halt execution and present `decision.clarifications` (`OPT_1`, `OPT_2`) directly to the user as concrete choices. Never guess between options.
3. **`BLOCK_INVALID`**: Abort tool execution and report `decision.reason` (constraint violation).
