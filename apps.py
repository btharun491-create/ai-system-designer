import streamlit as st
from ollama import chat

# -------------------------
# PAGE CONFIG
# -------------------------
st.set_page_config(
    page_title="AI System Designer",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 AI System Designer (Ollama Powered)")
st.write("Generate FAANG-level system design using local AI")

# -------------------------
# INPUT
# -------------------------
idea = st.text_area(
    "💡 Enter your startup/app idea",
    height=150,
    placeholder="Example: Amazon, Instagram, Swiggy, Netflix..."
)

# -------------------------
# SESSION STATE
# -------------------------
if "result" not in st.session_state:
    st.session_state.result = ""

# -------------------------
# GENERATE BUTTON
# -------------------------
if st.button("🚀 Generate System Design"):

    if idea.strip():

        prompt = f"""
You are NOT allowed to use any fixed system design template.

You must think like a real FAANG architect.

STEP 1:
Identify the app category with reasoning:
(e-commerce / social media / delivery / streaming / fintech / healthcare / marketplace / etc.)

STEP 2:
Then IGNORE generic architecture patterns completely.

Instead design using REAL WORLD COMPANY THINKING:

Example rules:
- Amazon → warehouse system + inventory + order pipeline + delivery logistics + fraud detection
- Instagram → feed ranking + media pipeline + CDN + recommendation system
- Swiggy → geo-matching + driver dispatch + real-time tracking system
- Netflix → encoding pipeline + adaptive streaming + CDN edge network

APP IDEA:
{idea}

NOW YOU MUST:

1. Clearly identify app type (with reasoning)
2. List real-world problems this app solves
3. Design a CUSTOM architecture (NOT client-server-db)
4. Explain real services used in big companies
5. Show real data flow step-by-step
6. Design real database tables
7. Design APIs used in production
8. Explain scaling challenges UNIQUE to this app
9. Explain real bottlenecks
10. Explain failure handling
11. Explain cost structure
12. Explain how FAANG companies would build this differently

IMPORTANT:
- Do NOT repeat same structure for every app
- If you do, you are WRONG
- Each app MUST have completely different thinking model
"""

        with st.spinner("Thinking like FAANG architect... 🤖"):

            response = chat(
                model="qwen3:4b",
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            result = response["message"]["content"]

        st.session_state.result = result
        st.success("✅ System Design Generated Successfully!")
        st.markdown(result)

    else:
        st.warning("⚠ Please enter an idea first")

# -------------------------
# DOWNLOAD
# -------------------------
if st.session_state.result:

    st.subheader("📄 Download Report")

    st.download_button(
        label="⬇ Download TXT",
        data=st.session_state.result,
        file_name="system_design.txt",
        mime="text/plain"
    )