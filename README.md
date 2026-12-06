# 🌕 LUNAR EXPLORER
### Comparative Terrain Analysis of Artemis III Candidate Landing Regions

**LUNAR EXPLORER** is a lunar geospatial research project focused on understanding and comparing terrain characteristics across five candidate regions near the Moon's south pole.

The project uses NASA lunar terrain data, Python-based raster processing, comparative modelling and an interactive dashboard.

## 🎯 Research Objectives

- Explore terrain characteristics of lunar south-pole regions.
- Process NASA lunar raster datasets using Python.
- Investigate slope characteristics at candidate landing regions.
- Develop a transparent comparative analysis methodology.
- Present research findings through an interactive dashboard.

## 🌑 Study Regions

1. Haworth
2. Malapert Massif
3. Mons Mouton
4. Mons Mouton Plateau
5. Nobile Rim 1

## 🛰️ Data Source

**NASA Lunar Orbiter Laser Altimeter (LOLA)**

Dataset: LOLA Digital Slope Map  
File: `LDSM_80S_80MPP_ADJ.TIF`  
Spatial resolution: 80 metres per pixel  
Coordinate system: Moon 2015 — South Polar Stereographic  
Data format: GeoTIFF  
Measurement: Slope in degrees

Official source: https://pgda.gsfc.nasa.gov/products/90

The original raster is approximately 241 MB and is not included in this GitHub repository. Users should obtain it from the official NASA source.

## 🐍 Technologies Used

- Python
- NumPy
- Pandas
- Rasterio
- HTML
- CSS
- JavaScript
- Chart.js

## 📊 Current Development Status

### Completed
- Initial comparative research framework.
- Prototype suitability models.
- Weight sensitivity and uncertainty experiments using provisional inputs.
- Interactive dashboard development.
- NASA lunar slope raster download.
- Raster metadata inspection.
- Initial slope statistics for the full raster.

### In Progress
- Verification of spatial boundaries for the five study regions.
- Extraction of site-specific slope statistics.
- Rebuilding the comparative analysis using traceable source data.

## ⚠️ Scientific Limitations

Earlier prototype numerical inputs were illustrative and were not independently verified against scientific source datasets.

The earlier model rankings and uncertainty simulations must not be interpreted as validated landing-site recommendations or actual landing-success probabilities.

The current whole-raster slope statistics do not represent the individual candidate regions.

This project does not establish actual landing safety.

## 🚀 Future Improvements

- Extract comparable terrain statistics for all five regions.
- Integrate additional verified lunar datasets.
- Improve uncertainty analysis using documented measurement uncertainties.
- Expand geospatial visualisation.
- Improve the interactive research dashboard.

## 👩‍💻 Project Purpose

LUNAR EXPLORER is an independent student research project exploring the application of programming, geospatial data processing and analytical modelling to planetary exploration.

The goal is to develop practical skills in scientific data handling, spatial analysis, research methodology and technical communication.