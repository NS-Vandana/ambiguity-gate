# AmbiguityGate

**Deterministic Z3 Constraint-Solving & Epistemic Risk Router for AI Agent Tool Calls**

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-00E5FF.svg?style=flat-square&logo=python&logoColor=white)]([https://www.python.org/](https://www.python.org/))
[![Z3 Theorem Prover](https://img.shields.io/badge/solver-Z3_SMT-0A192F.svg?style=flat-square)](https://github.com/Z3Prover/z3)
[![License: MIT](https://img.shields.io/badge/license-MIT-00E5FF.svg?style=flat-square)](LICENSE)

## Quickstart

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -e .[dev]
    pytest -v
    python -m ambiguity_gate.cli
    python benchmarks/run_bench.py
