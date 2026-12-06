
// =====================================================
// LUNAR EXPLORER
// Interactive Research Dashboard
// JavaScript Data Engine
// =====================================================


// 1. CSV FILE LOCATIONS

const files = {
    research: "data/five_site_research.csv",
    sensitivity: "data/mission_3_2_weight_results.csv",
    comparison: "data/mission_3_3_model_comparison.csv",
    uncertainty: "data/mission_3_3_1_model_uncertainty_results.csv",
    stability: "data/mission_3_4_ranking_stability_results.csv"
};


// 2. CSV PARSER

function parseCSV(text) {

    const lines = text
        .replace(/^\uFEFF/, "")
        .trim()
        .split(/\r?\n/)
        .filter(line => line.trim() !== "");

    const headers = lines[0]
        .split(",")
        .map(header => header.trim());

    return lines.slice(1).map(line => {

        const values = line.split(",");
        const row = {};

        headers.forEach((header, index) => {

            const value = values[index]?.trim();

            row[header] =
                value !== "" && value !== undefined && !isNaN(Number(value))
                    ? Number(value)
                    : value;

        });

        return row;

    });

}


// 3. LOAD CSV FILE

async function loadCSV(filePath) {

    const response = await fetch(filePath);

    if (!response.ok) {
        throw new Error("Could not load: " + filePath);
    }

    const text = await response.text();

    return parseCSV(text);

}


// 4. LOAD ALL RESEARCH DATA

async function loadResearchData() {

    try {

        const [
            researchData,
            sensitivityData,
            comparisonData,
            uncertaintyData,
            stabilityData
        ] = await Promise.all([

            loadCSV(files.research),
            loadCSV(files.sensitivity),
            loadCSV(files.comparison),
            loadCSV(files.uncertainty),
            loadCSV(files.stability)

        ]);


        console.log("LUNAR EXPLORER DATA LOADED");

        console.log("Site Research:", researchData);
        console.log("Weight Sensitivity:", sensitivityData);
        console.log("Model Comparison:", comparisonData);
        console.log("Model Uncertainty:", uncertaintyData);
        console.log("Ranking Stability:", stabilityData);


        // CREATE ALL FOUR CHARTS

        createModelChart(comparisonData);

        createSensitivityChart(sensitivityData);

        createUncertaintyChart(uncertaintyData);

        createStabilityChart(stabilityData);


        // CREATE INTEGRATED RESULTS TABLE

        createStabilityTable(stabilityData);


        console.log("ALL DASHBOARD VISUALIZATIONS CREATED");

    }

    catch (error) {

        console.error("Dashboard loading error:", error);

    }

}


// 5. MODEL COMPARISON CHART

function createModelChart(data) {

    const canvas = document.getElementById("modelChart");

    if (!canvas) return;

    new Chart(canvas, {

        type: "bar",

        data: {

            labels: data.map(row => row.site),

            datasets: [

                {
                    label: "Model A",
                    data: data.map(row => row.model_a_score),
                    backgroundColor: "#3989ff",
                    borderRadius: 5
                },

                {
                    label: "Model B",
                    data: data.map(row => row.model_b_score),
                    backgroundColor: "#4de3ed",
                    borderRadius: 5
                }

            ]

        },

        options: {

            responsive: true,
            maintainAspectRatio: false,

            plugins: {

                legend: {
                    labels: {
                        color: "#eaf3ff"
                    }
                }

            },

            scales: {

                x: {
                    ticks: {
                        color: "#91a5bd"
                    },
                    grid: {
                        display: false
                    }
                },

                y: {
                    beginAtZero: true,

                    ticks: {
                        color: "#91a5bd"
                    },

                    grid: {
                        color: "rgba(255,255,255,0.08)"
                    },

                    title: {
                        display: true,
                        text: "Comparative Suitability Score",
                        color: "#91a5bd"
                    }
                }

            }

        }

    });

}


// 6. WEIGHT SENSITIVITY CHART

function createSensitivityChart(data) {

    const canvas = document.getElementById("sensitivityChart");

    if (!canvas) return;

    const scenarios = [...new Set(
        data.map(row => row.scenario)
    )];

    const sites = [...new Set(
        data.map(row => row.site)
    )];

    const colors = [
        "#4de3ed",
        "#3989ff",
        "#e6a65c",
        "#a78bfa",
        "#e879a9"
    ];

    const datasets = sites.map((site, index) => ({

        label: site,

        data: scenarios.map(scenario => {

            const result = data.find(
                row =>
                    row.site === site &&
                    row.scenario === scenario
            );

            return result ? result.rank : null;

        }),

        borderColor: colors[index],
        backgroundColor: colors[index],
        tension: 0.3

    }));


    new Chart(canvas, {

        type: "line",

        data: {
            labels: scenarios,
            datasets: datasets
        },

        options: {

            responsive: true,
            maintainAspectRatio: false,

            plugins: {

                legend: {
                    labels: {
                        color: "#eaf3ff"
                    }
                }

            },

            scales: {

                x: {
                    ticks: {
                        color: "#91a5bd"
                    },
                    grid: {
                        color: "rgba(255,255,255,0.05)"
                    }
                },

                y: {

                    reverse: true,
                    min: 1,
                    max: 5,

                    ticks: {
                        stepSize: 1,
                        color: "#91a5bd"
                    },

                    title: {
                        display: true,
                        text: "Candidate Rank (1 = Best)",
                        color: "#91a5bd"
                    },

                    grid: {
                        color: "rgba(255,255,255,0.08)"
                    }

                }

            }

        }

    });

}


// 7. MODEL UNCERTAINTY CHART

function createUncertaintyChart(data) {

    const canvas = document.getElementById("uncertaintyChart");

    if (!canvas) return;

    const modelA = data.filter(
        row => row.model === "Model A"
    );

    const modelB = data.filter(
        row => row.model === "Model B"
    );

    const sites = modelA.map(row => row.site);


    new Chart(canvas, {

        type: "bar",

        data: {

            labels: sites,

            datasets: [

                {
                    label: "Model A",
                    data: modelA.map(
                        row => row.rank_1_probability_percent
                    ),
                    backgroundColor: "#3989ff",
                    borderRadius: 5
                },

                {
                    label: "Model B",
                    data: modelB.map(
                        row => row.rank_1_probability_percent
                    ),
                    backgroundColor: "#4de3ed",
                    borderRadius: 5
                }

            ]

        },

        options: {

            responsive: true,
            maintainAspectRatio: false,

            plugins: {

                legend: {
                    labels: {
                        color: "#eaf3ff"
                    }
                }

            },

            scales: {

                x: {
                    ticks: {
                        color: "#91a5bd"
                    },
                    grid: {
                        display: false
                    }
                },

                y: {

                    beginAtZero: true,
                    max: 100,

                    ticks: {
                        color: "#91a5bd",
                        callback: value => value + "%"
                    },

                    title: {
                        display: true,
                        text: "First-place Frequency (%)",
                        color: "#91a5bd"
                    },

                    grid: {
                        color: "rgba(255,255,255,0.08)"
                    }

                }

            }

        }

    });

}


// 8. RANKING STABILITY CHART

function createStabilityChart(data) {

    const canvas = document.getElementById("stabilityChart");

    if (!canvas) return;


    const sites = data.map(row => row.site);


    new Chart(canvas, {

        type: "bar",

        data: {

            labels: sites,

            datasets: [

                {
                    label: "Weight Scenario Average Rank",

                    data: data.map(
                        row => row.scenario_average_rank
                    ),

                    backgroundColor: "#e6a65c",
                    borderRadius: 5
                },

                {
                    label: "Model A Uncertainty Average Rank",

                    data: data.map(
                        row => row.model_a_uncertainty_average_rank
                    ),

                    backgroundColor: "#3989ff",
                    borderRadius: 5
                },

                {
                    label: "Model B Uncertainty Average Rank",

                    data: data.map(
                        row => row.model_b_uncertainty_average_rank
                    ),

                    backgroundColor: "#4de3ed",
                    borderRadius: 5
                }

            ]

        },

        options: {

            responsive: true,
            maintainAspectRatio: false,

            plugins: {

                legend: {

                    position: "top",

                    labels: {
                        color: "#eaf3ff",
                        padding: 15
                    }

                },

                tooltip: {

                    callbacks: {

                        label: function(context) {

                            return context.dataset.label +
                                ": " +
                                Number(context.raw).toFixed(2);

                        }

                    }

                }

            },

            scales: {

                x: {

                    ticks: {
                        color: "#91a5bd"
                    },

                    grid: {
                        display: false
                    }

                },

                y: {

                    reverse: true,
                    min: 1,
                    max: 5,

                    ticks: {

                        stepSize: 1,
                        color: "#91a5bd"

                    },

                    title: {

                        display: true,
                        text: "Average Rank (1 = Best)",
                        color: "#91a5bd"

                    },

                    grid: {

                        color: "rgba(255,255,255,0.08)"

                    }

                }

            }

        }

    });

}


// 9. INTEGRATED RANKING STABILITY TABLE

function createStabilityTable(data) {

    const tableBody = document.getElementById(
        "stabilityTableBody"
    );

    if (!tableBody) return;


    tableBody.innerHTML = "";


    data.forEach(row => {

        const tableRow = document.createElement("tr");


        const values = [

            row.site,

            Number(row.scenario_average_rank).toFixed(2),

            Number(row.model_a_uncertainty_average_rank).toFixed(2),

            Number(row.model_b_uncertainty_average_rank).toFixed(2),

            Number(row.model_a_top_three_probability).toFixed(2) + "%",

            Number(row.model_b_top_three_probability).toFixed(2) + "%"

        ];


        values.forEach(value => {

            const cell = document.createElement("td");

            cell.textContent = value;

            cell.style.padding = "13px";

            cell.style.borderBottom =
                "1px solid rgba(255,255,255,0.08)";

            cell.style.color = "#eaf3ff";

            tableRow.appendChild(cell);

        });


        tableBody.appendChild(tableRow);

    });

}


// 10. START DASHBOARD

document.addEventListener("DOMContentLoaded", () => {

    loadResearchData();

});
