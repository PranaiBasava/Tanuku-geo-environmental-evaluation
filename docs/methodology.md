# Methodology

This describes how the 2021 project was carried out, as recorded in the project report (chapter 3) and the presentation. The land use / land cover classes were mapped by visual interpretation of satellite images and on-screen digitizing. No automated or machine-learning classification was used.

## Data

Satellite data

- IRS-P6 (Resourcesat) LISS-III geocoded false-colour composite (FCC) images for 2009 and 2020, as stated in the report. Interpretation was done on 1:50,000 scale products.
- The report lists four 2020 scene dates: 9 and 19 February 2020 (Rabi season) and 9 and 19 April 2020 (labelled Kharif season). No 2009 scene dates are given.
- Sentinel imagery downloaded from the Copernicus Open Access Hub (scihub.copernicus.eu). It appears as Fig 3.2 in the report.
- Satellite data was provided through the INDO-EU collaborative research project SPRING at S.R.K.R. Engineering College (Principal Investigator Dr. P.A.R.K. Raju). The report also says the data was supplied by the National Remote Sensing Agency, Hyderabad.

Collateral data

- Survey of India toposheets
- Geological Survey of India geology and minerals map of West Godavari district, 1:250,000
- West Godavari district drainage and irrigation map prepared by the Geospatial Information Centre, Department of Civil Engineering, S.R.K.R. Engineering College (funded by the NRDMS and ESS divisions, Department of Science and Technology)
- Temperature: Handbook of Statistics 2015, West Godavari district (Chief Planning Officer, Eluru)
- Rainfall: 2018 mandal-wise rainfall from APSDPS (Andhra Pradesh State Development Planning Society)
- Published reports and maps on climate, lithology, hydrology, geomorphology, land use and ground water

Field data

- Field checks of areas that were doubtful after the first interpretation, with photographs and notes on terrain, cropping pattern, land use change and ground water.

## Software

| Software | Used for |
|---|---|
| ERDAS Imagine 9.2 | Processing the satellite images |
| ArcMap 10.1 | Visual interpretation, on-screen digitizing, overlays, area calculation, map layouts |
| ArcCatalog 10.1 | Managing the spatial database (layers) |
| Arc/Edit module | Cleaning line and polygon errors and building topology |
| MS Office | Report, tables and charts |

## Steps

The flowchart is in [../slides/methodology_flowchart.jpg](../slides/methodology_flowchart.jpg).

1. Collect collateral data (toposheets, geology map, climate and rainfall records, published reports). Obtain and process the LISS-III images in ERDAS Imagine.
2. Interpret the images visually and digitize features on screen in ArcGIS to build the spatial database. Interpretation was done at 1:50,000. Thematic layers were prepared at 1:25,000.
3. Clean and edit each layer to remove digitizing errors (dangling nodes, overshoots, undershoots) with the Arc/Edit module, then build topology for each layer.
4. Label point, line and polygon features with codes. Project and transform each layer to a polyconic projection with coordinates in metres.
5. Produce six thematic layers:
   - settlements and transport network
   - drainage and surface water bodies
   - geology
   - geomorphology
   - ground water potential zones
   - land use / land cover (2009 and 2020)
6. Integrate the layers by manual overlay and GIS overlay. The theme with the most polygons is used as the base map.
7. Check doubtful areas in the field (ground truth) and finalise the maps.
8. Compare land use / land cover between 2009 and 2020 (land use dynamics), then carry out the integrated analysis and write conclusions.

## Land use / land cover classes

The report follows the National Remote Sensing Centre (NRSC/ISRO) land use / land cover classification. Classes mapped in the study area:

- 2009 map: built-up land, double crop, plantation mixed with crop, plantation, fallow land, canal or channel, drain, tanks
- 2020 map: built-up land, double crop, crop land, plantation, fallow land, canal, drain, tanks, aquaculture, industry, poultry

The two years do not use the same class list. See [limitations.md](limitations.md).
