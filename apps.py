import streamlit as st
from ollama import chat
from reportlab.pdfgen import canvas
import base64

st.set_page_config(
    page_title="AI System Designer",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 AI System Designer (Local AI)")
st.write("Powered by Qwen3:4B + Ollama")

idea = st.text_area(
    "💡 Enter your startup/app idea",
    height=150,
    placeholder="Example: Rapido, Instagram, Swiggy, Netflix..."
)

# store result globally in session
if "result" not in st.session_state:
    st.session_state.result = ""

if st.button("🚀 Generate System Design"):

    if idea.strip():

        prompt = f"""
You are a Senior Software Architect.

Create a COMPLETE production-ready system design for:

{idea}

Include:
1. Project Overview
2. Features
3. Architecture
4. Database
5. APIs
6. Tech Stack
7. Scalability
8. Security
9. Deployment
10. Step-by-step guide
"""

        with st.spinner("Designing..."):

            response = chat(
                model="qwen3:4b",
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            result = response["message"]["content"]
            st.session_state.result = result

        st.success("Design Generated!")
        st.markdown(result)

    else:
        st.warning("Enter an idea first")

# =========================
# 📄 PDF DOWNLOAD BUTTON
# =========================

if st.session_state.result:

    st.subheader("📄 Download Report")

    def create_pdf(text):
        file_path = "system_design.pdf"
        pdf = canvas.Canvas(file_path)

        y = 800
        for line in text.split("\n"):
            pdf.drawString(50, y, line[:100])
            y -= 15
            if y < 50:
                pdf.showPage()
                y = 800

        pdf.save()
        return file_path

    if st.button("⬇ Generate PDF"):

        file_path = create_pdf(st.session_state.result)

        with open(file_path, "rb") as f:
            st.download_button(
                label="📥 Download PDF",
                data=f,
                file_name="system_design.pdf",
                mime="application/pdf"
            )