# Verification Loop Implementation Plan

## Goal
Create a deterministic loop to verify if our updated `GENERATION_PROMPT.md` correctly fixes the issues identified in previous runs. We want to re-generate the *exact same* topics that received feedback to see if the AI now "gets it."

## 1. Directory Structure Update
We will create a dedicated verification zone to avoid cluttering the main "production" runs.
```text
/doctrine/03_CONTENT_PLAYBOOK/idea_process_library/
  └── runs/
      ├── run_001/ (Legacy)
      ├── run_002/ (Legacy)
      └── run_003_verification/  <-- NEW TARGET
```

## 2. The Script: `runtime/execution/verification_loop.py`

This script will be a standalone tool for "Prompt Debugging."

### Inputs
1.  **Prompt:** Reads `doctrine/03_CONTENT_PLAYBOOK/GENERATION_PROMPT.md`
2.  **Data:** Reads `doctrine/03_CONTENT_PLAYBOOK/idea_process_library/MATRIX.csv`
3.  **Selection:** We will initially filter for the specific IDs we know failed (e.g., `proc_01__common_misconception`).

### Logic
1.  **Load Config:** OpenAI Key.
2.  **Load Prompt:** Read the System Persona and Constraints.
3.  **Load Row:** Pick the target row from the CSV.
4.  **Inject:** Replace `{process}`, `{angle}`, `{instruction}` in the prompt.
5.  **Generate:** Call OpenAI (gpt-4o or equivalent).
6.  **Save:** Append to `drafts.md` in the new run folder.

## 3. Execution Plan
1.  **Create Script:** `runtime/execution/verification_loop.py`
2.  **Run Verification:** Execute the script targeting the 2 most critical failures from Run 1/2:
    *   *Load Coverage / Angle: Common Misconception* (Test: Does it mention Rate vs Speed correctly?)
    *   *Appointment Scheduling / Angle: What breaks* (Test: Does it mention Silence/Honesty?)
3.  **Review:** You (User) inspect `run_003_verification/drafts.md`.

## 4. Future Usage
This script becomes our "Regression Test." Before we do a huge 50-post run, we run this loop to ensure the "Brain" hasn't forgotten the core doctrine.
