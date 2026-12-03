import streamlit as st
from resume_parser import extract_resume_text
from analyzer import analyze_resume

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")

st.title("📄 AI-Powered Resume Analyzer & Job Matcher")
st.write(
    "Upload a text-based PDF resume and paste a job description. "
    "The app compares the text and identifies skills from its built-in skills list."
)
st.info(
    "Note: The similarity percentage is a text-similarity measure, not a hiring "
    "probability or a guarantee of job suitability."
)

with st.sidebar:
    st.header("About this project")
    st.write("Built with Python, Streamlit, PDFPlumber and Scikit-learn.")
    st.write("Method: TF-IDF + cosine similarity + rule-based skill extraction.")

uploaded_file = st.file_uploader("1. Upload your resume (PDF)", type=["pdf"])
job_description = st.text_area(
    "2. Paste the job description",
    height=220,
    placeholder="Example: We need a Python developer with SQL, Pandas and Machine Learning..."
)

if st.button("Analyze resume", type="primary", use_container_width=True):
    if uploaded_file is None:
        st.error("Please upload a PDF resume.")
    elif not job_description.strip():
        st.error("Please paste a job description.")
    else:
        try:
            with st.spinner("Reading and analyzing your resume..."):
                resume_text = extract_resume_text(uploaded_file)
                if not resume_text.strip():
                    st.error(
                        "No selectable text was found. This may be a scanned PDF. "
                        "Try a text-based PDF; OCR can be added as a future feature."
                    )
                else:
                    result = analyze_resume(resume_text, job_description)

                    st.success("Analysis complete!")
                    st.subheader("3. Match overview")
                    c1, c2 = st.columns(2)
                    c1.metric("Text similarity", f"{result['match_percentage']:.1f}%")
                    c2.metric("Required-skill coverage", f"{result['skill_coverage']:.1f}%")
                    st.progress(min(result["match_percentage"] / 100, 1.0))
                    st.caption(
                        "Text similarity compares the overall wording. Skill coverage "
                        "is the percentage of detected job-description skills also found in the resume."
                    )

                    st.divider()
                    left, right = st.columns(2)
                    with left:
                        st.subheader("✅ Matching skills")
                        if result["matched_skills"]:
                            for skill in result["matched_skills"]:
                                st.success(skill)
                        else:
                            st.write("No skills from the built-in list matched.")
                    with right:
                        st.subheader("📌 Skills to consider")
                        if result["missing_skills"]:
                            for skill in result["missing_skills"]:
                                st.warning(skill)
                        else:
                            st.write("No missing skills from the built-in list.")

                    st.divider()
                    st.subheader("Skills detected in resume")
                    st.write(", ".join(result["resume_skills"]) or "No known skills detected.")

                    st.subheader("Suggestions")
                    if result["suggestions"]:
                        for suggestion in result["suggestions"]:
                            st.write(f"- {suggestion}")

                    report = result["report"]
                    st.download_button(
                        "Download analysis report",
                        data=report,
                        file_name="resume_analysis_report.txt",
                        mime="text/plain",
                    )
        except Exception as exc:
            st.error(f"Something went wrong: {exc}")

st.divider()
st.caption("Educational portfolio project. Review results yourself; the tool can miss skills or context.")
