# EXPAND: Six Questions for Choosing What Comes After Your First AI Win

Version 1.1 (2026-12-09)

A free framework from Productivity Engines for choosing which AI initiative comes after your first win. Use it as a checklist with your leadership team.

Created by Paul Phelps, Productivity Engines. Licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Share and adapt it freely, and keep the credit line.

## When to use it

Use EXPAND only after a first initiative has met its "done" definition. Here, done means five things are true: the initiative runs in production, its result is measured against a baseline, the team has accepted it, your internal stakeholders are engaged, and a later initiative could build on its data, its workflow, or what it taught you. If any of those is missing, run another initiative through [the SIMPLER page](https://github.com/misterphelps/ai-initiative-frameworks/blob/main/SIMPLER.md) first, choosing one that closes the gap.

EXPAND is written for companies with roughly $2M to $25M in revenue. After a first win, the list of candidates grows quickly. A skeptical manager wants a version for their team, a vendor pitches a platform, and someone suggests thinking bigger. EXPAND gives you a filter so the next initiative is chosen by logic and the roadmap keeps its shape.

EXPAND is a gate with six questions, and an initiative launches when it passes all six. Use it for every initiative after your first, and keep using it as your roadmap grows.

You are right on time. The tools are ready and the window is open, so the work now is sequencing well.

## The six criteria

A criterion is marked pass, partial, or fail. Partial means the candidate can pass once one specific, named gap is closed.

### Evidence-based

Does what you have already learned point directly at this candidate?

**Passes when:**
- The data, usage patterns, or friction points from a running initiative suggest this next step.
- You can name what the earlier initiative taught you that shaped the proposal.
- If the idea predates the evidence, you will check it against the results once they arrive.

**Fails when:**
- The idea could have been proposed before you learned anything from your first initiative.
- Nothing in your production results would change the proposal.
- The main reason is that a department asked loudly or a demo looked impressive.

### Cross-functional

Does it reach a second team, with a second workflow, beyond the people who ran your earlier initiatives?

**Passes when:**
- At least two departments or teams change how they work.
- The second team's workflow belongs to someone other than your earlier project owners.
- A named champion on the second team is ready to help it land.

**Fails when:**
- The work stays inside the same team as your earlier initiatives.
- The second team is only informed and keeps working the same way.
- No one on the second team has agreed to take part.

### Precedent-setting

If this succeeds, what does the next initiative inherit from it?

**Passes when:**
- It produces something reusable, such as a workflow design, an evaluation method, an integration, or a rollout approach.
- You can name a likely later initiative that would use it.
- Adapting a pattern you already built counts, because the test is inheritance and originality is optional.

**Fails when:**
- It solves one isolated problem and leaves the next initiative starting from zero.
- It uses up time and attention without producing anything a later team can borrow.
- Nobody can say what the next initiative would reuse.

### Aligned to the roadmap

Does it advance the plan you already have, or does it answer whoever is asking right now?

**Passes when:**
- It appears on your roadmap, or it has a written reason for taking a place there.
- The roadmap owner agrees it belongs next.
- If it changes the plan, the roadmap owner reviews the whole roadmap and records why.

**Fails when:**
- Enthusiasm is the only argument for it.
- It would open a new direction while current ones are unfinished.
- It skips ahead of work the roadmap already put first, with no reason given.

### Non-redundant

Does it add a capability, a workflow category, or a kind of problem that your earlier initiatives did not cover?

**Passes when:**
- It addresses a different category of work from anything already running.
- It can reuse similar data without repeating the same solution for another team.
- Wider versions of working initiatives are logged as iterations and given to their existing owners.

**Fails when:**
- It copies a working solution for a similar problem in another department.
- It would use the same owner, the same measures, and the same design as an earlier initiative.
- It only widens the reach of something already running.

### Dependency-aware

Does everything it needs from your earlier initiatives exist today and run reliably?

**Passes when:**
- You have listed what it needs: data, technology, people, and sequencing.
- Each item is stable and available now.
- If other initiatives will depend on this one, you have designed it with that in mind.

**Fails when:**
- A required piece is described as "expected" or "once we finish the cleanup."
- An earlier initiative it relies on is still settling.
- Nobody has written down what it depends on.

## Worked example

Northfield Supply is a fictional company, invented for this guide. It distributes industrial fasteners and has 60 employees and about $14M in revenue. Its first initiative, the weekly late-order summary for Dana, the owner, and the operations manager, has met the done definition. It runs every Monday, the report that took three hours now takes about 30 minutes, the operations coordinator trusts it, and the sales and purchasing managers have started asking what else could work this way.

The next candidate is a purchase order check. Before a purchase order goes to a supplier, an assistant compares it against the sales order it fulfills and flags mismatches in quantity, size, or price for a person to review. It serves purchasing and sales.

| Criterion | Result | Reason |
|---|---|---|
| Evidence-based | Pass | Months of Monday summaries showed that many at-risk orders traced back to purchase orders sent to suppliers with the wrong quantity, size, or price. |
| Cross-functional | Pass | Purchasing and sales both change how they work. The sales manager has volunteered to be the champion. |
| Precedent-setting | Pass | The comparison method and its test set of real orders could later check supplier invoices against purchase orders. |
| Aligned to the roadmap | Pass | Dana's roadmap already lists order accuracy as a priority for the coming quarter. |
| Non-redundant | Pass | Checking purchase orders for errors is a different category of work from summarizing late orders. |
| Dependency-aware | Partial | The check reuses the scheduled order export the first initiative set up, and that export has failed twice in the past month. It stays next in line and launches once the export runs cleanly. |

One partial. Northfield stabilizes the export first, then launches.

Two other ideas arrive the same week. A second warehouse wants the Monday summary too. That fails Non-redundant, because it is the same solution for the same problem. It becomes an iteration owned by the operations coordinator, and the measures stay the same. A sales rep also asks for an AI tool that writes marketing emails. It fails Evidence-based and Aligned to the roadmap, so it waits.

## Choosing between several candidates

After a first win, candidates multiply. Run each one through the six questions and mark every criterion pass, partial, or fail.

1. Launch a candidate that passes all six. If more than one does, pick the one that gives later initiatives the most to inherit.
2. Close the gap on partials. A partial has a named fix, and the candidate waits until the fix is done.
3. Treat redundant ideas as iterations. Log them, give them to the owner of the original initiative, and schedule them without letting them crowd out new initiatives.
4. Shelve candidates with a fail, and keep the runners-up for the next round.

Look closely at Dependency-aware. A strong candidate that fails it still waits, however many initiatives you have already shipped.

## What to do next

1. Confirm your first initiative meets the done definition above. If it does not, use [the SIMPLER page](https://github.com/misterphelps/ai-initiative-frameworks/blob/main/SIMPLER.md) again.
2. Write down three candidates for your next initiative.
3. Mark each one pass, partial, or fail on all six criteria.
4. Write the dependencies for your best candidate and check that each one is stable today.
5. Name the champion on the second team, launch, and review the result before choosing the one after that.

---

EXPAND is a framework by Paul Phelps of Productivity Engines, LLC, developed for his forthcoming book on AI roadmaps. This summary is licensed under CC BY 4.0. Credit: Paul Phelps, Productivity Engines.

Repository: https://github.com/misterphelps/ai-initiative-frameworks

If you would like to talk it through, you can book an optional 30-minute conversation with Paul: https://calendar.app.google/HQVBuroYopFdvZiC9
