# LUNAR EXPLORER — Data Sources and Provenance

## Purpose

This document records the scientific sources, measurement status, and processing requirements for the data used in LUNAR EXPLORER.

## 1. Candidate regions

Source: NASA Artemis III candidate landing-region announcement.

https://www.nasa.gov/news-release/nasa-provides-update-on-artemis-iii-moon-landing-regions/

The five selected regions are Haworth, Malapert Massif, Mons Mouton, Mons Mouton Plateau, and Nobile Rim 1.

## 2. Terrain and slope

Source: NASA Goddard Planetary Geodesy Data Archive — Product 78.

https://pgda.gsfc.nasa.gov/products/78

Available products include elevation, slope, slope uncertainty, and elevation uncertainty.

Spatial resolution: 5 metres per pixel for the listed site-specific GeoTIFF products.

Coverage must be checked for each candidate region before extracting comparable values.

## 3. Surface roughness

Source: NASA Goddard Planetary Geodesy Data Archive — Product 90.

https://pgda.gsfc.nasa.gov/products/90

The LOLA Digital Roughness Maps provide height-residual spread measurements using different spatial baselines.

The roughness baseline and spatial resolution must be kept consistent across candidate regions.

## 4. Sunlight availability

Source: Lunar Reconnaissance Orbiter Camera — South Pole Percentage-Based Illumination Map.

https://data.lroc.im-ldi.com/lroc/view_rdr/WAC_POLE_ILL_PCT_SOUTH

Product resolution: 100 metres per pixel.

Coverage: 88°S to 90°S.

Observation period: 15 February 2010 to 5 February 2011, with supplemental observations.

Reference:

Speyerer, E. J., & Robinson, M. S. (2013). Persistently illuminated regions at the lunar poles: Ideal sites for future exploration. Icarus, 222(1), 122–136.

DOI: 10.1016/j.icarus.2012.10.010

## 5. Earth visibility

Earth visibility requires geometric line-of-sight analysis using lunar terrain and the Earth direction over a defined observation period.

NASA reference:

https://www.nasa.gov/glenn/glenn-expertise-space-exploration/scan/lunar-surface-propagation/

The existing Earth-visibility percentages are provisional and must not be represented as verified measurements.

## 6. Data verification status

| Variable | Status |
|---|---|
| Candidate-region names | Verified against NASA announcement |
| Slope | Source identified; extraction pending |
| Slope uncertainty | Source identified; extraction pending |
| Surface roughness | Source identified; extraction pending |
| Sunlight | Source identified; extraction pending |
| Earth visibility | Calculation required |
| Boulder density | Not established |

## 7. Research integrity

Previously used numerical values were provisional values supplied during project development. They are not independently verified scientific measurements.

They must be replaced or independently validated before the final scientific comparison is published.

All derived measurements must record their source, spatial resolution, units, extraction method, and processing date.