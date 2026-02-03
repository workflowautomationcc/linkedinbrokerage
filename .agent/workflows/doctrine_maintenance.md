---
description: Maintenance and evolution rules for the Doctrine Pack.
---

# Doctrine Maintenance Workflow

// turbo-all

These rules govern how the AI assistant interacts with the `/doctrine` directory. This documentation is **authoritative**.

## 1. Hard Rules (Task 0 & 2)
- **GEMINI.md Compliance**: `GEMINI.md` is authoritative and immutable. Do not rewrite or override its 3-layer architecture.
- **_run_config.md Preservation**: Maintain the exact structure of `_run_config.md`. It remains the runtime throttle. Only add comments or optional metadata fields that don't break existing runs.

## 2. Permitted Actions (Task 1, 5, 6)
- **Separate Policy Layer**: Keep all doctrine in `/doctrine/`. It governs content legitimacy and evolution, not execution.
- **Hierarchy Integrity**: Maintain L0 (rare changes), L1 (swappable profiles), L2 (production doctrine), and L3 (schemas) strictly.
- **Version Control**: Manage versioning within the doctrine docs. L0 is frozen after first review; L1/L2 are adjustable during calibration.
- **Declarative Integration**: Allow directives to declare metadata (Profile, Tier, Version) as a single integration point (Task 3).

## 3. Prohibited Actions (Task 1 & 4)
- **No Execution**: Never allow execution logic, post-generation, pipelines, or scripts inside `/doctrine/`.
- **Boundaries**: 
  - Doctrine decides *what* and *risk*.
  - Directives decide *how*.
  - Orchestrator decides *if* (based on Doctrine + `_run_config.md`).
  - Execution scripts must remain doctrine-unaware and deterministic.
- **Structural Preservation**: Do not invent new layers or collapse existing ones.
