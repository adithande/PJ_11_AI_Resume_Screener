# Resume Screening & Job Matching System

## Project Overview

Recruiters often receive hundreds of resumes for a single job opening, making manual screening time-consuming and inefficient.

This project automates the initial resume screening process by extracting skills from uploaded resumes and comparing them with skills found in a job description.

The application helps identify candidate-job fit by calculating a match score, highlighting matched skills, and identifying missing skills.

Built using Python, NLP techniques, PDF parsing, and Streamlit.

---

## Problem Statement

Manual resume screening presents several challenges:

* High volume of applications
* Time-consuming candidate evaluation
* Skill mismatch detection
* Inconsistent screening processes

This application provides a simple automated solution that compares candidate skills against job requirements and generates an objective match score.

---

## Project Workflow

Resume PDF Upload

↓

PDF Text Extraction

↓

Skill Extraction

↓

Job Description Skill Extraction

↓

Skill Matching

↓

Match Score Calculation

↓

Missing Skill Identification

↓

Candidate Recommendation

---

## Technologies Used

* Python
* Pandas
* Regular Expressions (Regex)
* PyPDF2
* Streamlit
* Git
* GitHub

---

## Features

### Resume Upload

Upload candidate resumes in PDF format.

### Job Description Input

Paste any job description directly into the application.

### Skill Extraction

Automatically detects common technical skills including:

* Python
* SQL
* Machine Learning
* Deep Learning
* Pandas
* NumPy
* Scikit-Learn
* TensorFlow
* PyTorch
* AWS
* Docker
* Git
* Tableau
* Power BI
* Excel

### Skill Matching

Identifies:

* Matched Skills
* Missing Skills

### Match Score

Calculates percentage fit between resume and job description.

### Recommendation Engine

Provides a recommendation based on the candidate's match score.

---

## Example Output

### Resume Skills

* Python
* SQL
* Machine Learning
* Tableau
* Excel

### Job Description Skills

* Python
* SQL
* Machine Learning
* AWS
* Docker
* Git
* Pandas
* Scikit-Learn
* Deep Learning

### Results

Match Score: 44.44%

Matched Skills:

* Python
* SQL
* Machine Learning

Missing Skills:

* AWS
* Docker
* Git
* Pandas
* Scikit-Learn
* Deep Learning

Recommendation:

Candidate requires additional skill development.

---

## Project Structure

PJ_11_Resume_Screening_System/

│

├── app.py

├── requirements.txt

├── README.md

│

├── notebooks/

│ └── resume_screening.ipynb

│

│

└── assets/

├── resume_upload.png

└── result.png

---

## Core Components

### PDF Parsing

Extracts text from uploaded resumes using PyPDF2.

### Skill Extraction Engine

Uses regular expressions and a predefined skill dictionary to identify relevant technical skills.

### Skill Matching

Compares extracted resume skills against job description requirements.

### Match Score Calculation

Formula:

Match Score =

(Number of Matched Skills / Number of Job Skills)

× 100

### Recommendation Logic

* Score ≥ 80% → Strong Candidate
* Score ≥ 60% → Potential Candidate
* Score < 60% → Needs Skill Development

---

## Sample Screenshots

### Home Page


![alt text](assets/resume_upload.png)

### Results Page

![assets/result.png](assets/result.png)

---

## Real-World Applications

### Recruitment

* Resume Screening
* Candidate Shortlisting

### Human Resources

* Skill Gap Analysis
* Hiring Support

### Job Portals

* Resume Evaluation
* Candidate Ranking

### Corporate Hiring

* Internal Candidate Assessment

---

## Current Limitations

This project uses rule-based skill matching.

It does not currently support:

* Semantic skill matching
* Synonym detection
* Embedding-based similarity
* Large Language Models (LLMs)
* Generative AI recommendations

For example:

Machine Learning ≠ ML

AWS ≠ Amazon Web Services

unless explicitly defined in the skill dictionary.

---

## Future Improvements

Planned upgrades include:

### Semantic Matching

Using Sentence Transformers

### Vector Search

Using FAISS

### LLM Integration

Using GPT, Gemini, or Llama

### Resume Summarization

Automatic candidate profile generation

### Learning Recommendations

Personalized upskilling suggestions

### ATS Scoring

Advanced candidate ranking system

---

## Skills Demonstrated

* Natural Language Processing (NLP)
* Text Extraction
* PDF Processing
* Regex Pattern Matching
* Streamlit Development
* Python Programming
* Data Processing
* Git & GitHub

---

## Learning Outcomes

Through this project I learned:

* Extracting structured information from unstructured documents
* Building automated resume screening workflows
* Applying NLP techniques for skill extraction
* Developing interactive web applications with Streamlit
* Deploying portfolio-ready data science projects

---

## Author

Aditya Hande

Aspiring AI Engineer | Data Scientist | Machine Learning Enthusiast

GitHub:
https://github.com/adithande

---


