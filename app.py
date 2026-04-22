import streamlit as st
from src.resume_parser import extract_text_from_pdf
from src.job_matcher import calculate_match
from src.utils import extract_skills

# Page config
st.set_page_config(page_title="Resume Analyzer", page_icon="📄")

# Title
st.title("📄 AI Resume Analyzer & Job Matcher")
st.markdown("Upload your resume and compare it with a job description.")

# Upload resume
uploaded_file = st.file_uploader("📎 Upload your resume (PDF)", type=["pdf"])

# Job description input
job_desc = st.text_area("📝 Paste Job Description")

# Button
if st.button("🔍 Analyze"):

    # Validation
    if uploaded_file is None or job_desc.strip() == "":
        st.warning("⚠️ Please upload resume and enter job description.")

    else:
        # Extract resume text
        resume_text = extract_text_from_pdf(uploaded_file)

        # Calculate match score
        score = calculate_match(resume_text, job_desc)

        # Extract skills
        resume_skills = extract_skills(resume_text)
        job_skills = extract_skills(job_desc)

        missing_skills = list(set(job_skills) - set(resume_skills))

        # ---------- RESULTS SECTION ----------
        st.markdown("---")
        st.subheader("📊 Analysis Results")

        # Match score
        st.subheader(f"🎯 Match Score: {score}%")

        # Skills display
        st.write("✅ Skills in Resume:", resume_skills)
        st.write("📌 Skills Required:", job_skills)

        if missing_skills:
            st.write("❌ Missing Skills:", missing_skills)
        else:
            st.success("🎉 No missing skills!")

        # Feedback
        if score > 70:
            st.success("🔥 Strong match! You're a good fit.")
        elif score > 40:
            st.warning("⚠️ Moderate match. Improve your resume.")
        else:
            st.error("❌ Low match. Add more relevant skills.")