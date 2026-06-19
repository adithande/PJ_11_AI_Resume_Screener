# AI Resume Screening & Job Matching Assistant

## Project Overview

Recruiters often receive hundreds of resumes for a single job opening, making manual screening time-consuming and inefficient.

This project automates the initial resume screening process using Natural Language Processing (NLP) techniques. Users can upload a resume PDF and paste a job description, and the application will:

- Extract skills from the resume
- Extract required skills from the job description
- Calculate a match score
- Identify missing skills
- Generate hiring recommendations

The application is built using Python, NLP techniques, and Streamlit.

---

## Live Demo

### Streamlit App

```text
(Add Streamlit Deployment URL Here)
```

---

## Business Problem

Recruiters and hiring managers spend significant time reviewing resumes manually.

Challenges include:

- High volume of applications
- Skill mismatch
- Manual filtering
- Slow hiring process

This application helps by automatically evaluating candidate suitability based on skills mentioned in resumes and job descriptions.

---

## Project Workflow

```text
Resume PDF
      +
Job Description
      ↓
PDF Text Extraction
      ↓
Skill Extraction
      ↓
Skill Matching
      ↓
Match Score Calculation
      ↓
Missing Skill Analysis
      ↓
Hiring Recommendation
```

---

## Technologies Used

- Python
- Pandas
- Regular Expressions (Regex)
- PyPDF2
- Streamlit
- NLP Concepts
- Git & GitHub

---

## Features

### Resume Upload

Upload resume in PDF format.

### Job Description Input

Paste any job description directly into the application.

### Automatic Skill Extraction

Detects skills such as:

- Python
- SQL
- Machine Learning
- Deep Learning
- Pandas
- NumPy
- Scikit-Learn
- TensorFlow
- PyTorch
- AWS
- Docker
- Git
- Power BI
- Tableau
- Excel

### Skill Matching

Identifies:

- Matched Skills
- Missing Skills

### Match Score

Calculates candidate-job fit percentage.

### Recommendation Engine

Provides hiring recommendations based on score.

---

# Example Output

## Job Description Skills

```text
Python
SQL
Machine Learning
AWS
Docker
Scikit-Learn
Git
```

## Resume Skills

```text
Python
SQL
Machine Learning
Excel
Tableau
```

## Results

```text
Match Score: 44.44%

Matched Skills:
- Python
- SQL
- Machine Learning

Missing Skills:
- AWS
- Docker
- Scikit-Learn
- Git

Recommendation:
Candidate requires additional skill development.
```

---

# Project Structure

```text
PJ_11_AI_Resume_Screener/

│
├── app.py
├── requirements.txt
├── README.md
│
├── resumes/
│   └── sample_resume.pdf
│
├── notebooks/
│   └── resume_screening.ipynb
│
└── assets/
    ├── home_page.png
    └── result_page.png
```

---

# Core Components

## PDF Text Extraction

The application extracts text from uploaded PDF resumes using PyPDF2.

```python
PdfReader()
```

---

## Skill Extraction Engine

A rule-based NLP approach identifies skills from resume and job description text.

Example:

```python
extract_skills(text)
```

Output:

```python
['python', 'sql', 'machine learning']
```

---



# Sample Application Screenshots

## Resume Upload

assets\resume_upload.png
---

## Results Page

assets\result.png

---

# Real-World Applications

This solution can be used for:

### Human Resources

- Resume Screening
- Candidate Ranking

### Recruitment Agencies

- Talent Matching
- Hiring Automation

### Job Portals

- Resume Evaluation
- Skill Gap Analysis

### Corporate Hiring

- Internal Recruitment
- Employee Skill Assessment

---

# Future Improvements

Potential upgrades include:

### AI-Powered Skill Extraction

Using:

- spaCy
- Transformers
- Hugging Face Models

### Semantic Matching

Instead of keyword matching:

```text
Machine Learning
≈
ML
```

### LLM Integration

Using:

- OpenAI GPT
- Llama
- Gemini

Generate:

- Resume Summary
- Candidate Feedback
- Interview Readiness Assessment

### ATS Scoring

Implement a professional Applicant Tracking System score.

### Job Recommendation Engine

Recommend jobs based on candidate skills.

### Multi-Resume Ranking

Compare multiple resumes against a single job description.

---

# Skills Demonstrated

- Natural Language Processing (NLP)
- PDF Processing
- Text Mining
- Regex Pattern Matching
- Skill Extraction
- Resume Parsing
- Streamlit Development
- Python Programming
- Git & GitHub
- AI Application Development

---

# Learning Outcomes

Through this project I learned:

- Building NLP-based applications
- Parsing PDF documents
- Extracting structured information from unstructured text
- Designing a resume-job matching engine
- Creating interactive AI applications with Streamlit
- Deploying portfolio-ready machine learning projects

---

# Author

## Aditya Hande

Aspiring AI Engineer | Data Scientist | Machine Learning Enthusiast



---

