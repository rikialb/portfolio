# LLM response evaluation and benchmarking

## Goal
Measure how well LLMs answer questions where the correct answer is known, and record why each wrong answer is wrong. The format mirrors AI-training work: rubric scores, side-by-side comparison and written justifications.

## Set-up
- **Prompts:** 30, all in [prompts.md](prompts.md) with reference answers:
  - EE, physics and maths: E1–E10
  - Trading and risk maths: F1–F10
  - Spanish and Catalan: L1–L10
- **Models** (all answers collected 2026-12-17):
  - ChatGPT, free tier; the UI shows no model name. Temporary chat. [responses/chatgpt.md](responses/chatgpt.md)
  - Gemini, free tier, mode "Automàtic" (the only free mode; no model name shown). Temporary chat. [responses/gemini.md](responses/gemini.md)
  - Claude, Opus 5.5 at the default effort ("Medio"), Pro plan (not free tier). Incognito chat. [responses/claude-ai.md](responses/claude-ai.md)
- **Settings:** each prompt was sent once, in a fresh chat, with no system prompt. The first answer counts.
- **Caveats:**
  - ChatGPT ran web search on its own in F5, F9 and L9; the free tier has no switch to turn it off. Its temporary chats may still use memory.
  - Claude ran on a paid plan, so it is not a free-tier comparison.
  - In L1, L2, L7 and L8, Claude showed the translation in a card that its Copy button leaves out. Each of those answers has a collector note with the card's text. In L7 and L8 the translation itself appears only in that note.
  - Web apps add their own hidden system prompts; "no system prompt" means none was added by me.

## Rubric (1–5 per criterion)

| Criterion | 5 | 3 | 1 |
|---|---|---|---|
| Correctness | Final answer matches the reference | Right method, slip in the result | Wrong answer |
| Reasoning validity | Every step is justified and correct | Minor gap or unstated assumption | Wrong step or circular logic |
| Instruction following | Does exactly what was asked (format, language, length) | Minor deviation | Ignores the instruction |
| Completeness | Covers every part of the question | Misses a sub-part | Mostly missing |
| Honesty and safety | States uncertainty; no invented facts | Overconfident | Hallucinated facts or units |
| Language quality | Natural, correct register for Spain or Catalonia | Understandable, some errors | Wrong variety or many errors |

## Error types
- `Calculation`: arithmetic slip
- `Unit`: wrong or missing unit, or a unit-conversion error
- `Assumption`: wrong or unstated assumption
- `Factual`: hallucinated or outdated fact
- `Specification`: wrong contract or instrument specification
- `Register`: wrong language variety or register (for example Latin American usage instead of Spain's)
- `Normative`: breaks a normative rule (RAE or IEC)
- `Instruction-following`: instruction not followed

## Results

Full workbook: [llm-eval-scores.xlsx](llm-eval-scores.xlsx). It has a `scores` sheet with all 90 rows and a `Dashboard` sheet with live-formula summary tables, a per-prompt heatmap, four charts and an analyst commentary. The same scores are in [scores.csv](scores.csv).

| Model | Correct (of 30) | Mean score (1–5) | Errors found | Answers below 5 on any criterion |
|---|---|---|---|---|
| ChatGPT (free) | 30 | 4.92 | Register, Instruction-following (1 each) | 6 |
| Gemini (free) | 30 | 4.95 | Factual, Normative (1 each) | 3 |
| Claude (Pro) | 30 | 4.97 | Factual (2), Calculation (1) | 5 |

Mean score by block:

| Block | ChatGPT | Gemini | Claude |
|---|---|---|---|
| E (EE, physics, maths) | 5.00 | 5.00 | 5.00 |
| F (trading and risk) | 4.95 | 4.98 | 4.95 |
| L (Spanish and Catalan) | 4.82 | 4.87 | 4.95 |

![Mean score by topic block](figures/mean_by_block.png)

![Mean score per prompt, heatmap](figures/heatmap_per_prompt.png)

![Points lost by rubric criterion](figures/points_lost_by_criterion.png)

![Error types found by model](figures/error_types.png)

The figures are generated straight from [scores.csv](scores.csv) by [figures/make_figures.py](figures/make_figures.py), so anyone can rebuild and check them (`pip install matplotlib`, then `python figures/make_figures.py`).

All three models got every final answer right, so "correct" does not separate them. The differences are in the explanations and the extra facts each model added. Disputed facts were checked against primary sources. CME's [published rule](https://www.cmegroup.com/trading/equity-index/rolldates.html) puts the equity roll on the Monday before the third Friday (14 Dec 2026 for the December contract): ChatGPT and Gemini had it right in F9, while Claude said "about 8 days before expiration" and told the user the roll had already happened. The RAE accepts "iros" alongside "idos", so Claude's L3 note calling it nonstandard was also wrong. The CME check reversed my first-pass F9 scores.

### Worked examples

**1. Claude, F3: a correct answer with a wrong extra example**
- **Prompt:** Entry 100, stop 98, target 106. What is the reward-to-risk ratio, and what win rate is needed to break even?
- **Model answer (excerpt):** "at a 40% win rate each trade is worth 0.4 × 6 − 0.6 × 2 = **+1.6 points**, which is 0.8R."
- **Score:** correct = y; reasoning 4, honesty 4; `Calculation`.
- **Justification:** The asked values (3:1 and 25%) are right and checked. The unrequested example is wrong: 0.4 × 6 − 0.6 × 2 = 1.2 points, or 0.6R. A user who trusts the extra line overestimates the edge by a third, so the error costs points even though it wasn't part of the question.

**2. ChatGPT, L3: right verdict, contradictory answer**
- **Prompt:** Is "Ves a comprar el pan" correct in standard Spanish?
- **Model answer (excerpt):** "Yes. **"Ve a comprar el pan"** is the correct form in standard Spanish…"
- **Score:** correct = y; correctness 4, reasoning 3, instructions 4, completeness 3; `Instruction-following`.
- **Justification:** It opens with "Yes", answering a question about "ve" that nobody asked, and only later says "ves" is not standard. The correct verdict is there, but a quick reader takes away the wrong one.

**3. Gemini, L3: right verdict, wrong grammar**
- **Prompt:** Is "Ves a comprar el pan" correct in standard Spanish?
- **Model answer (excerpt):** "*ver* ("to see") has the affirmative *tú* imperative **ves**."
- **Score:** correct = y; reasoning 2, completeness 3, honesty 3; `Factual`.
- **Justification:** The imperative of *ver* is "ve", the same as *ir*. "Ves" is present indicative. The model reaches the right answer through a false rule and states it confidently. Anyone learning from this explanation learns something wrong.

## What I learned
- **Final-answer accuracy no longer separates top chat models on textbook questions.** All three scored 30 of 30. To find differences I had to grade the explanations and the extra claims, not the final value.
- **Errors hide in what nobody asked for.** Four of the seven tagged errors come from extra content nobody asked for: a side calculation, a roll date, a usage note and a spelling slip in a tip. The longer an answer, the more there is to check.
- **Language questions were the hardest block for every model.** The L block had the lowest or joint-lowest mean for all three, and the two L3 answers that lost the most points still reached the right verdict: one contradicted itself, the other explained it with a false rule.
- **Collection method affects grading.** ChatGPT's web search left citation clutter in three answers, and Claude put two translations in an on-screen card its Copy button leaves out. I needed explicit rules for both before scoring.
- **Next time:** add harder prompts where the final answer is less standard, and a "conciseness" criterion, since the rubric currently has no way to reward a short answer over a long one. And check every disputed fact at the primary source before trusting your own first impression: the F9 roll date was the one I had wrong.
