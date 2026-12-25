import os
import json
import streamlit as st
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

# --- Page Config ---
st.set_page_config(page_title="TrueCheck AI | Pre-Sales Assistant", page_icon="🔍", layout="wide")

# --- Structured Output Schema (Enforces the Truth Label Guardrail) ---
class TrueCheckResponse(BaseModel):
    detected_language: str = Field(description="Language of the user's question (e.g., English, Hinglish, Hindi, Bengali).")
    direct_answer: str = Field(description="Clear, honest, direct answer in the SAME language the user asked.")
    truth_label: str = Field(
        description="Must be one of: 'Brand Claim', 'General Material Knowledge', 'Buyer Review Consensus', or 'Not Verified (Insufficient Data)'."
    )
    reasoning_and_source: str = Field(
        description="Brief explanation of WHERE this answer came from (listing specs vs. general material properties vs. review evidence)."
    )
    confidence: str = Field(description="High, Medium, or Low")
    query_category: str = Field(description="One of: Material/Durability, Wash Care, Fit/Sizing, Skin/Safety, Policy, Other.")

# --- Mock D2C Product Data (What sits in Shopify/BiteSpeed catalog) ---
PRODUCTS = {
    "Everyday Canvas Tote Bag": {
        "brand": "UrbanWeave",
        "price": "₹899",
        "listing_specs": {
            "Material": "100% Cotton Canvas (12 oz)",
            "Dimensions": "15 x 13 x 4 inches",
            "Closure": "Magnetic snap button",
            "Return Policy": "7-day easy return",
        },
        "reviews": [
            "Looks great and holds my 14-inch laptop easily, straps feel strong.",
            "Color bled slightly during my first wash in warm water, stick to cold wash.",
            "Not great for heavy monsoon rain, water soaked through after 10 mins.",
            "Perfect for college, magnetic button is a bit loose when the bag is overstuffed."
        ],
    },
    "Daily Glow Vitamin C Serum (30ml)": {
        "brand": "ClearSkin Lab",
        "price": "₹549",
        "listing_specs": {
            "Key Ingredients": "10% Vitamin C (Ethyl Ascorbic Acid), Hyaluronic Acid, Niacinamide",
            "Skin Type": "All skin types",
            "Return Policy": "Non-returnable (hygiene item)",
        },
        "reviews": [
            "Gave a nice glow in 2 weeks. No irritation on my combination skin.",
            "Stung a little on the first two days since I have very sensitive skin.",
            "Lightweight and absorbs fast, no sticky feeling."
        ],
    },
    "Classic Straight-Fit Cotton Kurta": {
        "brand": "Katha Studio",
        "price": "₹1,199",
        "listing_specs": {
            "Material": "100% Cambric Cotton",
            "Fit": "Straight fit, knee length",
            "Wash Care": "Gentle wash",
            "Return Policy": "10-day return & exchange",
        },
        "reviews": [
            "Super breathable for summer, true to size.",
            "The off-white color is slightly sheer in direct sunlight—wear a slip inside.",
            "Shrank maybe half an inch after the first machine wash."
        ],
    },
}

# --- Sidebar: Config & Product Selection ---
with st.sidebar:
    st.title("⚙️ Setup")
    api_key = st.text_input(
        "Gemini API Key",
        value=os.environ.get("GEMINI_API_KEY", ""),
        type="password",
        help="Get a free key at aistudio.google.com"
    )
    selected_name = st.selectbox("Select Demo Product", list(PRODUCTS.keys()))
    product = PRODUCTS[selected_name]

    st.divider()
    st.caption("**Why this matters for BiteSpeed:**")
    st.caption(
        "Static pages already show price and return policy. "
        "TrueCheck handles *unstated* material/care/fit doubts in any language—without hallucinating."
    )

# --- Main UI ---
st.title("🔍 TrueCheck AI")
st.subheader("Context-Aware Pre-Sales Agent for D2C E-Commerce")

col1, col2 = st.columns([1, 1.3], gap="large")

with col1:
    st.markdown(f"### {selected_name}")
    st.markdown(f"**Brand:** {product['brand']} &nbsp;|&nbsp; **Price:** {product['price']}")
    st.markdown("**Official Listing Specs (Incomplete by nature):**")
    for k, v in product["listing_specs"].items():
        st.markdown(f"- **{k}:** {v}")

    with st.expander(f"View Verified Buyer Reviews ({len(product['reviews'])})"):
        for r in product["reviews"]:
            st.write(f"• {r}")

with col2:
    st.markdown("### Ask a question (English, Hinglish, Hindi, Bengali...)")

    # Quick-test sample buttons
    st.caption("Try a quick test:")
    q_cols = st.columns(2)
    sample_q = ""
    if selected_name == "Everyday Canvas Tote Bag":
        if q_cols[0].button("Is this waterproof for rain?"):
            sample_q = "Is this material waterproof if I walk in heavy rain?"
        if q_cols[1].button("Kya warm water se dho sakte hain?"):
            sample_q = "Kya main is bag ko warm water se dho sakti hoon? Color toh nahi jayega?"
    elif selected_name == "Daily Glow Vitamin C Serum (30ml)":
        if q_cols[0].button("Safe for sensitive skin?"):
            sample_q = "I have sensitive, acne-prone skin. Will this sting?"
        if q_cols[1].button("Can I use it in the morning?"):
            sample_q = "Can I apply Vitamin C serum in the morning without sunscreen?"
    else:
        if q_cols[0].button("Is it see-through?"):
            sample_q = "Is this kurta see-through in sunlight? Will it shrink?"
        if q_cols[1].button("Eita ki washing machine e dhoya jabe?"):
            sample_q = "Eita ki washing machine e dhoya jabe?"

    user_question = st.text_input(
        "Your Question:",
        value=sample_q,
        placeholder="e.g., Is this waterproof? / Kya yeh warm water mein shrink hoga?"
    )

    if st.button("Ask TrueCheck", type="primary", use_container_width=True):
        if not api_key:
            st.error("Please enter your Gemini API key in the sidebar.")
        elif not user_question.strip():
            st.warning("Please type or select a question first.")
        else:
            with st.spinner("Checking specs, material properties & buyer reviews..."):
                try:
                    client = genai.Client(api_key=api_key)
                    prompt = f"""
You are TrueCheck, an honest pre-sales AI assistant for an Indian D2C e-commerce brand.

Product: {selected_name}
Official Listing Specs: {json.dumps(product['listing_specs'], indent=2)}
Verified Buyer Reviews: {json.dumps(product['reviews'], indent=2)}

Shopper's Question: "{user_question}"

Rules:
1. Reply in the EXACT SAME language/script as the shopper's question (e.g., if Hinglish, reply in Hinglish).
2. If the listing only mentions a material (e.g. "Cotton Canvas") and does NOT state whether it's waterproof or wash-safe, use GENERAL material science knowledge AND cross-check the buyer reviews.
3. NEVER invent a brand guarantee. Clearly label your source in `truth_label` as one of:
   - 'Brand Claim' (directly stated in Official Listing Specs)
   - 'General Material Knowledge' (standard properties of the listed material/ingredient)
   - 'Buyer Review Consensus' (backed by multiple verified reviews)
   - 'Not Verified (Insufficient Data)' (cannot be confirmed reliably)
4. Keep the answer short, practical, and honest (2-3 sentences max).
"""
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt,
                        config=types.GenerateContentConfig(
                            response_mime_type="application/json",
                            response_schema=TrueCheckResponse,
                            temperature=0.2,
                        ),
                    )
                    data = json.loads(response.text)

                    # Display Result Card
                    st.success(data["direct_answer"])

                    m1, m2, m3 = st.columns(3)
                    m1.metric("Truth Label", data["truth_label"])
                    m2.metric("Confidence", data["confidence"])
                    m3.metric("Category Logged", data["query_category"])

                    st.info(f"**Source & Reasoning:** {data['reasoning_and_source']}")
                    st.caption(f"Detected Language: `{data['detected_language']}`")

                    # Log to session analytics table
                    if "logs" not in st.session_state:
                        st.session_state.logs = []
                    st.session_state.logs.append({
                        "Product": selected_name,
                        "Question": user_question,
                        "Language": data["detected_language"],
                        "Category": data["query_category"],
                        "Truth Label": data["truth_label"],
                    })

                except Exception as e:
                    st.error(f"Error calling Gemini API: {e}")

# --- Brand Analytics Log (Shows PM Value) ---
if "logs" in st.session_state and st.session_state.logs:
    st.divider()
    st.markdown("### 📊 Brand Insights Log (Missing PDP Info Tracker)")
    st.caption("Every unstated question gets logged here so the brand knows what to add to the product page.")
    st.dataframe(st.session_state.logs, use_container_width=True)
