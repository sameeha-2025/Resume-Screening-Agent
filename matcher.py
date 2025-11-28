# matcher.py
from sentence_transformers import SentenceTransformer
import numpy as np
import spacy
from typing import List, Dict, Tuple

nlp = spacy.load("en_core_web_sm")
EMBED_MODEL = SentenceTransformer("all-MiniLM-L6-v2")  # lightweight and good

# Example skill list (you should expand this or load from a file)
COMMON_SKILLS = [
    "python","sql","excel","machine learning","deep learning",
    "nlp","cloud","aws","azure","docker","kubernetes",
    "react","javascript","java","c++","tensorflow","pytorch"
]

def extract_skills(text: str, skills_list=COMMON_SKILLS) -> List[str]:
    txt = text.lower()
    found = set()
    for skill in skills_list:
        if skill.lower() in txt:
            found.add(skill.lower())
    # also use simple NER to extract ORG / PRODUCT tokens sometimes relevant
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ in ("ORG", "PRODUCT"):
            candidate = ent.text.strip().lower()
            if len(candidate) > 2:
                found.add(candidate)
    return sorted(found)

def embed_texts(texts: List[str]):
    return EMBED_MODEL.encode(texts, convert_to_numpy=True, show_progress_bar=False)

def cosine_sim(a: np.ndarray, b: np.ndarray) -> float:
    # a and b: 1D vectors
    denom = (np.linalg.norm(a) * np.linalg.norm(b))
    if denom == 0:
        return 0.0
    return float(np.dot(a, b) / denom)

def score_resume(jd_text: str, resume_text: str, weight_semantic=0.8, weight_skills=0.2) -> Tuple[float, Dict]:
    # semantic similarity
    emb = embed_texts([jd_text, resume_text])
    s = cosine_sim(emb[0], emb[1])  # between -1 and 1
    s = max(s, 0.0)  # negative treated as 0
    # skill overlap
    jd_skills = set(extract_skills(jd_text))
    res_skills = set(extract_skills(resume_text))
    if len(jd_skills) == 0:
        skill_score = 1.0 if len(res_skills) > 0 else 0.0
    else:
        skill_score = len(jd_skills & res_skills) / len(jd_skills)
    # combined score
    combined = weight_semantic * s + weight_skills * skill_score
    # normalize to 0-100
    score_pct = min(100, round(combined * 100, 2))
    details = {
        "semantic_similarity": round(s, 4),
        "jd_skills": sorted(jd_skills),
        "resume_skills": sorted(res_skills),
        "skill_overlap_count": len(jd_skills & res_skills)
    }
    return score_pct, details

def rank_resumes(jd_text: str, resumes: Dict[str, str]):
    """
    resumes: dict mapping filename -> resume text
    returns list of dicts sorted by score desc
    """
    results = []
    for fname, text in resumes.items():
        score, details = score_resume(jd_text, text)
        results.append({
            "file": fname,
            "score": score,
            **details
        })
    # sort
    results = sorted(results, key=lambda x: x["score"], reverse=True)
    return results
