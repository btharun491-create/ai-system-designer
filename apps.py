import streamlit as st

st.set_page_config(
    page_title="AI System Designer",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 AI System Designer")
st.write("Generate professional system design blueprints instantly")

# -------------------------
# INPUT
# -------------------------
idea = st.text_area(
    "💡 Enter your startup/app idea",
    height=150,
    placeholder="Example: Swiggy, Zomato, Instagram, Doctor Finder App..."
)

# -------------------------
# SESSION STATE
# -------------------------
if "result" not in st.session_state:
    st.session_state.result = ""

# -------------------------
# GENERATE DESIGN
# -------------------------
if st.button("🚀 Generate System Design"):

    if idea.strip():

        result = f"""
# 🚀 System Design: {idea}

---

## 1. Project Overview
A scalable and production-ready system for **{idea}**.

---

## 2. Features
- User authentication & login system  
- Core features for {idea}  
- Admin dashboard  
- Search & filtering system  
- Notification system  

---

## 3. Architecture
Client → API Gateway → Backend Services → Database → Cache Layer

---

## 4. Tech Stack
- Frontend: React / HTML / CSS  
- Backend: Node.js / Flask  
- Database: PostgreSQL / MySQL  
- Cache: Redis  
- Hosting: AWS / Render / Vercel  

---

## 5. Scalability
- Load balancing  
- Horizontal scaling  
- Microservices architecture  
- Caching layer (Redis)  

---

## 6. Security
- JWT Authentication  
- Password hashing (bcrypt)  
- Rate limiting  
- HTTPS encryption  

---

## 7. Deployment
- Frontend: Vercel  
- Backend: Render / AWS  
- Database: Managed cloud (RDS / Neon)  
- CI/CD: GitHub Actions  

---

## 8. Future Improvements
- AI recommendation system  
- Mobile app (Flutter / React Native)  
- Analytics dashboard  
- Real-time notifications  
"""

        st.session_state.result = result
        st.success("✅ System Design Generated!")
        st.markdown(result)

    else:
        st.warning("⚠ Please enter an idea first")

# -------------------------
# DOWNLOAD
# -------------------------
if st.session_state.result:

    st.subheader("📄 Download Report")

    st.download_button(
        label="⬇ Download as TXT",
        data=st.session_state.result,
        file_name="system_design.txt",
        mime="text/plain"
    )