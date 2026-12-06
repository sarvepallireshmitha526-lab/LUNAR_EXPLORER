
# LUNAR EXPLORER
# Mission 3.2 - Weight Sensitivity Analysis

import csv

INPUT_FILE = "five_site_research.csv"
OUTPUT_FILE = "mission_3_2_weight_results.csv"

# --------------------------------
# FIVE EXPERIMENTAL SCENARIOS
# --------------------------------

scenarios = {
    "Balanced": {
        "slope": 0.25,
        "roughness": 0.25,
        "sunlight": 0.25,
        "earth": 0.25
    },

    "Terrain Priority": {
        "slope": 0.40,
        "roughness": 0.30,
        "sunlight": 0.15,
        "earth": 0.15
    },

    "Illumination Priority": {
        "slope": 0.20,
        "roughness": 0.20,
        "sunlight": 0.40,
        "earth": 0.20
    },

    "Communication Priority": {
        "slope": 0.20,
        "roughness": 0.20,
        "sunlight": 0.20,
        "earth": 0.40
    },

    "Roughness Priority": {
        "slope": 0.20,
        "roughness": 0.40,
        "sunlight": 0.20,
        "earth": 0.20
    }
}

# --------------------------------
# LOAD RESEARCH DATA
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
    raise ValueError("Expected exactly five candidate sites.")

print("LUNAR EXPLORER - MISSION 3.2")
print("-----------------------------")
print("Candidate sites:", len(sites))

# --------------------------------
# NORMALIZATION
# --------------------------------

def normalize(values, lower_is_better):

    minimum = min(values)
    maximum = max(values)

    if maximum == minimum:
        return [0.5] * len(values)

    scores = []

    for value in values:

        if lower_is_better:
            score = (
                (maximum - value) /
                (maximum - minimum)
            )

        else:
            score = (
                (value - minimum) /
                (maximum - minimum)
            )

        scores.append(score)

    return scores

# --------------------------------
# CALCULATE SCENARIO RANKINGS
# --------------------------------

all_results = []
scenario_rankings = {}

for scenario_name, weights in scenarios.items():

    if abs(sum(weights.values()) - 1.0) > 0.000001:
        raise ValueError("Weights must total 100%.")

    slope_scores = normalize(
        [site["slope"] for site in sites],
        True
    )

    roughness_scores = normalize(
        [site["roughness"] for site in sites],
        True
    )

    sunlight_scores = normalize(
        [site["sunlight"] for site in sites],
        False
    )

    earth_scores = normalize(
        [site["earth"] for site in sites],
        False
    )

    results = []

    for i, site in enumerate(sites):

        final_score = (
            weights["slope"] * slope_scores[i]
            + weights["roughness"] * roughness_scores[i]
            + weights["sunlight"] * sunlight_scores[i]
            + weights["earth"] * earth_scores[i]
        )

        results.append({
            "scenario": scenario_name,
            "site": site["site"],
            "score": final_score
        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    scenario_rankings[scenario_name] = results

    print("\nSCENARIO:", scenario_name)
    print("--------------------------")

    for rank, result in enumerate(results, start=1):

        result["rank"] = rank

        print(
            rank,
            result["site"],
            "Score:",
            round(result["score"], 4)
        )

        all_results.append(result.copy())

# --------------------------------
# COMPARE RANKING CHANGES
# --------------------------------

print("\nRANKING COMPARISON")
print("------------------")

for site in sites:

    name = site["site"]

    print("\nSITE:", name)

    for scenario_name in scenarios:

        results = scenario_rankings[scenario_name]

        site_result = next(
            item for item in results
            if item["site"] == name
        )

        print(
            scenario_name,
            "Rank:",
            site_result["rank"]
        )

# --------------------------------
# EXPORT RESULTS
# --------------------------------

with open(
    OUTPUT_FILE,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    fieldnames = [
        "scenario",
        "site",
        "rank",
        "score"
    ]

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()

    for result in all_results:

        writer.writerow({
            "scenario": result["scenario"],
            "site": result["site"],
            "rank": result["rank"],
            "score": round(result["score"], 6)
        })

print("\nMISSION 3.2 COMPLETED")
print("---------------------")
print("Scenarios tested:", len(scenarios))
print("Candidate sites:", len(sites))
print("Total ranking records:", len(all_results))
print("Saved:", OUTPUT_FILE)

print("\nSCIENTIFIC LIMITATIONS")
print("1. Weights are experimental assumptions.")
print("2. Min-max normalization is relative to five sites.")
print("3. Measurement uncertainty is not included in this stage.")
print("4. Sunlight and Earth visibility uncertainty remain unknown.")
print("5. Scores are comparative suitability indicators,")
print("   not validated landing safety probabilities.")
