"""CodeAlpha AI Internship - Task 1: Language Translation Tool
Streamlit UI + Google Translate (via deep-translator) + copy button + text-to-speech (gTTS).
"""
import io

import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
from gtts.lang import tts_langs

st.set_page_config(page_title="Language Translation Tool", page_icon="🌐")
st.title("🌐 Language Translation Tool")
st.caption("CodeAlpha AI Internship - Task 1")

# name -> code, e.g. {"english": "en", "urdu": "ur", ...}
LANGS = GoogleTranslator().get_supported_languages(as_dict=True)
NAMES = sorted(LANGS.keys())
TTS_CODES = set(tts_langs().keys())


def pretty(name: str) -> str:
    return name.title()


col1, col2 = st.columns(2)
with col1:
    source_options = ["Auto-detect"] + [pretty(n) for n in NAMES]
    source = st.selectbox("From", source_options, index=0)
with col2:
    target = st.selectbox("To", [pretty(n) for n in NAMES], index=NAMES.index("urdu") if "urdu" in NAMES else 0)

text = st.text_area("Enter text to translate", height=160, placeholder="Type or paste your text here...")

if st.button("Translate", type="primary"):
    if not text.strip():
        st.warning("Please enter some text first.")
    else:
        try:
            src_code = "auto" if source == "Auto-detect" else LANGS[source.lower()]
            tgt_code = LANGS[target.lower()]
            with st.spinner("Translating..."):
                st.session_state["result"] = GoogleTranslator(source=src_code, target=tgt_code).translate(text)
                st.session_state["tgt_code"] = tgt_code
        except Exception as exc:  # network / API errors
            st.error(f"Translation failed: {exc}")

if "result" in st.session_state:
    st.subheader("Translated text")
    # st.code shows a built-in copy button at the top-right corner
    st.code(st.session_state["result"], language=None, wrap_lines=True)

    if st.button("🔊 Listen"):
        code = st.session_state["tgt_code"]
        if code not in TTS_CODES:
            st.info("Text-to-speech is not available for this language.")
        else:
            try:
                buf = io.BytesIO()
                gTTS(st.session_state["result"], lang=code).write_to_fp(buf)
                st.audio(buf.getvalue(), format="audio/mp3")
            except Exception as exc:
                st.error(f"Text-to-speech failed: {exc}")
