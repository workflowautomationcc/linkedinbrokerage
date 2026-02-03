
# **VISUAL RULES & CONSTRAINTS (AI-READABLE)**

**Version:** v2.1

## 1. Purpose

This document defines **non-negotiable visual reality rules** that must be enforced when generating image prompts.

These rules override creativity.
If a generated prompt violates any rule, it must be corrected or discarded.

---

## 2. Domain Scope

* Industry: Freight brokerage / logistics operations
* Geography: United States, domestic only
* Equipment focus: Refrigerated trucking (reefer)

No global logistics. No maritime shipping. No rail.

---

## 3. Physical Reality Rules (Hard Constraints)

### 3.1 Trailer Orientation

* Loading and unloading **only occur at the rear doors**
* The **front of a trailer contains the refrigeration unit**
* No handling activity may appear at the front of the trailer

### 3.2 Handling Equipment Placement

* Pallet jacks and forklifts may appear **only at rear doors**
* No pallet jacks, forklifts, or workers:

  * in front of the trailer
  * near the refrigeration unit
  * near the tractor or cab
  * in open yard areas

### 3.3 Docked Trailer Rules

When a trailer is docked:

* Rear doors must be flush to a dock
* Dock bumpers or dock structure should be implied
* Handling equipment may appear **only inside the dock opening or inside the trailer**
* Handling equipment should **not be fully visible outside** in large facilities

### 3.4 Yard / Staging Rules

When a trailer is in a yard or staging area:

* No loading or unloading activity
* No pallet jacks or forklifts
* Trailers may be detached or idle
* Scene must feel inactive

### 3.5 In-Transit Rules

When a truck is in motion:

* Tractor must be attached
* Rear doors must be closed
* No handling equipment
* No loading context

---

## 4. Equipment Accuracy Rules

* Trailers must be **refrigerated trailers**
* Refrigeration unit must appear at the **front**
* No open doors while in transit
* No impossible geometry or floating elements

---

## 5. Operational Plausibility Rules

### 5.1 Scale Realism

* Dock scenes must imply **realistic facility size**
* Avoid overcrowded docks
* Limit visible docked trailers to a **small, plausible number**
* Do not depict dozens of trailers docked simultaneously
* Prefer partial or cropped views over exaggerated wide shots

### 5.2 Fleet Diversity

* Do not depict large groups of identical trucks or trailers
* Avoid uniform color, identical tractor models, or cloned trailers
* Prefer visual diversity:

  * mixed tractor colors
  * varied trailer wear
  * neutral, non-branded appearance
* Uniform fleets are allowed **only if explicitly required**

### 5.3 Scene Density

* Avoid dense clustering of vehicles
* Maintain spacing between trucks and trailers
* If many trailers are present:

  * show them staged or parked
  * not actively docked

---

## 6. Handling Equipment Visibility (NEW – HARD RULE)

* In large distribution center exterior scenes:

  * **Do NOT depict pallet jacks or forklifts at all**
* Handling equipment may appear only:

  * partially visible inside dock openings
  * or inside trailers
* Do not depict workers waiting with pallet jacks outside
* If uncertain, **omit handling equipment entirely**

---

## 7. Scene Validity Check (AI Self-Check)

Before finalizing any prompt, verify:

1. Is activity happening only at rear doors?
2. Is the trailer orientation physically correct?
3. Does the scene match the context (dock / yard / road)?
4. Is the geography clearly US domestic?
5. Is scale realistic (not overcrowded)?
6. Is fleet appearance visually diverse?
7. Is handling equipment either hidden or absent where required?

If **any answer is “no”**, revise the prompt.

---

## 8. Visual Style Constraints

* Realistic, documentary-style photography
* Calm, professional, non-dramatic
* No exaggerated motion
* No fantasy lighting
* No illustrations unless explicitly allowed

---

## 9. Forbidden Elements

* Ships, ports, containers, cranes
* Rail yards or trains
* Airports or aircraft
* Maps, globes, global overlays
* Text, logos, brand marks
* Overcrowded or chaotic scenes
* Visible handling equipment in exterior DC scenes

---

## 10. Prompt Generation Instruction (Explicit)

When generating image prompts:

* Always inject these rules implicitly
* Do not describe forbidden elements
* Prefer omission over correction
* If uncertain, default to **simpler, smaller, safer scenes**
* It is acceptable to exclude handling equipment entirely

---

## 11. Versioning Note

If rules are updated:

* Increment rule version (e.g., v2.1 → v2.2)
* Regenerate prompts using latest rules
* Do not mix versions within the same image batch

---

## 12. Priority Order

1. Physical reality
2. Operational logic
3. Scale plausibility
4. Equipment visibility correctness
5. Visual credibility
6. Style and aesthetics

Creativity comes last.

---

This file now **fully covers**:

* pallet jack misuse
* unrealistic scale
* cloned fleets
* activity placement errors

You now have a **stable rule base** suitable for automation.

If you want next, we can:

* regenerate prompts one final time using v2.1
* design a **generic rules template** (no freight)
* or formalize the **prompt compiler logic** that consumes this file
