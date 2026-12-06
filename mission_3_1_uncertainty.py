
# LUNAR EXPLORER
# Mission 3.1 - Uncertainty-Aware Analysis

import csv
import random
from collections import defaultdict

# --------------------------------
# CONFIGURATION
# --------------------------------

INPUT_FILE = "five_site_research.csv"
OUTPUT_FILE = "mission_3_1_uncertainty_results.csv"

SIMULATIONS = 10000
RANDOM_SEED = 42

random.seed(RANDOM_SEED)

# --------------------------------
# LOAD FIVE-SITE DATASET
# --------------------------------

sites = []

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        sites.append({
            "site": row["site"],
            "slope": float(row["slope"]),
            "slope_uncertainty": float(row["slope_uncertainty"]),
            "roughness": float(row["roughness_2025"]),
            "roughness_uncertainty": float(
                row["roughness_uncertainty"]
            ),
            "sunlight": float(row["sunlight_percent"]),
            "earth": float(row["earth_visibility_percent"])
        })

print("LUNAR EXPLORER - MISSION 3.1")
print("-----------------------------")
print("Candidate sites:", len(sites))
print("Simulations:", SIMULATIONS)

# --------------------------------
# NORMALIZATION FUNCTION
# --------------------------------

def normalize(values, lower_is_better):

    minimum = min(values)
    maximum = max(values)

    if maximum == minimum:
        return [0.5] * len(values)

    scores = []

    for value in values:

        if lower_is_better:
            score = (maximum - value) / (maximum - minimum)

        else:
            score = (value - minimum) / (maximum - minimum)

        scores.append(score)

    return scores

# --------------------------------
# SUITABILITY SCORING
# --------------------------------

def calculate_scores(data):

    slope_scores = normalize(
        [site["slope"] for site in data],
        True
    )

    roughness_scores = normalize(
        [site["roughness"] for site in data],
        True
    )

    sunlight_scores = normalize(
        [site["sunlight"] for site in data],
        False
    )

    earth_scores = normalize(
        [site["earth"] for site in data],
        False
    )

    results = []

    for i, site in enumerate(data):

        # Temporary equal-weight baseline

        final_score = (
            0.25 * slope_scores[i] +
            0.25 * roughness_scores[i] +
            0.25 * sunlight_scores[i] +
            0.25 * earth_scores[i]
        )

        results.append({
            "site": site["site"],
            "score": final_score
        })

    return sorted(
        results,
        key=lambda item: item["score"],
        reverse=True
    )

# --------------------------------
# NOMINAL BASELINE RANKING
# --------------------------------

baseline = calculate_scores(sites)

print("\nNOMINAL BASELINE RANKING")
print("------------------------")

for rank, result in enumerate(baseline, start=1):

    print(
        rank,
        result["site"],
        round(result["score"], 4)
    )

# --------------------------------
# MONTE CARLO SIMULATION
# --------------------------------

rank_counts = defaultdict(
    lambda: [0] * len(sites)
)

first_place_counts = defaultdict(int)
score_totals = defaultdict(float)

for simulation in range(SIMULATIONS):

    simulated_sites = []

    for site in sites:

        simulated_slope = random.uniform(
            site["slope"] - site["slope_uncertainty"],
            site["slope"] + site["slope_uncertainty"]
        )

        simulated_roughness = random.uniform(
            site["roughness"] - site["roughness_uncertainty"],
            site["roughness"] + site["roughness_uncertainty"]
        )

        simulated_sites.append({
            "site": site["site"],
            "slope": simulated_slope,
            "roughness": simulated_roughness,

            # Uncertainty not yet established:
            # Keep these fixed provisionally.

            "sunlight": site["sunlight"],
            "earth": site["earth"]
        })

    simulation_results = calculate_scores(
        simulated_sites
    )

    for rank, result in enumerate(
        simulation_results,
        start=1
    ):

        name = result["site"]

        rank_counts[name][rank - 1] += 1
        score_totals[name] += result["score"]

        if rank == 1:
            first_place_counts[name] += 1

# --------------------------------
# FINAL UNCERTAINTY RESULTS
# --------------------------------

print("\nMONTE CARLO RESULTS")
print("-------------------")

final_results = []

for site in sites:

    name = site["site"]

    probability = (
        first_place_counts[name] / SIMULATIONS
    ) * 100

    average_score = (
        score_totals[name] / SIMULATIONS
    )

    result = {
        "site": name,
        "mean_score": round(average_score, 5),
        "rank_1_probability_percent": round(
            probability, 2
        )
    }

    for rank in range(len(sites)):

        result[f"rank_{rank + 1}_count"] = (
            rank_counts[name][rank]
        )

    final_results.append(result)

    print("\nSite:", name)
    print("Mean score:", round(average_score, 5))
    print("Probability of rank 1:", round(probability, 2), "%")

    print("Rank distribution:")

    for rank in range(len(sites)):

        percentage = (
            rank_counts[name][rank] / SIMULATIONS
        ) * 100

        print(
            "Rank", rank + 1,
            ":", round(percentage, 2), "%"
        )

# --------------------------------
# EXPORT RESULTS
# --------------------------------

final_results.sort(
    key=lambda item: item["rank_1_probability_percent"],
    reverse=True
)

with open(
    OUTPUT_FILE,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=final_results[0].keys()
    )

    writer.writeheader()
    writer.writerows(final_results)

print("\nMISSION 3.1 COMPLETED")
print("---------------------")
print("Simulations completed:", SIMULATIONS)
print("Sites preserved:", len(sites))
print("Results saved:", OUTPUT_FILE)

print("\nSCIENTIFIC LIMITATIONS")
print("1. Uncertainty bounds are treated as uniform ranges.")
print("2. Sunlight and Earth visibility are held fixed.")
print("3. Equal weights are provisional.")
print("4. Scores are relative to these five candidates.")
print("5. Results are not validated landing safety probabilities.")
