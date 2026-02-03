# Concept Contract (System Rules)

## 1) Purpose
* Enable scalable content systems with controlled evolution.
* Separate risk, judgment, and production.
* Treat outputs as disposable; rules as durable.

---

## 2) System Invariants
* Rules generate content; content does not change rules.
* Feedback updates rules, not individual outputs.
* Expansion requires explicit classification (profile and tier).
* No ad-hoc exceptions.

---

## 3) Risk Tiers
* **Tier 0:** Descriptive, timeless, non-actionable.
* **Tier 1:** Interpretive, tradeoffs, contextual.
* **Tier 2:** Advisory, comparative, time-sensitive.

Risk tier determines:
* Vetting level
* Client dependency
* Automation allowance

---

## 4) Evolution Mechanism
Allowed changes:
* Add or modify rules
* Add content profiles
* Enable higher risk tiers

Disallowed:
* Per-post negotiation as a permanent mode
* Silent scope expansion
* Retroactive rule changes without record

---

## 5) Knowledge Calibration Loop
The system operates in two phases: **Calibration** and **Production**.

### Calibration Phase
* Calibration is the default initial state.
* During calibration:
  * Outputs are provisional.
  * Rules are expected to change.
  * Human approval is required.
* Client feedback is treated as input to the rule system.
* After each feedback cycle:
  * Feedback is evaluated for generalization.
  * Applicable rules are written into the active rule set before the next output is generated.
* The objective of calibration is rule convergence, not post optimization.

### Production Phase
* Production begins once rule changes become infrequent.
* Indicators include:
  * Feedback repetition without new rule categories
  * Stable application of existing rules across outputs
* In production:
  * Approval granularity may be reduced.
  * Automation may increase within the allowed risk tier.
* Calibration may be re-entered only when:
  * A new content profile is introduced
  * A higher risk tier is enabled
  * Core assumptions change

---

## 6) Calibration to Production Transition
Calibration may be exited when all of the following are true:
* Multiple consecutive outputs introduce no new rule categories.
* The client accepts reduced approval granularity.
* Active rules sufficiently cover scope, tone, risk, and structure.

After transition:
* Per-post approval is no longer the default.
* Only profile or tier changes reopen calibration.

---

## 7) Responsibility Boundaries
* **Doctrine**
  * Determines allowed content types
  * Assigns applicable risk tiers
* **Directives**
  * Define how allowed content is produced
* **Orchestrator**
  * Determines whether runs are permitted based on doctrine and `_run_config.md`
* **Execution scripts**
  * Are deterministic and unaware of doctrine

---

## 8) Integration Points
Directives may declare metadata:
* `CONTENT_PROFILE`
* `RISK_TIER`
* `DOCTRINE_VERSION`

These declarations:
* Do not alter execution steps
* Inform eligibility and approval checks
* Are safely ignored if absent

---

## 9) System Integrity
* `GEMINI.md` is authoritative and immutable.
* Doctrine does not duplicate or override runtime architecture.
* `_run_config.md` remains the runtime control mechanism.
* Doctrine governs content legitimacy and knowledge evolution only.
* No execution logic is permitted in doctrine documents.
