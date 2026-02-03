# DOCTRINE v1.0

This directory contains the non-executable doctrine pack for LinkedIn Brokerage automation. These documents are **authoritative** and govern all system behavior.

## Hierarchy Status
- **L0 (Concept Contract)**: **FROZEN**. Permanent invariants.
- **L1/L2 (Profiles/Doctrine)**: **ADJUSTABLE** during calibration.
- **L3/L4 (Assets/Projects)**: Data and project-specific implementations.

## IDE Constraints
- **Consistency**: All layers must remain logically consistent with L0.
- **Preservation**: No inventing new layers; no collapsing existing ones.
- **Scope**: Planning and rule-setting only. **NO post-generation or execution.**

## Directory Structure

```
/doctrine
  00_CONCEPT_CONTRACT/
    └── concept_contract.md
  01_CLIENT_BRIEF/
    └── client_brief.md
  02_CONTENT_IDEAS/
    └── ideas.md
  03_CONTENT_PLAYBOOK/
    ├── 01_RULES.md        # tactical content constraints
    ├── 02_ANGLES.md       # angles to use
    ├── 03_FORMATS.md      # post formats / skeletons
    ├── 04_EXAMPLES.md     # approved examples
    └── 05_MATRIX.csv      # spreadsheet that operationalizes the above
  04_CONTENT_PLAN/
    └── calendar.xlsx
  05_DRAFTS_FEEDBACK/
    ├── drafts/
    └── feedback/
```

