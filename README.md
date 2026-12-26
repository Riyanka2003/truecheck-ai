# TrueCheck AI

**A context-aware pre-sales reasoning layer for D2C e-commerce.**  
*Working Prototype & Proposal for BiteSpeed's AI Website, WhatsApp & Instagram Agents.*

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://truecheck-ai-eppphuxa82ygz6euzzmr6v.streamlit.app/)
[![GitHub Repo](https://img.shields.io/badge/Code-GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Riyanka2003/truecheck-ai.git)

- **Live Demo:** https://truecheck-ai-eppphuxa82ygz6euzzmr6v.streamlit.app/
- **Repository:** https://github.com/Riyanka2003/truecheck-ai.git

---

## 1. The Problem

Static product pages already display basic policies (7-day return, delivery date, shipping fee). Shoppers don't abandon carts because they can't read those—they drop off because of **unstated, situational doubts** that basic FAQ bots can't answer:

- **Incomplete specs:** A listing says *"100% Cotton Canvas"* or *"10% Vitamin C"*, not whether it handles monsoon rain, warm washes, or sensitive skin.
- **Language friction:** Non-English D2C buyers hesitate to ask detailed questions on English-only widgets.
- **Trust gap:** Generic bots either say *"I don't know"* or hallucinate brand guarantees, leading to abandoned tabs or avoidable returns.

---

## 2. The Solution

**TrueCheck AI** is a lightweight, context-aware pre-sales reasoning layer built as a working **Streamlit + Gemini API** prototype. Instead of repeating static FAQs, it answers unstated doubts in the shopper's own language and enforces **source-labeling guardrails** so it never invents a brand claim.

### Core Flow
```text
Shopper Question (English / Hinglish / Hindi / Bengali)
        ↓
Cross-checks: Listing Specs + Material Science Knowledge + Verified Buyer Reviews
        ↓
Structured Reply + Truth Label + Confidence Score
