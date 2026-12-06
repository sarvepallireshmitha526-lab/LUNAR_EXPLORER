
import csv

sites = [
    {
        "site": "Haworth",
        "slope": 5.5,
        "slope_uncertainty": 1.2,
        "roughness_2025": 0.976,
        "roughness_uncertainty": 0.187,
        "sunlight_percent": 35,
        "earth_visibility_percent": 46,
        "boulder_density": "Not established"
    },
    {
        "site": "Malapert Massif",
        "slope": 5.6,
        "slope_uncertainty": 2.0,
        "roughness_2025": 1.052,
        "roughness_uncertainty": 0.167,
        "sunlight_percent": 31,
        "earth_visibility_percent": 41,
        "boulder_density": "Not established"
    },
    {
        "site": "Mons Mouton",
        "slope": 5.1,
        "slope_uncertainty": 1.6,
        "roughness_2025": 0.871,
        "roughness_uncertainty": 0.249,
        "sunlight_percent": 48,
        "earth_visibility_percent": 71,
        "boulder_density": "Not established"
    },
    {
        "site": "Mons Mouton Plateau",
        "slope": 7.4,
        "slope_uncertainty": 2.3,
        "roughness_2025": 0.934,
        "roughness_uncertainty": 0.298,
        "sunlight_percent": 45,
        "earth_visibility_percent": 74,
        "boulder_density": "Not established"
    },
    {
        "site": "Nobile Rim 1",
        "slope": 6.3,
        "slope_uncertainty": 0.9,
        "roughness_2025": 0.929,
        "roughness_uncertainty": 0.104,
        "sunlight_percent": 38,
        "earth_visibility_percent": 68,
        "boulder_density": "Not established"
    }
]

filename = "five_site_research.csv"

with open(filename, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=sites[0].keys()
    )

    writer.writeheader()
    writer.writerows(sites)

print("FIVE-SITE RESEARCH DATA")
print("-----------------------")

for site in sites:
    print(site["site"], "recorded")

print("\nTotal candidate sites:", len(sites))
print("Saved:", filename)
