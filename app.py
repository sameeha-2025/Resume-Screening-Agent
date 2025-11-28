# app.py
import streamlit as st
from resume_parser import parse_resume
from matcher import rank_resumes
import pandas as pd

st.set_page_config(page_title="Resume Screening Agent", layout="wide")
st.title("🧭 Resume Screening Agent")

with st.sidebar:
    st.header("Upload")
    jd_text = st.text_area("Paste Job Description (JD) here", height=200)
    uploaded_files = st.file_uploader("Upload resumes (PDF/DOCX/TXT)", accept_multiple_files=True)
    if st.button("Run screening"):
        run = True
    else:
        run = False

if not jd_text.strip():
    st.info("Paste the job description in the left panel then upload resumes and click Run screening.")
    st.stop()

if run:
    if not uploaded_files:
        st.warning("Please upload at least one resume file.")
        st.stop()

    # Parse resumes
    resumes = {}
    with st.spinner("Parsing resumes..."):
        for f in uploaded_files:
            try:
                text = parse_resume(f)
            except Exception as e:
                st.error(f"Error parsing {f.name}: {e}")
                text = ""
            resumes[f.name] = text

    st.success(f"Parsed {len(resumes)} files.")
    st.info("Computing match scores — this may take a few seconds.")

    with st.spinner("Scoring resumes..."):
        results = rank_resumes(jd_text, resumes)

    df = pd.DataFrame(results)
    st.subheader("Ranked Candidates")
    st.table(df[["file", "score", "skill_overlap_count"]])

    # Show details for each
    for r in results:
        with st.expander(f"{r['file']} — Score: {r['score']}%"):
            st.write("**Semantic similarity:**", r["semantic_similarity"])
            st.write("**JD skills:**", r["jd_skills"])
            st.write("**Resume skills:**", r["resume_skills"])
            st.write("**Overlap count:**", r["skill_overlap_count"])
            # highlight top matching sentences in resume
            resume_text = resumes[r["file"]]
            # simple sentence highlight: show top sentences that contain any JD skill
            sentences = [s.strip() for s in resume_text.split("\n") if s.strip()]
            matched_sentences = []
            jd_skills = set(r["jd_skills"])
            for s in sentences:
                low = s.lower()
                if any(skill in low for skill in jd_skills):
                    matched_sentences.append(s.strip())
            if matched_sentences:
                st.markdown("**Matched sentences in resume:**")
                for s in matched_sentences[:10]:
                    st.write("-", s)
            else:
                st.write("No exact skill sentences matched; semantic match may still be present.")

    # CSV export
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("Download results (CSV)", data=csv, file_name="screening_results.csv", mime="text/csv")
