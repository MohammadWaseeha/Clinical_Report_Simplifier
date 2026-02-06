import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# -----------------------------
# LOAD ENVIRONMENT VARIABLES
# -----------------------------
load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Clinical Report Simplifier",
    layout="centered"
)

st.title("🩺 Clinical Report Simplifier")
st.write(
    "This tool simplifies complex medical reports into easy-to-understand language for patients."
)

# -----------------------------
# HANDLE MISSING API KEY
# -----------------------------
if not API_KEY:
    st.error(
        "⚠️ Service is temporarily unavailable. Please try again later."
    )
    st.stop()

# Configure Gemini
genai.configure(api_key=API_KEY)

# -----------------------------
# INPUT
# -----------------------------
report_text = st.text_area(
    "Paste the medical report below:",
    height=220,
    placeholder="Example: Impression: Mild cardiomegaly with increased pulmonary vascular markings."
)

# -----------------------------
# PROMPT FUNCTION
# -----------------------------

def generate_explanation(report):
    prompt = f"""
You are a medical text validation and simplification assistant.

FIRST:
Check whether the input is a valid medical report excerpt
(Impression, Findings, or Conclusion).

IF IT IS NOT VALID MEDICAL TEXT:
Return ONLY this exact sentence and nothing else:
Invalid input: Please provide a medical report or impression for simplification.

IF IT IS VALID:
Explain it in simple language for a patient.

STRICT RULES:
- Do NOT diagnose
- Do NOT suggest treatment
- Do NOT give medical advice
- Use bullet points
- End with a disclaimer

INPUT TEXT:
{report}
"""

    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content(prompt)

    # Defensive check
    if not response or not hasattr(response, "text") or not response.text:
        return "Invalid input: Please provide a medical report or impression for simplification."

    return response.text.strip()



# -----------------------------
# BUTTON ACTION
# -----------------------------
if st.button("Simplify Report"):
    if not report_text.strip():
        st.warning("Please paste a medical report to continue.")
    else:
        with st.spinner("Simplifying the report..."):
            result = generate_explanation(report_text)

            if result.startswith("Invalid input"):
                st.warning(result)
            else:
                st.success("Simplified Explanation")
                st.write(result)


# -----------------------------
# FOOTER
# -----------------------------
st.markdown("---")
st.caption(
    "⚠️ This tool is for informational purposes only and does not replace professional medical consultation."
)
