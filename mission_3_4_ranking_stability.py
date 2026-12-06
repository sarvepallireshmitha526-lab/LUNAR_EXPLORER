
# ============================================================
# LUNAR EXPLORER
# Mission 3.4 - Integrated Ranking Stability Analysis
#
# Objective:
# Integrate weight sensitivity, model comparison,
# and model-based uncertainty results.
#
# This analysis compares independent ranking methods.
# It does not create an artificial combined suitability score.
# ============================================================

import csv

# ------------------------------------------------------------
# 1. FILE CONFIGURATION
# ------------------------------------------------------------

WEIGHT_FILE = "mission_3_2_weight_results.csv"

MODEL_FILE = "mission_3_3_model_comparison.csv"

UNCERTAINTY_FILE = "mission_3_3_1_model_uncertainty_results.csv"

OUTPUT_FILE = "mission_3_4_ranking_stability_results.csv"

EXPECTED_SITES = [
    "Haworth",
    "Malapert Massif",
    "Mons Mouton",
    "Mons Mouton Plateau",
    "Nobile Rim 1"
]


# ------------------------------------------------------------
# 2. LOAD CSV DATA
# ------------------------------------------------------------

def load_csv(filename):

    with open(filename, "r", encoding="utf-8") as file:

        return list(csv.DictReader(file))


weight_data = load_csv(WEIGHT_FILE)

model_data = load_csv(MODEL_FILE)

uncertainty_data = load_csv(UNCERTAINTY_FILE)


# ------------------------------------------------------------
# 3. VALIDATE INPUT DATA
# ------------------------------------------------------------

if len(weight_data) != 25:
    raise ValueError("Weight sensitivity file must contain 25 rows.")

if len(model_data) != 5:
    raise ValueError("Model comparison file must contain 5 rows.")

if len(uncertainty_data) != 10:
    raise ValueError("Model uncertainty file must contain 10 rows.")

print("\nInput files loaded successfully.")


# ------------------------------------------------------------
# 4. INITIALIZE SITE RESULTS
# ------------------------------------------------------------

results = {}

for site in EXPECTED_SITES:

    results[site] = {

        "scenario_rank_1_count": 0,
        "scenario_rank_2_count": 0,
        "scenario_rank_3_count": 0,
        "scenario_rank_4_count": 0,
        "scenario_rank_5_count": 0,

        "scenario_rank_total": 0,

        "model_a_baseline_rank": 0,
        "model_b_baseline_rank": 0,

        "model_a_uncertainty_mean_rank": 0,
        "model_b_uncertainty_mean_rank": 0,

        "model_a_first_probability": 0,
        "model_b_first_probability": 0,

        "model_a_top_three_probability": 0,
        "model_b_top_three_probability": 0,

        "model_a_mean_score": 0,
        "model_b_mean_score": 0

    }


# ------------------------------------------------------------
# 5. ANALYZE WEIGHT SENSITIVITY
# ------------------------------------------------------------

print("\n==============================================")
print(" WEIGHT SENSITIVITY ANALYSIS")
print("==============================================")

for row in weight_data:

    site = row["site"]
    rank = int(row["rank"])

    if site not in results:
        raise ValueError("Unexpected site: " + site)

    results[site]["scenario_rank_" + str(rank) + "_count"] += 1

    results[site]["scenario_rank_total"] += rank


for site in EXPECTED_SITES:

    data = results[site]

    average_rank = data["scenario_rank_total"] / 5

    print(
        site,
        "| Average scenario rank:",
        round(average_rank, 2),
        "| First-place count:",
        data["scenario_rank_1_count"]
    )


# ------------------------------------------------------------
# 6. ANALYZE MODEL A VS MODEL B
# ------------------------------------------------------------

print("\n==============================================")
print(" BASELINE MODEL COMPARISON")
print("==============================================")

for row in model_data:

    site = row["site"]

    results[site]["model_a_baseline_rank"] = int(
        row["model_a_rank"]
    )

    results[site]["model_b_baseline_rank"] = int(
        row["model_b_rank"]
    )

    results[site]["model_a_mean_score"] = float(
        row["model_a_score"]
    )

    results[site]["model_b_mean_score"] = float(
        row["model_b_score"]
    )

    print(
        site,
        "| Model A rank:",
        row["model_a_rank"],
        "| Model B rank:",
        row["model_b_rank"]
    )


# ------------------------------------------------------------
# 7. ANALYZE MODEL-BASED UNCERTAINTY
# ------------------------------------------------------------

print("\n==============================================")
print(" UNCERTAINTY ANALYSIS")
print("==============================================")

for row in uncertainty_data:

    site = row["site"]
    model = row["model"]

    average_rank = float(row["average_rank"])

    first_probability = float(
        row["rank_1_probability_percent"]
    )

    # Calculate probability of appearing in the top three
    top_three_count = (
        int(row["rank_1_count"])
        + int(row["rank_2_count"])
        + int(row["rank_3_count"])
    )

    top_three_probability = (
        top_three_count / 10000
    ) * 100

    if model == "Model A":

        results[site]["model_a_uncertainty_mean_rank"] = average_rank

        results[site]["model_a_first_probability"] = first_probability

        results[site]["model_a_top_three_probability"] = (
            top_three_probability
        )

    elif model == "Model B":

        results[site]["model_b_uncertainty_mean_rank"] = average_rank

        results[site]["model_b_first_probability"] = first_probability

        results[site]["model_b_top_three_probability"] = (
            top_three_probability
        )

    print(
        model,
        "|",
        site,
        "| First-place probability:",
        first_probability,
        "%",
        "| Top-three probability:",
        round(top_three_probability, 2),
        "%"
    )


# ------------------------------------------------------------
# 8. CALCULATE INTEGRATED RANKING INDICATORS
# ------------------------------------------------------------

output_rows = []

for site in EXPECTED_SITES:

    data = results[site]

    scenario_average_rank = (
        data["scenario_rank_total"] / 5
    )

    # Number of approaches placing the site in the top three:
    # Five weight scenarios + two baseline models.
    # The two uncertainty models are reported separately
    # using their top-three probabilities.

    top_three_scenario_count = (
        data["scenario_rank_1_count"]
        + data["scenario_rank_2_count"]
        + data["scenario_rank_3_count"]
    )

    top_three_baseline_count = (
        int(data["model_a_baseline_rank"] <= 3)
        + int(data["model_b_baseline_rank"] <= 3)
    )

    output_rows.append({

        "site": site,

        "scenario_average_rank": round(
            scenario_average_rank, 4
        ),

        "scenario_first_place_count": (
            data["scenario_rank_1_count"]
        ),

        "scenario_top_three_count": (
            top_three_scenario_count
        ),

        "model_a_baseline_rank": (
            data["model_a_baseline_rank"]
        ),

        "model_b_baseline_rank": (
            data["model_b_baseline_rank"]
        ),

        "model_a_baseline_score": (
            data["model_a_mean_score"]
        ),

        "model_b_baseline_score": (
            data["model_b_mean_score"]
        ),

        "model_a_uncertainty_average_rank": (
            round(data["model_a_uncertainty_mean_rank"], 4)
        ),

        "model_b_uncertainty_average_rank": (
            round(data["model_b_uncertainty_mean_rank"], 4)
        ),

        "model_a_first_place_probability": (
            data["model_a_first_probability"]
        ),

        "model_b_first_place_probability": (
            data["model_b_first_probability"]
        ),

        "model_a_top_three_probability": (
            round(data["model_a_top_three_probability"], 2)
        ),

        "model_b_top_three_probability": (
            round(data["model_b_top_three_probability"], 2)
        )

    })


# ------------------------------------------------------------
# 9. EXPORT INTEGRATED RESULTS
# ------------------------------------------------------------

fieldnames = list(output_rows[0].keys())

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
# 10. FINAL RANKING STABILITY REPORT
# ------------------------------------------------------------

print("\n==============================================")
print(" MISSION 3.4 - FINAL STABILITY REPORT")
print("==============================================")

print(
    f"{'Candidate Site':<25}"
    f"{'Scenario Avg':<15}"
    f"{'A Rank':<10}"
    f"{'B Rank':<10}"
)

for row in output_rows:

    print(
        f"{row['site']:<25}"
        f"{row['scenario_average_rank']:<15.2f}"
        f"{row['model_a_baseline_rank']:<10}"
        f"{row['model_b_baseline_rank']:<10}"
    )


# ------------------------------------------------------------
# 11. IDENTIFY MOST CONSISTENT CANDIDATE
# ------------------------------------------------------------

most_consistent = min(
    output_rows,
    key=lambda row: (
        row["scenario_average_rank"],
        row["model_a_uncertainty_average_rank"],
        row["model_b_uncertainty_average_rank"]
    )
)

print("\n==============================================")
print(" OVERALL RANKING STABILITY")
print("==============================================")

print(
    "Most consistently preferred candidate:",
    most_consistent["site"]
)

print(
    "Average rank across five weight scenarios:",
    most_consistent["scenario_average_rank"]
)

print(
    "Model A first-place probability:",
    most_consistent["model_a_first_place_probability"],
    "%"
)

print(
    "Model B first-place probability:",
    most_consistent["model_b_first_place_probability"],
    "%"
)


# ------------------------------------------------------------
# 12. COMPLETION
# ------------------------------------------------------------

print("\n==============================================")
print(" MISSION 3.4 COMPLETED SUCCESSFULLY")
print("==============================================")

print("Output file:", OUTPUT_FILE)

print("\nImportant methodological notes:")

print("1. Weight scenarios, baseline models, and uncertainty")
print("   simulations are kept as separate evidence sources.")

print("2. Their scores are not directly combined.")

print("3. Uncertainty probabilities depend on the stated")
print("   measurement and simulation assumptions.")

print("4. This analysis does not establish actual landing safety.")

print("\nLUNAR EXPLORER - Mission 3.4 finished.")
