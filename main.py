import json
from src.parser import load_candidates
from src.ranker import rank_candidates

# Load candidates
candidates = load_candidates("data/candidates.csv")

# Load hiring criteria
with open("config/hiring_criteria.json") as f:
    criteria = json.load(f)

# Rank candidates
ranked = rank_candidates(candidates, criteria)

print("\nTop Internship Candidates:\n")
for i, (name, score) in enumerate(ranked, 1):
    print(f"{i}. {name} - Score: {score}")