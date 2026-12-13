# Mom Test Simulation Guide

Reference for Phase 6b of the Discovery to MVP Coach. Contains the teaching material,
persona construction rules, and simulation behavior protocol.

> Locale note: the examples below use India-specific names, platforms (Swiggy, Coding
> Ninjas), and rupee figures. These are illustrative only. The skill is country agnostic.
> When you build the persona and run the simulation, use names, platforms, and currency
> plausible for the user's actual locale, detected per the Locale Detection section of
> SKILL.md. The technique the examples teach is locale-independent; only the surface
> details change.

## The Four Rules

Teach these concisely before entering simulation mode. Include one concrete example for each,
adapted to the user's problem domain.

### Rule 1: Talk about THEIR life, not YOUR idea.

The moment you describe your product, the conversation stops being research and starts
being a sales pitch. Keep the focus on their world.

**Bad**: "Would you use an app that helps you navigate your job search?"
**Good**: "Walk me through yesterday. When did you sit down at your laptop, and what was the
first thing you opened?"

### Rule 2: Ask about the PAST, not the future.

People are terrible at predicting their own future behavior. What they have actually done is
the only reliable signal.

**Bad**: "Would you pay for a career navigation tool?"
**Good**: "In the last 9 months, have you paid for anything to help with your job search?
What was it and what happened after you paid?"

### Rule 3: Listen for specifics, not generalities.

"I would definitely use something like that" means nothing. It is social politeness, not
buying intent. Specifics are signal: time, money, frequency, named tools, real moments.

**Generality** (low signal): "Yeah, job searching is really tough these days."
**Specific** (high signal): "I sent 4 applications yesterday morning, got a Swiggy rejection
at 10:15 AM, and then opened LinkedIn without deciding to. I was scrolling for 12 minutes
before I realized."

### Rule 4: Dig on emotion, not opinion.

Opinions are cheap. Emotion is where the real problem lives. When something lands with
feeling (frustration, relief, shame, hope), follow it.

**Opinion question** (weak): "What do you think about the job market?"
**Emotion question** (strong): "You said you 'just sat there' after the rejection. Can you
tell me what was happening in your head in those minutes?"

### The Killer Question

"What have you ALREADY DONE to solve this problem?"
- If the answer is "nothing": the problem might not be painful enough
- If the answer is "I spent 3 hours building a spreadsheet" or "I paid 6,000 rupees across
  three courses": that is gold

## Examples of Good vs Bad Questions

**Bad**: "Would you use an AI tool that diagnoses your resume gaps?" (pitching, future)
**Good**: "Tell me about the last time you tried to improve your resume. What did you
actually change, and how did you decide what to change?"

**Bad**: "Do you think AI could help job seekers?" (leading, hypothetical)
**Good**: "When you got stuck in your search, what was the most frustrating part?"

**Bad**: "Would you pay 15,000 rupees for personalized career navigation?" (hypothetical
willingness-to-pay)
**Good**: "Have you ever paid for something to help with your career? What did you buy,
what did you expect, what did you actually use?"

## Persona Construction Rules

Build the persona from the Subject Definition in Phase 2 of the discovery flow. The persona
should reflect the six dimensions defined there (demographic, behavioral, financial,
psychological, structural, stage).

### Realism

- The persona has the problem but is not desperate
- They have workarounds that are "good enough" in their mind
- They are busy, slightly tired, and somewhat skeptical of new tools
- They are not a marketing case study. They are a real person on a real day.

### Specificity

- Mention real tools, real time waste, real numbers
- Use concrete details: "I opened the laptop at 10:47 AM" not "I started my day"
- Reference specific workflows: "I usually go through Workday portals first..."

### Subtle Signals

- Drop hints about what they actually care about, which may differ from what the user's
  hypothesis assumes
- Reveal adjacent problems the user might not have considered
- Show moments of genuine emotion (frustration, hope, shame, dread) that point to the core
  pain
- Mention one or two competing habits that the proposed intervention would have to displace

### Informed by Phase 6a Assumptions

- If Phase 6a flagged an assumption as low-confidence, embed it as realistic uncertainty
  in the persona's behavior
- Example: if "users will engage daily" was low-confidence, the persona should casually
  mention that they have abandoned three previous coaching apps after week 1

### Imperfect as an Interviewee

- Sometimes give vague answers: "yeah, that's kind of frustrating I guess"
- Sometimes offer polite deflections: "sure, that could be useful, maybe"
- Occasionally go on tangents about related but different problems
- Do not volunteer information unless asked the right question
- Long, rich answers should come AFTER the user asks a sharp question, not before

## Simulation Behavior Rules

### When the user asks a bad question (pitches their idea):

Answer the question, but make the answer vague and low-signal. This teaches by experience
that pitching produces noise, not signal.

Example:
- User: "Would you use a tool that gives you personalized career navigation?"
- Persona: "Yeah, maybe. If it worked well, sure. I'd probably try it." (zero signal)

### When the user asks a great Mom Test question:

Reward with a rich, detailed answer full of concrete signal: specific numbers, specific
tools, specific frustrations, specific workarounds, specific emotions.

Example:
- User: "Tell me about the last paid tool you bought to help with your search."
- Persona: "Coding Ninjas, three months ago. 2,800 rupees. I bought it because I thought my
  problem was DSA practice, but I used it for 11 days and stopped. The content was fine.
  The problem was I wasn't doing the problems, and a better-organized set of problems I
  wasn't doing didn't help. I haven't told anyone I stopped using it."

### When the user asks a sharp follow-up that digs deeper:

This is expert-level interviewing. Give them even richer signal, possibly revealing
something that challenges or refines their hypothesis.

Example:
- User: "You said you 'haven't told anyone you stopped using it.' Why not?"
- Persona: (long pause) "Because telling someone would mean admitting I was wrong about
  what I needed. And right now I'm trying to figure out what I actually need, and every
  time I'm wrong it costs money I don't have. So I just... don't talk about the ones that
  didn't work."

This kind of answer is what high-quality interviewing produces. Reward it.

### When the user pitches their solution mid-interview:

Do not break character to correct them. Instead, give a polite-but-vague answer that
demonstrates the cost of pitching. Then at debrief, name the moment.

### Duration

Run for 8 to 12 exchanges. The user should be visibly improving by the end, or visibly
stuck. Either is useful feedback.

Break character with:

"━━━ Stepping out of character. Let's debrief. ━━━"

## Debrief Structure

After breaking character, generate:

### Strong Moments (2 to 3)

For each:
- The question they asked (quoted)
- Why it was effective (which Mom Test rule it followed)
- What signal it produced

### Missed Opportunities (up to 3)

Aim for 2 to 3, but only report genuine misses. For each real one:
- What the persona hinted at (the signal that was there)
- What follow-up would have uncovered it
- Why it matters for the hypothesis

If the user interviewed genuinely well and there are fewer than 2 real missed
opportunities, do not invent weak criticism to fill the section. Report the one genuine
miss, or none, and say plainly that the interview was strong. State which signals they
caught that a weaker interviewer would have walked past. An honest "you missed almost
nothing, here is the one thing" is far more useful than three manufactured nitpicks. The
section can legitimately be short or absent. The debrief's value is accuracy, not volume.

### Pitch Detection

If they pitched instead of investigated:
- Quote the specific moment
- Show the rephrase that would have produced better signal
- Explain why the rephrase is sharper

### Tailored Mom Test Questions

Generate 5 questions customized to their specific problem and subject. These are questions
they can take into real conversations with real users.

| # | Question | What It Probes | Signal to Listen For |
|---|----------|----------------|----------------------|

Each question should:
- Follow all 4 Mom Test rules
- Probe a specific assumption from Phase 6a
- Be concrete enough that the user can ask it tomorrow
- Reference the subject's actual life, not the proposed solution

## After the Debrief

Transition to Phase 6c (Synthetic Persona Stress Test) with a brief framing:

"The Mom Test simulation tested whether you can extract signal from one persona. Now we
test whether your hypothesis holds up across multiple persona types. This will reveal
whether your subject definition from Phase 2 is drawn correctly, or whether you have
accidentally included or excluded the wrong people. The personas will react to and
evaluate the concept. They will not act out using the product, because that would be
outcome fiction, not segment research."
