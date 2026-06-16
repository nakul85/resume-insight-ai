# Resume Insight AI

An AI-powered Resume Analyzer that evaluates resumes against job descriptions using NLP techniques, transformer-based semantic similarity, and an ATS-inspired hybrid scoring algorithm.

## Overview

Resume Insight AI helps job seekers understand how well their resumes align with specific job descriptions. The application extracts resume content from PDF files, identifies technical skills, calculates a hybrid match score, and highlights missing skills that could improve ATS compatibility.

## Features

* Upload resumes in PDF format
* Extract text from resumes automatically
* Identify technical skills from resumes and job descriptions
* Calculate an ATS-inspired hybrid match score using:

  * Skill coverage analysis
  * Transformer-based semantic similarity
* Perform skill gap analysis
* Provide actionable feedback for improving resumes
* Interactive web interface built with Streamlit

## Tech Stack

* **Programming Language:** Python
* **Frontend:** Streamlit
* **PDF Processing:** pdfplumber
* **NLP & Semantic Similarity:** Sentence Transformers
* **Machine Learning Utilities:** Scikit-learn
* **Data Processing:** Pandas, NumPy

## Project Structure

```text
resume-insight-ai/
│
├── app.py
├── requirements.txt
├── README.md
├── skills_database.py
├── .gitignore
│
├── utils/
│   ├── pdf_parser.py
│   ├── skill_extractor.py
│   ├── matcher.py
│   └── recommendations.py
│
├── screenshots/
│   ├── home_screen.png
│   ├── extracted_skills.png
│   ├── resume_match_score.png
│   └── skill_gap_analysis.png
│
├── assets/
└── sample_resumes/
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/<your-username>/resume-insight-ai.git
cd resume-insight-ai
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
```

**Windows (PowerShell)**

```powershell
.\venv\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Download the spaCy English model:

```bash
python -m spacy download en_core_web_sm
```

5. Launch the application:

```bash
streamlit run app.py
```

## Usage

1. Upload a resume in PDF format.
2. Review the extracted resume text.
3. View the technical skills identified from the resume.
4. Paste a job description into the provided input field.
5. Analyze the ATS-inspired match score.
6. Review missing skills and recommendations for improvement.

## Screenshots

### Home Screen

![Home Screen](screenshots/home_screen.png)

### Extracted Skills

![Extracted Skills](screenshots/extracted_skills.png)

### Resume Match Score

![Resume Match Score](screenshots/resume_match_score.png)

### Skill Gap Analysis

![Skill Gap Analysis](screenshots/skill_gap_analysis.png)

## Hybrid Scoring Approach

The final match score is calculated using a weighted approach:

* **70%:** Skill Coverage Score
* **30%:** Semantic Similarity Score

This design balances explicit skill matching with contextual understanding, resulting in more intuitive ATS-style evaluations.

## Future Enhancements

* Resume improvement recommendations
* Multi-resume comparison
* Support for DOCX resumes
* Deployment on Streamlit Community Cloud
* Expanded skills database

## Resume Description

Developed **Resume Insight AI**, an AI-powered resume analysis application using Python, Streamlit, and Sentence Transformers to evaluate ATS compatibility, calculate hybrid match scores, identify skill gaps, and provide personalized recommendations based on job descriptions.

## License

This project is intended for educational and portfolio purposes.
