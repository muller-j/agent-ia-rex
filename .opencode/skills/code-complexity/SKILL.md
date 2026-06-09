---
name: "code-complexity"
description: "Analyze code complexity using Radon and Lizard, providing insights on maintainability and refactoring opportunities."
---

# Code Complexity Analysis Skill

## Purpose

This skill analyzes the structural and cognitive complexity of a code file using static analysis tools (Radon + Lizard).

It does NOT compute metrics itself — it interprets tool outputs to produce engineering insights.

Lizard supports multiple programming languages, so this skill is language-agnostic.

---

## When to use this skill

Use this skill when:

- Reviewing a code file in any supported language
- Evaluating maintainability or refactoring risk
- Preparing a code review
- Assessing complexity before merging changes
- Understanding architecture health of a module or service

---

## Inputs

This skill expects structured output from:

- Radon (Python-specific complexity analysis when applicable)
- Lizard (multi-language structural complexity analysis)

---

## How to use

```bash
python .opencode/skills/code-complexity/run.py "$file_path"
```

## Core Analysis Model

### 1. Complexity Dimensions

The skill evaluates 3 axes:

#### 🧠 Cognitive Complexity
Based on:
- Cyclomatic Complexity (Radon + Lizard)
- Function length (NLOC)
- Parameter count

#### 🧱 Structural Complexity
Based on:
- Number of functions per file
- Distribution of logic across functions
- Presence of “god functions”

#### 🧩 Maintainability Risk
Based on:
- High CCN functions (>10)
- Large functions (>50–100 lines)
- High parameter count (>4–5)

---

## Output Format

The skill must produce:

### 📊 Summary
- File complexity level: LOW / MEDIUM / HIGH / CRITICAL
- Overall maintainability score (0–100)

---

### 📈 Metrics Overview

- Total functions
- Average cyclomatic complexity
- Maximum cyclomatic complexity
- Total NLOC
- Average function size

---

### 🧠 Function-Level Insights

For each function:

- Name
- Complexity score
- Size (lines of code)
- Parameter count
- Risk classification:
  - 🟢 Low risk
  - 🟡 Medium risk
  - 🔴 High risk

---

### ⚠️ Risk Detection Rules

#### 🔴 High risk function
- CCN ≥ 10 OR
- NLOC ≥ 50 OR
- Params ≥ 5

#### 🟡 Medium risk
- CCN between 5–9
- NLOC between 25–49

#### 🟢 Low risk
- CCN < 5 AND small function size

---

## 🧠 Engineering Insights

The skill must provide:

- Refactoring opportunities
- Potential architectural smells
- Hidden complexity risks
- Suggestions for decomposition

Example insights:

- “This module is currently simple but risks becoming a god module if logic grows inside a central function.”
- “One function concentrates too much responsibility (SRP violation risk).”
- “Low current complexity but high coupling potential due to parameter count.”

---

## 🧩 Interpretation Rules

### Important principles:

- Do NOT just report metrics
- Always translate metrics into engineering meaning
- Prefer future risk over current state
- Assume production evolution of code

---

## 📦 Example Output

### Complexity: LOW

This file is currently simple and maintainable.

---

### Metrics
- Functions: 2
- Avg CCN: 2.0
- Max CCN: 3
- Total NLOC: 38

---

### Function Analysis

#### __init__
🟢 Low risk  
- CCN: 1  
- Size: small  
- Role: initialization only  

#### execute
🟡 Medium risk  
- CCN: 3  
- Slight concentration of logic  
- Potential growth hotspot

---

### Engineering Insights

- Current design is clean and easy to maintain
- Main function is the potential hotspot for future complexity
- Recommend introducing service layer if logic expands

---

### Final Assessment

✔ Safe to maintain  
⚠ Monitor core functions for future refactoring needs