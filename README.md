# Ricard Albamonte Soler: AI evaluation portfolio

Electrical Engineering graduate (UPC, 2026). Native Spanish (Spain) and Catalan, fluent written English. I check AI output against ground truth: code can run perfectly and still give the wrong answer.

Looking for remote freelance or contract work in AI training and LLM response evaluation (STEM, engineering, Spanish and Catalan). Based in Spain (CET), available 10–40 hours a week.

[LinkedIn](https://www.linkedin.com/in/ricard-albamonte-soler)

---

## 1. LLM response evaluation and benchmarking

[llm-eval/](llm-eval/README.md)

- **Prompts:** 30, each with a known correct answer:
  - 10 electrical engineering, physics and maths problems
  - 10 futures-trading and risk-maths questions
  - 10 Spanish (Spain) and Catalan language tasks
- **Models:** ChatGPT and Gemini (free tiers) and Claude Opus 5.5 (Pro plan), one answer per prompt in a fresh chat.
- **Scoring:** a 1–5 rubric on six criteria. Each response gets a written justification and is tagged with an error type from a fixed list.
- **Results:** all three models got all 30 final answers right; the differences were in the explanations and unrequested extras. Mean scores (1–5): Claude 4.97, Gemini 4.95, ChatGPT 4.92. Language tasks were the weakest block for every model.

[![Mean score by topic block](llm-eval/figures/mean_by_block.png)](llm-eval/README.md)

## 2. Catching bugs in AI-generated Pine Script

[pine-script-case-study.md](pine-script-case-study.md)

This case study covers logic errors I found in AI-written TradingView indicators: the code compiled and ran, but the numbers were wrong.

## 3. Final degree project (UPC): solar-panel tilt mechanism

[UPCommons, open access](https://upcommons.upc.edu/entities/publication/fd08b0a5-8c9d-4d2c-a6f8-b4aba9d0bdaf)

The project is a mechanical system that changes the tilt of residential solar panels.

- **Design:** a linear actuator with LDR light sensors, designed in SolidWorks.
- **Structural simulations:** checks against weight, wind and snow loads.
- **Analysis:** energy gain and cost compared with fixed installations.

## 4. Personal tools (built with AI coding assistants)

These are personal projects, not professional employment. I built them with Claude Code and reviewed, tested and debugged the output myself.

- **Kaizen Journal:** a trading journal web app (Next.js, TypeScript).
  - Imports trades and calculates P&L and statistics.
  - Covered by an automated test suite of about 770 tests.

- **Local AI stack:** local LLMs (Qwen via Ollama) on a 4 GB consumer GPU.
  - Connected to coding tools and a private Telegram bot.
  - No cloud APIs.
- **n8n automations:** self-hosted workflows that schedule and publish short video clips.
- **Clip pipeline:** a Python pipeline that cuts long videos into short vertical clips.
  - It follows each campaign's written rules.
  - Every batch goes through an automatic QA check before it's published.

## Certifications

- OpenAI: Evaluate AI Applications
- Google: Evaluate Generative and Agentic Systems
- Anthropic: AI capabilities and limitations
