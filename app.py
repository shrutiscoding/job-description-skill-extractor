
import json
import streamlit as st
from extractor import extract_job_details

# -------------------- Page Configuration --------------------

st.set_page_config(
    page_title="JD Skill Extractor",
    page_icon="📄",
    layout="wide",
)

# -------------------- Custom CSS --------------------

st.markdown(
    """
    <style>
    .main {
        background: #f7f8fc;
    }

    .block-container {
        padding-top: 2.2rem;
        max-width: 1100px;
    }

    .hero {
        padding: 1.7rem 1.9rem;
        border-radius: 18px;
        background: linear-gradient(120deg, #172554, #1d4ed8);
        color: white;
        margin-bottom: 1.4rem;
    }

    .hero h1 {
        color: white;
        margin-bottom: .35rem;
    }

    .hero p {
        color: #dbeafe;
        margin-bottom: 0;
    }

    .rules-card {
        background: white;
        border: 1px solid #e5e7eb;
        padding: 1.3rem;
        border-radius: 14px;
    }

    .muted {
        color: #64748b;
        font-size: .9rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -------------------- Header --------------------

st.markdown(
    """
    <div class="hero">
        <h1>Job Description Skill Extractor</h1>
        <p>
            Extract explicitly stated skills, experience, and education
            from a job description using Gemini and LangChain.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# -------------------- Sidebar --------------------

with st.sidebar:
    st.header("About the project")

    st.write(
        "This application analyses a job description and returns "
        "a structured JSON result. It does not intentionally infer "
        "missing qualifications."
    )

    st.caption("Powered by Google Gemini + LangChain")
    st.divider()

    st.caption(
        "Tip: Paste the complete job description for better extraction."
    )

# -------------------- Sample Job Description --------------------

sample_jd = """We are looking for a Python Developer.

Required skills: Python, SQL, Django, REST APIs, and Git.

Experience: 2 years of professional experience.

Education: Bachelor's degree in Computer Science or IT.
"""

# -------------------- Session State --------------------

if "jd_text" not in st.session_state:
    st.session_state.jd_text = ""

if "last_result" not in st.session_state:
    st.session_state.last_result = None

# -------------------- Input Section --------------------

col_left, col_right = st.columns([1.5, 1], gap="large")

with col_left:

    st.subheader("1. Enter job description")

    jd_text = st.text_area(
        "Paste job description",
        height=310,
        placeholder="Paste the complete job description here...",
        label_visibility="collapsed",
        key="jd_text",
    )

    b1, b2 = st.columns(2)

    with b1:
        extract_clicked = st.button(
            "✨ Extract details",
            type="primary",
            use_container_width=True,
        )

    with b2:
        if st.button(
            "Load sample JD",
            use_container_width=True,
        ):
            st.session_state.jd_text = sample_jd
            st.session_state.last_result = None
            st.rerun()

with col_right:

    st.subheader("2. Extraction rules")

    st.markdown(
        """
        <div class="rules-card">
            <b>Extraction rules</b>
            <p class="muted">
                • Extract only explicitly mentioned details
            </p>
            <p class="muted">
                • Use an empty list when no skills are found
            </p>
            <p class="muted">
                • Use <code>not_available</code> for missing
                experience or education
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# -------------------- Extract Information --------------------

if extract_clicked:

    if not jd_text.strip():

        st.warning("Please paste a job description before extracting.")
        st.session_state.last_result = None

    else:

        try:
            with st.spinner("Analysing job description with Gemini..."):

                result = extract_job_details(jd_text)

            st.session_state.last_result = result

            st.success("Extraction completed successfully.")

        except Exception as exc:

            message = str(exc)

            if "429" in message or "RESOURCE_EXHAUSTED" in message:

                st.error(
                    "Gemini API rate limit reached. Wait for the quota "
                    "window to reset and try again. Check your usage "
                    "in Google AI Studio."
                )

            elif "API key" in message or "api_key" in message.lower():

                st.error(
                    "Gemini API key is missing. Add GOOGLE_API_KEY "
                    "to your .env file or Streamlit secrets."
                )

            else:
                st.error(f"Extraction failed: {message}")

# -------------------- Display Extracted Results --------------------

result = st.session_state.last_result

if result:

    st.divider()

    st.subheader("3. Extracted information")

    skills = result.get("skills", [])
    experience = result.get("experience", "not_available")
    education = result.get("education", "not_available")

    # Display results without white cards

    c1, c2, c3 = st.columns(3, gap="medium")

    with c1:
        st.metric("Skills found", len(skills))

    with c2:
        st.markdown("**Experience**")
        st.write(experience)

    with c3:
        st.markdown("**Education**")
        st.write(education)

    # Extracted skills

    st.markdown("**Extracted skills**")

    if skills:
        st.write(" · ".join(f"`{skill}`" for skill in skills))
    else:
        st.info("No explicitly stated skills were found.")

    # JSON Output

    st.subheader("4. JSON Output")

    json_text = json.dumps(
        result,
        indent=2,
        ensure_ascii=False,
    )

    st.code(json_text, language="json")

    # Download JSON

    st.download_button(
        "⬇️ Download JSON",
        data=json_text,
        file_name="job_description_extraction.json",
        mime="application/json",
    )

# -------------------- Footer --------------------

st.divider()

st.caption(
    "Note: LLM outputs should be reviewed. This tool extracts "
    "information from the supplied text and may occasionally "
    "require correction."
)
