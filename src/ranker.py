from src.scorer import score_candidate
def rank_candidates(candidates, criteria):
    ranked = []

    for candidate in candidates:
        score = score_candidate(candidate, criteria)
        ranked.append((candidate["name"], score))

    ranked.sort(key=lambda x: x[1], reverse=True)
    return ranked