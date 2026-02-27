import streamlit as st
import time

# 1. Page Configuration (Gemini/ChatGPT Style)
st.set_page_config(page_title="Alpha.ai", page_icon="✨", layout="wide")

# Custom CSS for Gemini Look
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: #ffffff;
    }
    .stChatMessage {
        border-radius: 15px;
        padding: 10px;
        margin-bottom: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR: NAVIGATION & PRICING ---
with st.sidebar:
    st.title("✨ Alpha.ai")
    st.divider()
    
    selection = st.radio("Menu", ["New Chat", "Membership Plans", "Privacy Policy"])
    
    st.divider()
    st.info("Alpha.ai v2.0 - Global Intelligence")

# --- PAGE: NEW CHAT (GPT STYLE) ---
if selection == "New Chat":
    st.title("How can I help you today?")
    
    # Initialize Chat History
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display Chat Messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat Input
    if prompt := st.chat_input("Ask Alpha.ai anything..."):
        # User Message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Alpha.ai Response (Gemini Style Animation)
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            full_response = ""
            assistant_response = f"Alpha.ai Engine is analyzing: '{prompt}'. (Connect API for full response)"
            
            for chunk in assistant_response.split():
                full_response += chunk + " "
                time.sleep(0.05)
                message_placeholder.markdown(full_response + "▌")
            message_placeholder.markdown(full_response)
        
        st.session_state.messages.append({"role": "assistant", "content": full_response})

# --- PAGE: PRICING (TIER-WISE LIST) ---
elif selection == "Membership Plans":
    st.title("💎 Alpha.ai Tiers")
    st.write("Upgrade for high-level study and business tools.")

    # Tier 1: PLUS
    with st.expander("🔵 PLUS - ₹199 (Standard Study)"):
        st.write("- Pure Study Focus & Subject Guidance")
        st.write("- AI Chat Assistant Access")
        st.button("Activate PLUS", key="b1")

    # Tier 2: PRO
    with st.expander("🟢 PRO - ₹379 (Creator Mode)"):
        st.write("**Includes All PLUS Features, plus:**")
        st.write("- Study Fast Mode & Topic to Script Generator")
        st.write("- AI Photo Editing & Faster Response Speed")
        st.button("Activate PRO", key="b2")

    # Tier 3: PREMIUM
    with st.expander("🟡 PREMIUM - ₹559 (Business Audit)"):
        st.write("**Includes PLUS & PRO Features, plus:**")
        st.write("- Professional Tax Audit Maker (Revenue/Profit Tracker)")
        st.write("- Investment Proof Generator & Business Strategy AI")
        st.button("Activate PREMIUM", key="b3")

    # Tier 4: BUSINESS
    with st.expander("🔥 BUSINESS - ₹999 (Elite Access)"):
        st.write("**Full Alpha.ai Suite (All Features), plus:**")
        st.write("- Competitive Exam Specialist (Syllabus Wise)")
        st.write("- Long Video Content Generator (15m - 1hr)")
        st.write("- AI Loss Recovery Engine & Detailed Tax Audit")
        st.write("- Ultra-Fast Speed & API Access")
        st.button("Activate BUSINESS", key="b4")

# --- PAGE: PRIVACY ---
elif selection == "Privacy Policy":
    st.title("🔒 Security & Privacy")
    st.write("Your data and audits are 100% encrypted.")
