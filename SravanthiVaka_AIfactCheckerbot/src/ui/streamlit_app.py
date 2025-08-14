import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

import streamlit as st
from src.fact_checker import check_fact

st.set_page_config(page_title="AI Fact-Checker Bot", layout="wide")
st.title("🧠 AI Fact-Checker Bot")

claim = st.text_area("Enter a claim or question:", height=120)

if st.button("Check Now"):
    if not claim.strip():
        st.warning("Please enter a claim.")
    else:
        with st.spinner("Verifying..."):
            out = check_fact(claim)

        st.subheader("Initial Answer")
        st.write(out.get("initial", "No initial answer returned."))

        st.subheader("Key Assumptions")
        assumptions = out.get("assumptions", [])
        if assumptions:
            for a in assumptions:
                st.write(f"- {a}")
        else:
            st.write("No assumptions extracted.")

        st.subheader("Final Synthesis")
        final_text = out.get("final", "")

        rating = ""
        summary = ""

        if "Rating:" in final_text and "Summary:" in final_text:
            try:
                rating = final_text.split("Rating:")[1].split("Summary:")[0].strip()
                summary = final_text.split("Summary:")[1].strip()
            except IndexError:
                rating = ""
                summary = final_text.strip()
        elif "Summary:" in final_text:
            summary = final_text.split("Summary:")[1].strip()
        else:
            summary = final_text.strip()

        st.markdown(f"**Claim:** {claim}")
        if rating:
            st.markdown(f"**Rating:** {rating}")
        st.markdown(f"**Summary:** {summary if summary else 'No summary available.'}")
