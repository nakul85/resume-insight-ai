from utils.skill_extractor import extract_skills


def get_missing_skills(resume_text, job_description):


    resume_skills = set(extract_skills(resume_text))

    jd_skills = set(extract_skills(job_description))

    missing_skills = sorted(list(jd_skills - resume_skills))

    return missing_skills