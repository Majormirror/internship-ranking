def score_candidate(candidate, criteria):
    score = 0

    # Skill scoring
    for skill in criteria["required_skills"]:
        if skill in candidate["skills"]:
            score += criteria["skill_weight"]

    # CGPA scoring
    if candidate["cgpa"] >= criteria["min_cgpa"]:
        score += criteria["cgpa_weight"]

    # Project scoring
    score += candidate["projects"] * criteria["project_weight"]

    return score