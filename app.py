import argostranslate.translate as argos_translate
import streamlit as st
from langdetect import DetectorFactory, detect_langs

DetectorFactory.seed = 0

MAX_CHARS = 5000
CODE_FIXES = {"zh-cn": "zh", "zh-tw": "zh"}

st.set_page_config(page_title="Language Translation Tool", layout="centered")


@st.cache_resource
def get_languages() -> dict:
    return {lang.name: lang.code for lang in argos_translate.get_installed_languages()}


def detect_source(text: str, installed_codes: set):
    try:
        candidates = detect_langs(text)
    except Exception:
        return None
    for candidate in candidates:
        code = CODE_FIXES.get(candidate.lang, candidate.lang)
        if code in installed_codes:
            return code
    return None


def translate_text(text: str, source_code: str, target_code: str) -> str:
    if source_code == target_code:
        return text
    lines = []
    for line in text.split("\n"):
        if line.strip():
            lines.append(argos_translate.translate(line, source_code, target_code))
        else:
            lines.append("")
    return "\n".join(lines)


languages = get_languages()
names = sorted(languages.keys())
codes = set(languages.values())
code_to_name = {code: name for name, code in languages.items()}

st.title("Language Translation Tool")
st.caption("Offline translation. Enter text, choose the languages, and translate.")

if not names:
    st.error("No language models installed. Run: uv run python setup_models.py")
    st.stop()

col_source, col_target = st.columns(2)
source_name = col_source.selectbox("From", ["Auto Detect"] + names, index=0)
default_target = names.index("Hindi") if "Hindi" in names else 0
target_name = col_target.selectbox("To", names, index=default_target)

text = st.text_area(
    "Text to translate",
    height=180,
    max_chars=MAX_CHARS,
    placeholder="Type or paste text here",
)
st.caption("For very short text, choose the source language manually for best results.")

if st.button("Translate", type="primary"):
    if not text.strip():
        st.warning("Please enter some text to translate.")
    else:
        try:
            with st.spinner("Translating..."):
                if source_name == "Auto Detect":
                    source_code = detect_source(text, codes)
                    if source_code is None:
                        raise ValueError(
                            "Could not detect the language. Choose the source language manually."
                        )
                else:
                    source_code = languages[source_name]
                result = translate_text(text, source_code, languages[target_name])
            st.subheader(f"Translation ({target_name})")
            st.code(result, language=None, wrap_lines=True)
            detected_note = (
                f" Detected source: {code_to_name.get(source_code, source_code)}."
                if source_name == "Auto Detect"
                else ""
            )
            st.caption(
                f"Engine: Argos Translate (offline).{detected_note} "
                "Use the copy icon at the top right of the box to copy."
            )
        except Exception as e:
            st.error(f"Translation failed: {str(e)[:300]}")