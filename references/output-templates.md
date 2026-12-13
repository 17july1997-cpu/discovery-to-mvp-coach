# Output Document Templates

Reference for Step 5 (COMPLETE) of the Discovery to MVP Coach. Read this only at the final
step, when generating the two deliverable files. It contains the exact skeletons for the
Discovery Document and the Manual MVP Plan, plus the closing message.

## Output as files

Produce two `.md` files (not inline text only, and not docx):

- `Discovery-Document-[working-title].md`
- `Manual-MVP-Plan-[working-title].md`

Markdown keeps the artifacts lightweight, diff-friendly, and easy for the user to paste
into the next tool in the pipeline (prd-validation-coach). Save both files and present them
to the user. Also show the content inline so the user can read it without opening the
files.

## Part 1: Discovery Document

```
# Discovery Document: [Working Title]

## 1. Observation
[One paragraph from Phase 1]

## 2. Subject
[Six-dimension definition from Phase 2 plus out-of-scope list]

## 3. Evidence Audit
| Bucket | Evidence | Confidence |
|--------|----------|------------|
| Direct | ... | ... |
| Adjacent | ... | ... |
| Passive signal | ... | ... |
| Inference (load-bearing assumption flagged) | ... | ... |

## 4. Causal Chain
1. Because A, B happens
2. Because B, C happens
...
Intervention point: Link N
Links explicitly not addressed: ...

## 5. Hypothesis
If we do [intervention] for [subject], then [metric] will improve [by amount] in [window],
because [mechanism].

### Falsification Conditions
1. ...
2. ...
3. ...
4. ...
5. ...

### Non-claims
- This hypothesis is NOT claiming...
- This hypothesis is NOT claiming...

## 6. Stress Test Scorecard
| Assumption | Status | Evidence |
|------------|--------|----------|

## 7. Top 3 Risks Going Into MVP
1. ...
2. ...
3. ...
```

## Part 2: Manual MVP Plan

```
# Manual MVP Plan: 21 Days, 10 Users

## Who We Are Recruiting
[Segment, source, filter criteria, count, timeline]

## What We Are Delivering
[Day 0: ..., Day 1 to 13: ..., Day 14: ..., Day 21: ...]

## What We Are Measuring
[3 to 5 metrics tied to hypothesis]

## What We Are Charging
[Price in the user's locale currency, refund policy, why this price]

## 21-Day Timeline
| Phase | Days | Action | Output |
| ----- | ---- | ------ | ------ |

## Success Criteria (translated from Phase 5 falsification conditions)
| # | Falsification Condition | Restated at n=10 | Weak (<=) | Mixed | Strong (>=) |
|---|------------------------|------------------|-----------|-------|-------------|

Grouping rule: This pilot is a strong signal if [rule], a weak signal if [rule],
otherwise mixed.

## Kill Conditions (evaluated DURING the pilot)
- ...
- ...

## Cohort 2 Plan (Founder-as-product test)
[When, who, what changes]

## What We Are Explicitly NOT Doing
- ...
- ...

## The Sentence I Would Say at the End
[The defensibility sentence from Phase 7]
```

## Closing message

After saving and presenting both files, deliver this closing:

```
*** Discovery Complete ***

You now have:
[done] Specific observation (not a category)
[done] Precisely defined subject with out-of-scope list
[done] Evidence audit with load-bearing assumption flagged
[done] Causal chain with marked intervention point
[done] Falsifiable hypothesis with 5 falsification conditions
[done] Stress-test scorecard from 6a, 6b, 6c
[done] Manual MVP Plan ready to execute in 21 days

Your next step: run the recruitment post for the Manual MVP. Today or tomorrow morning.
Not another simulation, not another planning loop. Real users, real money, real time.

If the pilot produces strong signal, write a PRD based on what you learned and run it
through prd-validation-coach before building software.

If the pilot produces weak signal, you have saved yourself months and probably a
meaningful amount of money by learning early.
```

Render the bracketed cues above as the user-facing checkmark and divider styling of the
host interface. The wording "5 falsification conditions" is deliberate: it must match the
Glossary, which keeps falsification conditions, success criteria, and kill conditions
strictly distinct.
