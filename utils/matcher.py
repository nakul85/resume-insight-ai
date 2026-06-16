from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from utils.skill_extractor import extract_skills


model = SentenceTransformer("all-MiniLM-L6-v2")


def get_document_similarity(text1, text2):
    """
    Calculate semantic similarity between two texts.
    """

    embedding1 = model.encode([text1])

    embedding2 = model.encode([text2])

    similarity = cosine_similarity(
        embedding1,
        embedding2
    )[0][0]

    return float(similarity * 100)


def get_skill_coverage_score(resume_text, job_description):
    """
    ATS-style skill coverage score.

    Formula:
    (Matched JD Skills / Total JD Skills) × 100
    """

    resume_skills = set(extract_skills(resume_text))

    jd_skills = set(extract_skills(job_description))

    if len(jd_skills) == 0:
        return 0

    matched_skills = resume_skills.intersection(jd_skills)

    score = (
        len(matched_skills)
        / len(jd_skills)
    ) * 100

    return score


def calculate_match_score(resume_text, job_description):
    """
    Hybrid ATS Score.

    70% -> Skill Coverage
    30% -> Document Similarity
    """

    skill_score = get_skill_coverage_score(
        resume_text,
        job_description
    )

    document_score = get_document_similarity(
        resume_text,
        job_description
    )

    final_score = (
        (skill_score * 0.7)
        +
        (document_score * 0.3)
    )

    return round(final_score, 2)