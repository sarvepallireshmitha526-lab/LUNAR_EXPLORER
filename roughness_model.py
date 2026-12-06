
# LUNAR EXPLORER
# Mission 2.0 - Experimental Roughness Model

sites = {
    "Haworth": {
        "slope": 5.5,
        "roughness": 0.976,
        "sunlight": 35,
        "earth": 46
    },
    "Malapert Massif": {
        "slope": 5.6,
        "roughness": 1.052,
        "sunlight": 31,
        "earth": 41
    },
    "Mons Mouton": {
        "slope": 5.1,
        "roughness": 0.871,
        "sunlight": 48,
        "earth": 71
    },
    "Mons Mouton Plateau": {
        "slope": 7.4,
        "roughness": 0.934,
        "sunlight": 45,
        "earth": 74
    },
    "Nobile Rim 1": {
        "slope": 6.3,
        "roughness": 0.929,
        "sunlight": 38,
        "earth": 68
    }
}

# Experimental model weights
weights = {
    "terrain": 0.35,
    "sunlight": 0.25,
    "earth": 0.25,
    "roughness": 0.15
}

roughness_values = [
    data["roughness"] for data in sites.values()
]

minimum = min(roughness_values)
maximum = max(roughness_values)

results = []

for name, data in sites.items():

    # Terrain suitability
    terrain_score = (
        (15 - data["slope"]) / 15
    ) * 100

    # Relative roughness suitability
    if maximum == minimum:
        roughness_score = 100
    else:
        roughness_score = (
            (maximum - data["roughness"])
            / (maximum - minimum)
        ) * 100

    # Original three-parameter model
    original_score = (
        terrain_score * 0.40
        + data["sunlight"] * 0.30
        + data["earth"] * 0.30
    )

    # Experimental four-parameter model
    improved_score = (
        terrain_score * weights["terrain"]
        + data["sunlight"] * weights["sunlight"]
        + data["earth"] * weights["earth"]
        + roughness_score * weights["roughness"]
    )

    results.append({
        "site": name,
        "terrain": terrain_score,
        "roughness": roughness_score,
        "original": original_score,
        "improved": improved_score
    })

# Sort by experimental model score
results.sort(
    key=lambda item: item["improved"],
    reverse=True
)

print("\nLUNAR EXPLORER - MODEL COMPARISON")
print("=" * 75)

print(
    f"{'SITE':25}"
    f"{'TERRAIN':12}"
    f"{'ROUGHNESS':12}"
    f"{'MODEL A':12}"
    f"{'MODEL B':12}"
)

print("-" * 75)

for result in results:
    print(
        f"{result['site']:25}"
        f"{result['terrain']:10.2f}"
        f"{result['roughness']:12.2f}"
        f"{result['original']:12.2f}"
        f"{result['improved']:12.2f}"
    )

print("\nMODEL A: Original three-parameter model")
print("MODEL B: Experimental four-parameter model")

print("\nEXPERIMENTAL WINNER:")
print(results[0]["site"])

print("\nNOTE:")
print("Model B uses relative roughness normalization.")
print("Its weights are exploratory assumptions.")
print("Results are comparative, not landing safety probabilities.")
