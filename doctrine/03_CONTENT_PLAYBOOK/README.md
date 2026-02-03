# 03_CONTENT_PLAYBOOK

This folder contains **how content is actually defined and tested**.

It sits between:
- ideas (what we might try)
- and execution (draft posts)

## How this is organized

Each content idea lives in its **own subfolder**.
Ideas are isolated so they can be tested, approved, or paused independently.

At this stage, we keep things **intentionally collapsed**.

### Why angles and rules are NOT separate files (yet)

During early testing:
- Speed matters more than elegance
- Rules and angles change often
- Over-structuring slows iteration

So for now:
- **Angles**
- **Instructions**
- **Idea-specific constraints**

all live **inside the MATRIX.csv rows** for that idea.

This makes it easy to:
- tweak one row
- remove bad angles
- approve good ones
- automate generation later

If (and only if) patterns stabilize, angles or rules may be split out later.

## Files in this folder

### IDEAS_TRACKER.csv
Machine-readable status of each idea.

Typical columns:
- idea_name
- status (candidate / testing / approved / parked)
- notes

This is the **source of truth** for what is active.

### idea_* folders
One folder per idea being tested.

Each contains:
- README.md — human description of the idea
- MATRIX.csv — the content blueprint for that idea

## Authority rules

- Only ideas marked `testing` or `approved` should have matrices
- Matrices generate drafts; drafts never modify matrices directly
- Feedback may cause matrix rows to change or be removed

Think of this folder as the **workbench**:
ideas become concrete here, before turning into posts.
