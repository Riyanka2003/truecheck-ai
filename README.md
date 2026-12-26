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

The 4 Truth Labels (Guardrail)
Brand Claim — Explicitly stated in official listing specs
General Material Knowledge — Standard properties of the listed material/ingredient
Buyer Review Consensus — Backed by verified buyer feedback
Not Verified (Insufficient Data) — Flags uncertainty instead of guessing
3. Live Prototype Features
3 D2C Demo Catalogs: Everyday Canvas Tote Bag, Daily Glow Vitamin C Serum, and Straight-Fit Cotton Kurta—each loaded with realistic incomplete specs and mixed buyer reviews.
Multilingual Support: Automatically detects and replies in the shopper's language/script (tested with English, Hinglish, Hindi, and Bengali queries).
Structured Output (Pydantic): Guarantees consistent JSON responses containing:
direct_answer
truth_label
reasoning_and_source
confidence
query_category
Brand Insights Log (Missing PDP Tracker): Automatically logs every unstated question (Material/Durability, Wash Care, Fit/Sizing, Skin/Safety) into a live table so brand PMs know exactly what details to add to their product pages.
4. Business & User Impact
For Shoppers	For D2C Brands (BiteSpeed ROI)
Answers doubts in 3 seconds without scrolling through 200+ reviews	Higher pre-sales query resolution & add-to-cart conversion
Natural interaction in regional languages & Hinglish	Expands reach beyond English-speaking Tier-1 buyers
Honest expectations before checkout (Brand Claim vs. Material Fact)	Fewer "not as expected" and care-damage returns
5. Tech Stack & Deployment
Frontend & Hosting: Streamlit (deployed on Streamlit Community Cloud; API key secured server-side via st.secrets)
LLM & Guardrails: Google Gemini API (gemini-3.5-flash-lite) with Pydantic structured schema enforcement (temperature = 0.2 for factual consistency)
Phase 2 Roadmap: Connect directly to live Shopify catalogs + WhatsApp/Instagram webhooks via BiteSpeed's existing agent layer, plus automated weekly digest alerts for brands' top missing PDP questions.
6. My Contribution
Identified the gap between static listing text and actual pre-purchase hesitation (vs. repeating return/shipping policies).
Designed the Truth Label guardrail to eliminate hallucinations and build buyer trust.
Built, structured, and deployed the end-to-end TrueCheck AI prototype and brand analytics tracker.
[cite: 1, 2]
