# Project Report: Resume Screening Agent

## 1. Project Overview
An AI-driven Resume Screening Agent that ranks candidate resumes against a job description (JD). The system uses semantic embeddings and keyword matching to compute a match percentage and explain why a candidate scored higher or lower.

## 2. Features
- Upload JD and multiple resumes (PDF/DOCX/TXT)
- Parse resume text and extract skills
- Compute embeddings using `sentence-transformers`
- Score resumes based on semantic similarity + skill overlap
- Streamlit UI for upload, scoring, and export
- CSV export of ranked results

## 3. Architecture & Tech Stack
- Language: Python 3.10+
- UI: Streamlit
- NLP/Embeddings: sentence-transformers (all-MiniLM-L6-v2)
- Resume parsing: pdfplumber, python-docx
- NER/skill extraction: spaCy (en_core_web_sm)
- Storage: CSV/optional DB
- Deployment: Docker/Streamlit cloud or any VM

## 4. Scoring Method
Combined score = 0.8 * semantic_similarity + 0.2 * skill_overlap
- Semantic similarity: cosine similarity of embeddings (0..1)
- Skill overlap: fraction of JD skills present in resume (0..1)
- Final score scaled to 0-100%

## 5. Evaluation
- Use labeled resumes with ground-truth hire/no-hire for evaluation.
- Metrics: Precision@k, MRR, AUC (if labels available)
- Suggested: build a small dev set of 50-200 resumes for tuning.

## 6. Improvements & Roadmap
- Expand skill ontology (O*NET, ESCO) and use fuzzy matching
- Add OCR for scanned resumes (Tesseract)
- Use a vector DB (FAISS/Weaviate) for large-scale resume storage & fast retrieval
- Add user accounts, logging, and an audit trail
- Integrate with ATS using CSV/webhooks
- Add active learning: use recruiter feedback to improve ranking

## 7. Privacy & Compliance
- Treat resumes as PII. Do not store beyond necessary retention periods.
- Secure storage & access controls; encrypt data at rest.
- Ensure compliance with local data protection laws (e.g., GDPR) when deploying.

## 8. How to run (recap)
1. Install requirements.
2. Download spaCy model.
3. Run `streamlit run app.py`.
4. Paste JD, upload resumes, click "Run screening".

## 9. Contact / References
- Sentence Transformers: https://www.sbert.net/
- spaCy: https://spacy.io/
- pdfplumber: https://github.com/jsvine/pdfplumber
