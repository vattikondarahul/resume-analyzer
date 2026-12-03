import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from skills import SKILLS


def clean_text(text):
    """Lowercase text and normalize whitespace while retaining common skill symbols."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#. ]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def extract_skills(text):
    """Find known skills using case-insensitive whole-term matching."""
    normalized = clean_text(text)
    found = []
    for skill in SKILLS:
        term = clean_text(skill)
        pattern = r"(?<![a-z0-9])" + re.escape(term) + r"(?![a-z0-9])"
        if re.search(pattern, normalized):
            found.append(skill)
    return found


def analyze_resume(resume_text, job_description):
    """Compare resume and job text, then compare skills from the skills list."""
    if not resume_text or not resume_text.strip():
        raise ValueError("Resume text is empty.")
    if not job_description or not job_description.strip():
        raise ValueError("Job description is empty.")

    resume_clean = clean_text(resume_text)
    job_clean = clean_text(job_description)

    # TF-IDF turns words into weighted numerical features.
    vectorizer = TfidfVectorizer(ngram_range=(1, 2))
    matrix = vectorizer.fit_transform([resume_clean, job_clean])

    # Cosine similarity measures the angle-based similarity of the two vectors.
    similarity = float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0])
    match_percentage = round(similarity * 100, 2)

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    matched = [skill for skill in job_skills if skill in resume_skills]
    missing = [skill for skill in job_skills if skill not in resume_skills]

    coverage = round((len(matched) / len(job_skills)) * 100, 2) if job_skills else 0.0

    suggestions = [
        f"Review the job requirement for {skill} and add it to your resume only if you genuinely have that skill."
        for skill in missing
    ]
    if not job_skills:
        suggestions.append(
            "No skills from the built-in skills list were detected in the job description. "
            "Add relevant terms to skills.py if needed."
        )
    elif not missing:
        suggestions.append("All skills detected from the built-in list were also found in the resume.")

    report_lines = [
        "AI RESUME ANALYZER REPORT",
        "=========================",
        f"Text similarity: {match_percentage}%",
        f"Required-skill coverage: {coverage}%",
        "",
        "Resume skills: " + (", ".join(resume_skills) or "None detected"),
        "Job skills: " + (", ".join(job_skills) or "None detected"),
        "Matching skills: " + (", ".join(matched) or "None"),
        "Missing skills: " + (", ".join(missing) or "None"),
        "",
        "Suggestions:",
        *[f"- {item}" for item in suggestions],
        "",
        "Note: Similarity is not a hiring probability. Skill detection is limited to the built-in list."
    ]

    return {
        "match_percentage": match_percentage,
        "skill_coverage": coverage,
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "matched_skills": matched,
        "missing_skills": missing,
        "suggestions": suggestions,
        "report": "\n".join(report_lines),
    }
