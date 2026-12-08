
from app.engine import analyze_role

result = analyze_role(
    role="Data Analyst",
    known_skills=["Python", "SQL"],
    whatif_skills=["Excel"]
)

print("\n--- SKILLVECTOR ANALYSIS ---")

print("Role:", result["role"])
print("Postings:", result["posting_count"])
print("Known skills:", result["known_skills"])
print("Current readiness:", result["readiness"], "%")
print("Readiness after what-if:", result["readiness_after"], "%")

print("\nRanked skill gaps:")

for gap in result["ranked_gaps"]:
    print(
        gap["skill"],
        "| Demand:", gap["demand_percent"], "%",
        "| Readiness lift:", gap["lift"], "%"
    )

print("\nLearn this first:", result["top_pick"])
