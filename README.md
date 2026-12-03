# AI-Powered Resume Analyzer & Job Matcher

A beginner-friendly Python portfolio project. Upload a text-based PDF resume, paste a job description, and view:
- TF-IDF/cosine text similarity score
- Skills detected in the resume and job description
- Matching and missing skills
- Skill coverage percentage
- Downloadable text report

## Technologies
Python, Streamlit, PDFPlumber, Scikit-learn, TF-IDF, cosine similarity.

## Setup (Windows PowerShell)

1. Install Python 3.10 or newer and VS Code.
2. Open this folder in VS Code.
3. Open Terminal → New Terminal.
4. Create a virtual environment:
   ```powershell
   py -m venv .venv
   ```
5. Activate it:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks activation, use Command Prompt terminal and run:
   ```cmd
   .venv\Scripts\activate.bat
   ```
6. Install dependencies:
   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```
7. Start the app:
   ```powershell
   python -m streamlit run app.py
   ```

The browser should open automatically. If not, open the Local URL printed in the terminal (usually http://localhost:8501).

## Test it
Use `sample_resumes/sample_resume.pdf` and paste the example job description from `sample_resumes/sample_job_description.txt`.

## How it works
1. PDFPlumber extracts selectable text from the PDF.
2. Text is lowercased and whitespace is normalized.
3. Scikit-learn TF-IDF vectorizes the resume and job description.
4. Cosine similarity compares the two text vectors.
5. A simple dictionary-based skill detector finds terms from `skills.py`.
6. The app reports matched/missing skills and skill coverage.

## Limitations
- Scanned/image-only PDFs need OCR; this version expects selectable PDF text.
- The skill detector only knows the terms listed in `skills.py`.
- Similarity score is not a probability of getting hired or a validated recruitment score.
- A high score does not prove a candidate is qualified. Review results manually.

## Suggested future improvements
OCR, sentence-transformer semantic matching, expanded skill taxonomy, unit tests, and deployment.
