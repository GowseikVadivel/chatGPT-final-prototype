import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(page_title="Smart Voice Correction | PM Prototype", page_icon="🎙️", layout="wide")
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {background: radial-gradient(circle at 10% 0%, #e9e5ff 0, transparent 30%), #f4f5f8;}
[data-testid="stHeader"] {background: transparent;}
.block-container {max-width: 1180px; padding-top: 1.4rem;}
h1 {letter-spacing:-.045em;}
div[data-testid="stAlert"] {border-radius:14px;}
</style>
""", unsafe_allow_html=True)
st.title("Smart Voice Correction")
st.caption("Interactive PM portfolio prototype · concept, not production speech recognition")
st.markdown("**Problem:** Voice transcription errors can add correction effort and interrupt the time-saving promise of speaking.")
st.info("Research context from the supplied PRD: 41% of 34 survey respondents reported recognition errors; 5 interviews were conducted. This is directional sample evidence, not a population estimate.")
file = Path(__file__).parent / "smart_voice_correction_prototype.html"
if not file.exists():
    st.error("Prototype HTML asset is missing. Keep it alongside app.py in the repository.")
else:
    components.html(file.read_text(encoding="utf-8"), height=1050, scrolling=True)
st.markdown("---")
st.markdown("### Product decision")
st.write("Prioritize Smart Error Detection & One-Tap Correction: surface contextual suggestions for likely errors, but let users accept, keep the original, or edit manually. No silent prompt replacement.")
st.markdown("**Primary metric:** Average time spent correcting a voice-generated prompt before submission.")
st.caption("Supporting measures: correction acceptance, accepted corrections later reversed/edited, successful prompt submission, task completion, 7-day repeat Voice usage. Guardrails: suggestion latency, failure rate, and false-positive flag rate.")
