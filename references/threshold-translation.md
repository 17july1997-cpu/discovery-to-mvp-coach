# Threshold Translation: Phase 5 to Phase 7

Reference for Phase 7, Section 6 of the Discovery to MVP Coach. Read this when building
the pre-stated success criteria for the Manual MVP. It is the single home for the
translation procedure; do not re-derive it from memory.

## Why this is a translation, not an invention

Section 6 of the Manual MVP Plan is the pre-stated success criteria: the strong, mixed,
and weak signal thresholds that decide go / iterate / stop at the end of the pilot. These
are not invented at Phase 7. They are translated, condition by condition, from the 5
falsification conditions the user produced in Phase 5.

The reason matters. If the success criteria were invented fresh at Phase 7, the user could
quietly set them wherever the idea looks good. Inheriting them from Phase 5 means the
pilot is judged against the same bar the hypothesis committed to before any design work
started. Show the user this inheritance so the bar is auditable.

## The procedure

For each of the 5 falsification conditions, run this translation:

1. **Restate the condition at n=10.** A falsification condition is often written as a rate
   or a general threshold ("below 30% week-3 retention"). Restate it as a concrete count
   over the 10 pilot users ("fewer than 3 of 10 users active in week 3").

2. **Place it on the three-tier scale.** The falsification condition marks the boundary of
   the weak-signal zone: the hypothesis is wrong at or below this number. Define two more
   points above it.
   - **Weak signal**: at or below the falsification threshold. The hypothesis failed this
     condition.
   - **Strong signal**: the number that means this condition is clearly satisfied with
     room to spare. The user states it.
   - **Mixed signal**: the range between weak and strong. The wedge may be real but the
     design needs work.

3. **Collapse to a usable scorecard.** Five conditions, each with three tiers, is too much
   to act on. Group them: the pilot is a **strong signal** only if a stated majority of the
   conditions (for example, 4 of 5, the user decides) land in their strong zone and none
   land in weak. It is a **weak signal** if any 2 or more land in their weak zone. Anything
   else is a **mixed signal**. The user sets the exact grouping rule; you make them state
   it explicitly.

## Present it as a table

Show the translation as a table so the inheritance is visible and auditable:

| # | Phase 5 Falsification Condition | Restated at n=10 | Weak (<=) | Mixed | Strong (>=) |
|---|--------------------------------|------------------|-----------|-------|-------------|

Then write the grouping rule in one sentence below the table: "This pilot is a strong
signal if [rule], a weak signal if [rule], otherwise mixed."

## Do not conflate with kill conditions

Success criteria (this section) and kill conditions (Section 9) are different instruments.
Success criteria are evaluated ONCE, at the END of the pilot, and decide go / iterate /
stop. Kill conditions are tripwires evaluated DURING the pilot that stop it early when
something is clearly going wrong. See the Glossary in SKILL.md. Keep the two separate when
speaking to the user.
