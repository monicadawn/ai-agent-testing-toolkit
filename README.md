# Ai Agent Testing Toolkit

Evaluate human-reviewed AI responses. A local-first, review-only starter with fictional data and portable AI skill instructions.

## Quick start
Requires Python 3.10+; standard library only. From the repository root:

```sh
python toolkit.py sample.csv
python -m unittest -v
```

## Files
- toolkit.py: deterministic analysis
- sample.csv: fictional input example and schema
- test_toolkit.py: sample-result test (not yet executed)
- SKILL.md: portable agent instructions
- INTEGRATIONS.md: ChatGPT and Claude setup guidance

## Scope and limitations
Review accuracy and missed escalations; use independent human labels. Compare identical case sets across versions before release. Never treat model self-grading as ground truth. No live integrations, no account changes, no model API calls. Keep private exports outside this repository. Tests and installation require verification.
