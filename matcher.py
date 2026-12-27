from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


def get_model():
    from sentence_transformers import SentenceTransformer

    return SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )


def match_resume_to_jobs(resume_skills, jobs):
    model = get_model()

    resume_set = set(
        resume_skills.lower().split()
    )

    results = []

    resume_embedding = model.encode(
        [resume_skills]
    )

    for job in jobs:

        job_set = set(
            job.skills.lower().split()
        )

        matched_skills = resume_set.intersection(
            job_set
        )

        skill_score = (
            len(matched_skills) / len(job_set)
        ) * 100

        job_embedding = model.encode(
            [job.skills]
        )

        semantic_score = float(cosine_similarity(
            resume_embedding,
            job_embedding
        )[0][0] * 100)

        final_score = (
            0.7 * skill_score
            +
            0.3 * float(semantic_score)
        )

        results.append({
            "job_id": job.id,

            "title": job.title,

            "score": round(final_score, 2),

            "skill_score": round(skill_score, 2),

            "semantic_score": round(semantic_score, 2),

            "matched_skills": list(matched_skills),

            "description": job.description
        })

    return sorted(
        results,
        key=lambda x: x["score"],
        reverse=True
    )