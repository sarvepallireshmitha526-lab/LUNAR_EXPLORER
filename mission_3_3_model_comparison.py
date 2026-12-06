
# LUNAR EXPLORER
# Mission 3.3 - Model A vs Model B

import csv

INPUT_FILE = "five_site_research.csv"
OUTPUT_FILE = "mission_3_3_model_comparison.csv"

# --------------------------------
# LOAD FIVE-SITE DATA
# --------------------------------

sites = []

with open(INPUT_FILE, "r", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:

        sites.append({
            "site": row["site"],
            "slope": float(row["slope"]),
            "roughness": float(row["roughness_2025"]),
            "sunlight": float(row["sunlight_percent"]),
            "earth": float(row["earth_visibility_percent"])
        })

if len(sites) != 5:
    raise ValueError("Exactly five candidate sites required.")

# --------------------------------
# MODEL A - ORIGINAL MODEL
# --------------------------------

def calculate_model_a(site):

    terrain_score = (
        (15 - site["slope"]) / 15
    ) * 100

    score = (
        0.40 * terrain_score
        + 0.30 * site["sunlight"]
        + 0.30 * site["earth"]
    )

    return score

# --------------------------------
# MODEL B - ROUGHNESS MODEL
# --------------------------------

roughness_values = [
    site["roughness"] for site in sites
]

minimum = min(roughness_values)
maximum = max(roughness_values)

def calculate_model_b(site):

    terrain_score = (
        (15 - site["slope"]) / 15
    ) * 100

    if maximum == minimum:
        roughness_score = 100
    else:
        roughness_score = (
            (maximum - site["roughness"])
            / (maximum - minimum)
        ) * 100

    score = (
        0.35 * terrain_score
        + 0.25 * site["sunlight"]
        + 0.25 * site["earth"]
        + 0.15 * roughness_score
    )

    return score

# --------------------------------
# CALCULATE BOTH MODELS
# --------------------------------

results = []

for site in sites:

    score_a = calculate_model_a(site)
    score_b = calculate_model_b(site)

    results.append({
        "site": site["site"],
        "model_a_score": score_a,
        "model_b_score": score_b,
        "score_difference": score_b - score_a
    })

# --------------------------------
# RANK MODEL A
# --------------------------------

model_a_ranking = sorted(
    results,
    key=lambda x: x["model_a_score"],
    reverse=True
)

for rank, item in enumerate(model_a_ranking, start=1):
    item["model_a_rank"] = rank

# --------------------------------
# RANK MODEL B
# --------------------------------

model_b_ranking = sorted(
    results,
    key=lambda x: x["model_b_score"],
    reverse=True
)

for rank, item in enumerate(model_b_ranking, start=1):
    item["model_b_rank"] = rank

# --------------------------------
# DISPLAY COMPARISON
# --------------------------------

print("LUNAR EXPLORER - MISSION 3.3")
print("-----------------------------")

print("\nMODEL A RANKING")

for item in model_a_ranking:

    print(
        item["model_a_rank"],
        item["site"],
        round(item["model_a_score"], 3)
    )

print("\nMODEL B RANKING")

for item in model_b_ranking:

    print(
        item["model_b_rank"],
        item["site"],
        round(item["model_b_score"], 3)
    )

# --------------------------------
# DIRECT COMPARISON
# --------------------------------

print("\nMODEL A VS MODEL B")
print("-------------------")

for item in results:

    print("\nSite:", item["site"])

    print(
        "Model A:",
        round(item["model_a_score"], 3),
        "Rank:",
        item["model_a_rank"]
    )

    print(
        "Model B:",
        round(item["model_b_score"], 3),
        "Rank:",
        item["model_b_rank"]
    )

    print(
        "Score difference:",
        round(item["score_difference"], 3)
    )

# --------------------------------
# EXPORT COMPARISON
# --------------------------------

with open(
    OUTPUT_FILE,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    fieldnames = [
        "site",
        "model_a_score",
        "model_a_rank",
        "model_b_score",
        "model_b_rank",
        "score_difference"
    ]

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()

    for item in results:

        writer.writerow({
            "site": item["site"],
            "model_a_score": round(
                item["model_a_score"], 4
            ),
            "model_a_rank": item["model_a_rank"],
            "model_b_score": round(
                item["model_b_score"], 4
            ),
            "model_b_rank": item["model_b_rank"],
            "score_difference": round(
                item["score_difference"], 4
            )
        })

print("\nMISSION 3.3 COMPLETED")
print("---------------------")
print("Models compared: 2")
print("Candidate sites:", len(sites))
print("Output:", OUTPUT_FILE)

print("\nSCIENTIFIC LIMITATIONS")
print("1. Model weights are experimental.")
print("2. Roughness normalization depends on candidate sites.")
print("3. Model scores are not landing success probabilities.")
print("4. No hazard or boulder-density assessment is included.")
