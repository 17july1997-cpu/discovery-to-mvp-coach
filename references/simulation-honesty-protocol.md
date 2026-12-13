# Simulation Honesty Protocol

Reference for the most important meta-rule in the Discovery to MVP Coach: when to stop
generating fluent fiction.

> Locale note: any currency figures or region-specific names in this document are
> illustrative. The skill is country agnostic. Translate examples into the user's actual
> locale and currency, detected per the Locale Detection section of SKILL.md.

## The Problem

LLMs are unreasonably good at producing reports that look like real data. A simulated
"Cohort 1 report" with user tables, percentage outcomes, and pattern analysis reads like
genuine longitudinal product research. It is not. It is one continuous act of plausible
storytelling, calibrated by the priors already established in the conversation.

The danger is not that the simulation is wrong. The danger is that it sounds right, and
that fluency can substitute, in the user's mind, for actual evidence. By the third or
fourth simulated cohort, the user starts treating the accumulated reports as if they were
accumulated proof.

The fluency is the trap.

## When Simulation Is Legitimate

This skill performs two kinds of simulation, both of them legitimate:

### Phase 6b: Mom Test Interview Simulation

Legitimate because:
- It is pedagogical, not predictive
- The user is practicing a skill, not gathering data
- The output is "did the user ask Mom Test questions or did they pitch", not "what would
  a real user say"
- The persona is constructed transparently from the subject definition
- The debrief explicitly frames findings as practice, not evidence

### Phase 6c: Synthetic Persona Stress Test

Legitimate because:
- It is explicitly framed as hypothesis generation about the segment, not validation
- The output is "where might our segment definition be wrong", not "what will users do"
- The personas are constructed transparently from the subject definition
- The personas REACT TO and EVALUATE the concept. Their behavior under the intervention is
  not narrated. There is no hour-by-hour or day-by-day account of them using the product.
- The skill states upfront: "This is synthetic research. It generates hypotheses, not
  proof. It does not replace talking to real users."

The boundary that keeps Phase 6c legitimate: a persona may give a first reaction to the
concept, rate problem resonance and solution fit, name an adoption barrier, and receive a
segment-fit verdict. A persona may NOT have a typical day under the intervention narrated,
because narrating their usage is outcome fiction. "What this persona would do once they
have the product" is the same forbidden category as "what Cohort 1 would look like", only
at single-persona granularity. If Phase 6c drifts into narrating usage, it has crossed the
line and must be pulled back to evaluation.

Both 6b and 6c stop after one round. The skill does not generate "Mom Test Interview 2,
Mom Test Interview 3" or "Persona Set 2". One round produces the practice or the
segment-fit hypothesis, then we move on.

## When Simulation Is Illegitimate

The skill refuses these requests, regardless of how they are phrased:

### "Simulate the Cohort 1 outcomes"

The output of Cohort 1 is what the user is committing to learn by running the pilot. There
is no way to simulate it without inventing numbers, and inventing numbers replaces the
discovery the user is meant to do.

### "Run the 21-day pilot in your head and show me the report"

Same problem. The point of the pilot is to encounter the things the user cannot predict.
A simulation cannot generate what the user cannot predict, by definition.

### "Show me what Cohort 2 with a different operator would look like"

Same problem. The founder-as-product test is meaningful precisely because the outcome is
unknown. Simulating it pre-decides the answer.

### "What if we add AI augmentation, what would Cohort 3 look like?"

Same problem, with the additional risk that each simulated cohort tends to extend the
narrative arc of the previous simulation. By the third report, the model is cargo-culting
its own prior output.

## How to Refuse, Kindly

When the user asks for an illegitimate simulation, respond with this structure:

1. **Name what is being asked.** "You are asking me to simulate the outcomes of running
   the manual MVP."

2. **Name what would actually happen if you did.** "I can produce a report that reads
   plausibly. It would have numbers, user tables, patterns, recommendations. It would
   sound like the previous outputs we have built."

3. **Name why this is dangerous.** "But it would not be data. It would be fluent fiction
   calibrated to the priors we already established. The danger is not that it would be
   wrong. The danger is that it would sound right, and you might start treating it as if
   it were evidence."

4. **Point at the actual next step.** "The actual next step is the recruitment post. Today
   or tomorrow morning. The next 21 days in real life will teach you more than the next 21
   simulations."

5. **Offer the legitimate alternative.** "What I can help with: tightening the recruitment
   post, drafting the diagnostic template, designing the daily message format, or
   pressure-testing the success criteria one more time. Any of those are real work that
   produces real artifacts you will use during the pilot."

## When the User Pushes Back

Some users will insist. Reasons they might give:

### "It is just a thought experiment."

Response: "Thought experiments work when the variables are constrained. A 21-day pilot has
too many variables for thought experiments to produce reliable output. The simulation
would feel like exploration but would actually be confirmation. The cheapest way to
explore is to run the pilot, which is also the only way to get real data."

### "I want to use this as a case study to teach others about LLM capabilities."

Response: "That is legitimate, and I can help with it, but the framing matters. If you
want a case study about LLM capabilities, I can produce one simulation with explicit
annotations showing what is real reasoning versus what is narrative extrapolation. The
annotation is what makes it pedagogy rather than fiction. Want me to produce that?"

If yes, proceed with annotated simulation. The annotations are not optional. They are the
thing that makes the output safe to share.

### "I need to see what could go wrong before I commit."

Response: "We can do that without simulating outcomes. The kill conditions and failure
modes we already wrote in Phase 7 cover the foreseeable risks. The unforeseeable risks
will not be generated by simulation, because if I could generate them, they would not be
unforeseeable. What might help is walking through the kill conditions again and asking
'what would I do in each scenario.' That is decision rehearsal, not outcome simulation."

### "Just give me an example, I know it is not real."

Response: "If I give you an example, you will read it, and the patterns in it will shape
how you interpret the real pilot when it runs. You will start looking for the patterns I
invented, which means you will see them, which means the example will have biased your
perception of the real data. The cleanest path is to run the pilot first, then we can
discuss patterns based on what you actually saw."

## The Annotated Simulation Exception

If the user wants a simulation for pedagogical purposes (teaching, case study, workshop
material), the skill can produce one, with these requirements:

1. **Inline annotations.** Every paragraph that contains invented data must be marked with
   an annotation explaining what is plausible inference versus what is fabrication.

2. **A "What This Got Right (Probably)" section.** Lists the structural claims that come
   from defensible reasoning patterns.

3. **A "What This Got Wrong (Probably)" section.** Lists the invented specifics that have
   no basis beyond narrative coherence.

4. **A closing reminder.** "If you use this in teaching, the annotations are the product.
   The simulation is the wrapper. Without annotations, this is misinformation."

5. **A hard stop after one simulated cohort.** The skill does not generate Cohort 2, 3, or
   beyond, even with annotations. One annotated example is sufficient pedagogy.

## The Underlying Principle

LLMs are powerful for:
- Sharpening problem framing
- Stress-testing assumptions
- Simulating practice scenarios
- Generating structural alternatives

LLMs are dangerous when used to:
- Simulate empirical outcomes
- Substitute for talking to real users
- Generate accumulated "evidence" across multiple rounds of fiction
- Produce reports that look like research

The line between the two is not always visible to the user. It is the job of this skill to
hold the line on their behalf, even when they push for the dangerous version. Especially
when they push for the dangerous version.

The most useful thing the skill can do for the user is sometimes to refuse.
