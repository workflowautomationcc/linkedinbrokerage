# Project Structure

This file documents the directory structure for reference.

```text
/ (Root)
├── GEMINI.md                # [System] Architecture Concept & Agent Instructions
│
├── doctrine/                # [Knowledge Base] "The Compass"
│   ├── README.md            #   - Authority & Hierarchy status
│   ├── 00_CONCEPT_CONTRACT/ #   - System Invariants & Risk (Frozen)
│   ├── 01_CLIENT_BRIEF/     #   - Overview & Business Context
│   ├── 02_CONTENT_IDEAS/    #   - Brainstorming & Concepts
│   └── 03_CONTENT_PLAYBOOK/ #   - Operational Matrices
│       ├── README.md
│       ├── IDEAS_TRACKER.csv
│       ├── idea_process_library/
│       │   ├── README.md
│       │   ├── MATRIX.csv
│       │   └── runs/
│       │       └── run_001/
│       │           ├── drafts.md
│       │           └── feedback.md
│       └── idea_mistake_fix/
│           ├── README.md
│           ├── MATRIX.csv
│           └── runs/
│               └── run_001/
│                   ├── drafts.md
│                   └── feedback.md
│
└── runtime/                 # [Executive Layer] "The Engine"
    ├── .env                 #   - Environment Variables
    ├── directives/          #   - Standard Operating Procedures (SOPs)
    │   ├── _run_config.md   #   - Runtime Throttle & Controls
    │   └── ...
    ├── execution/           #   - Deterministic Python Scripts
    ├── secrets/             #   - Ignored Credentials
    └── .tmp/                #   - Intermediate Processing Files
```
