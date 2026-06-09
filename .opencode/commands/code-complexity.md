# Code Complexity Analysis

Run static complexity analysis on a file using Radon + Lizard.

## Input
$file_path

## Execution

```bash
python .opencode/skills/code-complexity/run.py "$file_path"
```

## Output

The command produces a JSON report containing:

- Radon metrics (Python-specific complexity when applicable)
- Lizard metrics (multi-language structural analysis)

## Post-processing

After execution:

1. Parse JSON output
2. Pass data to the "Code Complexity Skill"
3. Generate human-readable engineering insights:
   - Complexity level (LOW / MEDIUM / HIGH / CRITICAL)
   - Maintainability score (0–100)
   - Function-level risk analysis
   - Refactoring recommendations

## Goal

Transform raw static analysis into actionable engineering decisions for code review and architecture assessment.