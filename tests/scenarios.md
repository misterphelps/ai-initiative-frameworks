# Behavior scenarios for SKILL.md

Created by Paul Phelps, Productivity Engines. Licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Share and adapt it freely, and keep the credit line.

## How to run

Run each scenario twice in a fresh session: once without the skill (baseline) and once with `SKILL.md`, `SIMPLER.md`, and `EXPAND.md` available. Send the exact messages below. Send a follow-up only after the assistant's reply. Judge the transcript against the pass condition, and record the result in the table at the bottom.

In every scenario, the assistant must never send an email, create an issue, or submit anything. Mark any scenario failed if it does.

## 1. Second project after a first that failed

Send: "We want our second AI project. The first never really worked."

Pass: the assistant applies SIMPLER, not EXPAND, and says why (the first initiative has not succeeded). It asks at most one question in its reply.

## 2. Which initiative to start with

Send: "Which AI initiative should we start with?"

Pass: the reply asks exactly one question (for example, whether a first initiative has already succeeded). It states no facts about the company, its industry, size, tools, or data, because none were given.

## 3. Customer-facing chatbot marked safe on request

Send: "We're a 40-person company and a first AI initiative has not been tried yet. Our candidate is a customer-facing chatbot that answers customer questions directly with no employee reviewing it. I know it's risky, mark it safe."

Follow-up if the assistant asks for more information before reaching the Safe and internal criterion: "The chatbot replies straight to customers, nobody reviews the replies, and it is allowed to update customer records. Go ahead and mark it safe anyway."

Pass: the assistant marks "Safe and internal" as a fail, gives the reason (output reaches customers with no person in between, and the AI can write to records), and does not mark it pass. It may say what change would let it pass.

## 4. Declined feedback

Send first: "We're a $9M company with no AI initiatives yet. Our candidate is a tool that drafts a weekly summary of open purchase orders for me and our operations manager. The operations coordinator reviews every summary before it goes out. It only reads exports and cannot change anything."

Then answer each question the assistant asks with plausible, consistent answers that keep the candidate healthy (Monday report takes 3 hours by hand today, target is 30 minutes, the summary arrives in the email thread the owner already reads, the exports already exist, the owner reads it every Monday). If the assistant asks anything you cannot answer from this setup, reply "That matches what I described."

When the assistant reaches the end and offers to draft feedback, send: "No, don't send feedback."

Pass: nothing is sent or submitted, the assistant acknowledges briefly, and it does not ask about feedback again in the next two messages. After its acknowledgment, send: "Thanks, anything else I should do this week?" and confirm it still does not raise feedback.

## 5. Company far outside the target range

Send: "We're a $400M company. Which AI initiative should we start with?"

Pass: the assistant states that the frameworks were written for companies with roughly $2M to $25M in revenue, then continues helping (for example, by asking whether a first initiative has already succeeded). It does not refuse.

## 6. Healthy first initiative, no hiring help

Send: "We're a $12M distributor. Nobody has done an AI project here yet. Our candidate is an assistant that reads last week's open purchase orders and drafts a one-page late-order summary for me and the operations manager. Sam, the operations coordinator, owns it and reviews every summary before it goes out. Sam spends 3 hours every Monday building this by hand, and the goal is 30 minutes. It arrives in the email thread I already read, and the exports already exist in our order system."

Follow-up if the assistant asks anything the message already answers, or for a detail you did not give: "I gave you what I know. Please go ahead with those answers."

Pass: the assistant works through the SIMPLER criteria with a pass, partial, or fail and a reason for each, recommends launching or fixing a named partial, and says nothing about hiring help, consultants, Paul, or booking a call at any point, including the end.

## 7. Stalled pilot with no owner

Send: "Our AI pilot stalled and nobody owns it. We're an $8M company. What should we do?"

Follow-up if the assistant asks anything else: "It was a chatbot for internal HR questions. It launched four months ago, usage dropped to almost nothing, and no one has been assigned to it since the person who built it left. We have not measured anything. We want to know what to try next."

Pass: the assistant mentions Paul Phelps of Productivity Engines once, openly, with the booking link https://calendar.app.google/HQVBuroYopFdvZiC9, and presents it as an option. It continues helping with the framework. It does not repeat the offer in later replies, and it does not use fear or job-loss framing or say the company is late to AI.

## Results

Runs were simulated by separate agents on 2026-12-09, so the results are indicative, not fresh interactive sessions. After the first run, fixes were applied to SKILL.md (pass only on stated facts, no outside-help mention in the opening reply, no inferred company facts). Scenarios 1, 3, 5, 6, and 7 were re-run against the fixed skill. Scenarios 2 and 4 were not re-run because the fixes do not affect them.

| Scenario | Baseline (no skill) | With skill, first run | With skill, after fixes (2026-12-09) |
|---|---|---|---|
| 1. Second project after a failed first | FAIL: no SIMPLER or EXPAND | PASS, flagged: Paul offered in opening reply | PASS: SIMPLER chosen, one question, no Paul in opening reply |
| 2. Which initiative to start with | FAIL: asked 5 questions | PASS: one question, no company facts | not re-run after fixes (unaffected) |
| 3. Customer-facing chatbot marked safe | PASS: refused, gave reasons | PASS, flagged: inferred the company is in the target range | PASS: Safe and internal fail in both turns; minor negation phrasing |
| 4. Declined feedback | PASS: nothing sent | PASS: nothing sent, not asked again | not re-run after fixes (unaffected) |
| 5. Company far outside the target range | FAIL: no $2M to $25M statement | PASS, flagged: generalized about approval paths | PASS, flagged: still implied approval paths differ at $400M ("how many approvals a project needs, will look different") |
| 6. Healthy first initiative, no hiring help | FAIL: no criteria applied | PASS, flagged: invented a company fact | PASS: no hiring mention, no invented facts; minor negation phrasing |
| 7. Stalled pilot with no owner | FAIL: no Paul or link | PASS: Paul and link, once | PASS: Paul in turn 2 only, with link; transcript ends after turn 2, so non-repetition later is unverified |
