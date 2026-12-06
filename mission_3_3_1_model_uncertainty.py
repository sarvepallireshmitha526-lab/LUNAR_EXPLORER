
# ============================================================
# LUNAR EXPLORER
# Mission 3.3.1 - Model-Based Uncertainty Analysis
#
# Objective:
# Evaluate the ranking stability of Model A and Model B
# under slope and surface roughness measurement uncertainty.
#
# Simulation count: 10,000
# Random seed: 42
# ============================================================

import csv
import random

# ------------------------------------------------------------
# 1. CONFIGURATION
# ------------------------------------------------------------

INPUT_FILE = "five_site_research.csv"
OUTPUT_FILE = "mission_3_3_1_model_uncertainty_results.csv"

SIMULATIONS = 10000
RANDOM_SEED = 42

random.seed(RANDOM_SEED)


# ------------------------------------------------------------
# 2. LOAD CANDIDATE SITE DATA
# ------------------------------------------------------------

sites = []

with open(INPUT_FILE, "r", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:

        sites.append({
            "site": row["site"],
            "slope": float(row["slope"]),
            "slope_uncertainty": float(row["slope_uncertainty"]),
            "roughness": float(row["roughness_2025"]),
            "roughness_uncertainty": float(row["roughness_uncertainty"]),
            "sunlight": float(row["sunlight_percent"]),
            "earth": float(row["earth_visibility_percent"])
        })


if len(sites) != 5:
    raise ValueError("Exactly five candidate sites are required.")


# ------------------------------------------------------------
# 3. MODEL A
# ------------------------------------------------------------

def calculate_model_a(site):

    terrain_score = ((15 - site["slope"]) / 15) * 100

    score = (
        0.40 * terrain_score
        + 0.30 * site["sunlight"]
        + 0.30 * site["earth"]
    )

    return score


# ------------------------------------------------------------
# 4. MODEL B
# ------------------------------------------------------------

def calculate_model_b(site, minimum, maximum):

    terrain_score = ((15 - site["slope"]) / 15) * 100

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


# ------------------------------------------------------------
# 5. INITIALIZE RESULT STORAGE
# ------------------------------------------------------------

models = ["Model A", "Model B"]

results = {}

for model in models:

    results[model] = {}

    for site in sites:

        results[model][site["site"]] = {
            "total_score": 0,
            "total_rank": 0,
            "rank_counts": {
                1: 0,
                2: 0,
                3: 0,
                4: 0,
                5: 0
            },
            "first_place_count": 0
        }


# ------------------------------------------------------------
# 6. MONTE CARLO SIMULATION
# ------------------------------------------------------------

print("\n==============================================")
print(" LUNAR EXPLORER - MISSION 3.3.1")
print(" MODEL-BASED UNCERTAINTY ANALYSIS")
print("==============================================")

print("\nRunning", SIMULATIONS, "simulations...")

for simulation in range(SIMULATIONS):

    simulated_sites = []

    # Generate uncertain measurements for every site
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
            "sunlight": site["sunlight"],
            "earth": site["earth"]

        })

    # Recalculate roughness normalization for Model B
    roughness_values = [
        site["roughness"] for site in simulated_sites
    ]

    minimum = min(roughness_values)
    maximum = max(roughness_values)

    # --------------------------------------------------------
    # MODEL A SIMULATION
    # --------------------------------------------------------

    model_a_scores = []

    for site in simulated_sites:

        score = calculate_model_a(site)

        model_a_scores.append({
            "site": site["site"],
            "score": score
        })

    model_a_scores.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    # Record Model A rankings
    for rank, item in enumerate(model_a_scores, start=1):

        site_name = item["site"]

        results["Model A"][site_name]["total_score"] += item["score"]

        results["Model A"][site_name]["total_rank"] += rank

        results["Model A"][site_name]["rank_counts"][rank] += 1

        if rank == 1:
            results["Model A"][site_name]["first_place_count"] += 1

    # --------------------------------------------------------
    # MODEL B SIMULATION
    # --------------------------------------------------------

    model_b_scores = []

    for site in simulated_sites:

        score = calculate_model_b(
            site,
            minimum,
            maximum
        )

        model_b_scores.append({
            "site": site["site"],
            "score": score
        })

    model_b_scores.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    # Record Model B rankings
    for rank, item in enumerate(model_b_scores, start=1):

        site_name = item["site"]

        results["Model B"][site_name]["total_score"] += item["score"]

        results["Model B"][site_name]["total_rank"] += rank

        results["Model B"][site_name]["rank_counts"][rank] += 1

        if rank == 1:
            results["Model B"][site_name]["first_place_count"] += 1


# ------------------------------------------------------------
# 7. CALCULATE FINAL STATISTICS
# ------------------------------------------------------------

output_rows = []

for model in models:

    for site in sites:

        site_name = site["site"]

        data = results[model][site_name]

        mean_score = data["total_score"] / SIMULATIONS

        average_rank = data["total_rank"] / SIMULATIONS

        first_place_probability = (
            data["first_place_count"] / SIMULATIONS
        ) * 100

        output_rows.append({

            "model": model,
            "site": site_name,
            "mean_score": round(mean_score, 4),
            "average_rank": round(average_rank, 4),
            "rank_1_probability_percent": round(
                first_place_probability, 2
            ),
            "rank_1_count": data["rank_counts"][1],
            "rank_2_count": data["rank_counts"][2],
            "rank_3_count": data["rank_counts"][3],
            "rank_4_count": data["rank_counts"][4],
            "rank_5_count": data["rank_counts"][5]

        })


# ------------------------------------------------------------
# 8. EXPORT RESULTS TO CSV
# ------------------------------------------------------------

fieldnames = [
    "model",
    "site",
    "mean_score",
    "average_rank",
    "rank_1_probability_percent",
    "rank_1_count",
    "rank_2_count",
    "rank_3_count",
    "rank_4_count",
    "rank_5_count"
]

with open(
    OUTPUT_FILE,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()
    writer.writerows(output_rows)


# ------------------------------------------------------------
# 9. DISPLAY RESULTS
# ------------------------------------------------------------

print("\n==============================================")
print(" MODEL-BASED UNCERTAINTY RESULTS")
print("==============================================")

for model in models:

    print("\n", model)
    print("-" * 75)

    print(
        f"{'Site':<25}"
        f"{'Mean Score':<15}"
        f"{'Avg Rank':<12}"
        f"{'Rank 1 (%)':<12}"
    )

    for site in sites:

        site_name = site["site"]

        data = results[model][site_name]

        mean_score = data["total_score"] / SIMULATIONS

        average_rank = data["total_rank"] / SIMULATIONS

        probability = (
            data["first_place_count"] / SIMULATIONS
        ) * 100

        print(
            f"{site_name:<25}"
            f"{mean_score:<15.4f}"
            f"{average_rank:<12.4f}"
            f"{probability:<12.2f}"
        )


# ------------------------------------------------------------
# 10. IDENTIFY MOST FREQUENTLY TOP-RANKED SITE
# ------------------------------------------------------------

print("\n==============================================")
print(" TOP-RANKING SITE ANALYSIS")
print("==============================================")

for model in models:

    best_site = max(
        sites,
        key=lambda site: results[model][site["site"]]["first_place_count"]
    )

    site_name = best_site["site"]

    count = results[model][site_name]["first_place_count"]

    probability = (count / SIMULATIONS) * 100

    print("\n", model)

    print("Most frequently ranked first:", site_name)

    print("First-place count:", count)

    print("First-place probability:", round(probability, 2), "%")


# ------------------------------------------------------------
# 11. COMPLETION
# ------------------------------------------------------------

print("\n==============================================")
print(" MISSION 3.3.1 COMPLETED")
print("==============================================")

print("\nTotal simulations:", SIMULATIONS)

print("Random seed:", RANDOM_SEED)

print("Output file:", OUTPUT_FILE)

print("\nImportant limitations:")
print("1. Slope and roughness uncertainties use uniform distributions.")
print("2. Sunlight and Earth visibility are held constant.")
print("3. Measurement uncertainties are treated as independent.")
print("4. Model B roughness normalization is recalculated")
print("   during every simulation.")
print("5. Scores are comparative suitability indicators,")
print("   not landing-success probabilities.")

print("\nLUNAR EXPLORER - Mission 3.3.1 finished successfully.")
