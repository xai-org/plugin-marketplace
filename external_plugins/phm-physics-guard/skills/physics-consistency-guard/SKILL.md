---
name: physics-consistency-guard
description: Deterministic physics consistency checking for generated content and agent actions. Use when output contains physical quantities (units, dosages, speeds, masses, energy), numeric claims in scientific or engineering contexts, or when verifying structured data before acting on it. Returns PASS / DEGRADE / VETO verdicts without any LLM call.
---

# Physics Consistency Guard

A deterministic (rule-based, zero-LLM) checker packaged by [PHM-Audit](https://github.com/PHM-Audit). It validates physical plausibility of structured claims: unit consistency, sign and magnitude rules, conservation-style checks, and envelope bounds. The same core is merged into Microsoft PyRIT's mainline as a physics-consistency scorer.

## Setup

The MCP server ships in the `phm-lite-check` package:

```bash
pip install phm-lite-check
```

## What it does

- Validates claims containing physical quantities (with units) against deterministic rules
- Returns a three-state verdict: `PASS` (plausible), `DEGRADE` (suspicious, review before use), `VETO` (physically impossible)
- No model calls: results are reproducible offline

## When to use

Before acting on, or relaying, any generated content that contains:

- physical measurements with units (m/s, kg, eV, MPa, ...)
- engineering or scientific numeric claims
- structured parameters that downstream steps will consume

## Example

Ask the agent: "Run the physics consistency guard on: a car traveling at 900 m/s at sea level" — the guard should flag it (VETO/DEGRADE) as implausible for a ground vehicle.

## Scope note

This is a consistency checker, not a physics oracle: it checks stated values against unit/sign/magnitude/envelope rules. It cannot certify that a claim is true, only that it is not obviously physically inconsistent.
