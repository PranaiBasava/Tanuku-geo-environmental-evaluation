# Geo-Environmental Evaluation of Tanuku and Its Environs Using Geospatial Technologies

This is a B.Tech Civil Engineering team project, completed in 2021 at S.R.K.R. Engineering College, Bhimavaram, India. The team mapped the land and water resources of a 69.93 sq km deltaic area around Tanuku, Andhra Pradesh, from satellite images and field checks. It also measured how land use changed between 2009 and 2020.

Key figures

| | |
|---|---|
| Study area | 69.93 sq km, Tanuku and Undrajavaram mandals, West Godavari district |
| Thematic layers produced | 6 (settlements and transport, drainage, geology, geomorphology, ground water potential, land use / land cover) |
| Built-up land, 2009 to 2020 | 10.91 to 16.64 sq km (+5.73 sq km, +52.6%) |
| Agricultural land, 2009 to 2020 | 57.96 to 52.70 sq km (-5.26 sq km, -9.1%) |
| Tanks, canals and drains, 2009 to 2020 | 1.09 to 0.54 sq km (-51%) |
| Method | Visual interpretation and on-screen digitizing in ArcGIS, GIS overlay, field checks |

Two-page summary: [docs/project_brief_2page.pdf](docs/project_brief_2page.pdf). Full report: [docs/project_report_cleaned.pdf](docs/project_report_cleaned.pdf).

## 1. Why it matters

Tanuku is in West Godavari district, known as the rice granary of Andhra Pradesh. The land is a deltaic plain irrigated by a dense network of canals and drains. As the town grows, farmland, tanks and drainage channels come under pressure. Planners need current maps of land, water and terrain to decide where growth can go and which water infrastructure needs protecting. This project built that base for Tanuku and its surrounding villages and measured eleven years of change.

## 2. Study area

<img src="maps/01_location_map_satellite_FCC.jpg" alt="Study area on a false-colour satellite image" width="420">

- Location: Tanuku and Undrajavaram mandals, West Godavari district, Andhra Pradesh, India.
- Extent: 16°42' N to 16°48' N, 81°39' E to 81°42' E. Area 69.93 sq km.
- Bounded by Undrajavaram and Palangi to the north and east, Kondayyapalem to the west and Velpuru to the south.
- A flat deltaic plain on fluvial alluvium, mostly clayey soil, with a connected irrigation and drainage network.
- Rainfall in 2018 was 833.5 mm in Tanuku mandal and 894.0 mm in Undrajavaram mandal (APSDPS).
- The national highway NH216A (Chennai-Kolkata) and the Vijayawada-Nidadavolu railway loop line pass through the area.

The image above is the false-colour composite used for the location map. Vegetation shows red and built-up land shows blue-grey.

## 3. Data and tools

| Data | Source |
|---|---|
| Satellite images, 2009 and 2020 | IRS-P6 (Resourcesat) LISS-III geocoded false-colour composites, as stated in the report. Also Sentinel imagery from the Copernicus Open Access Hub. Provided through the college's INDO-EU SPRING research project. |
| Topographic maps | Survey of India toposheets |
| Geology | Geological Survey of India geology and minerals map of West Godavari district, 1:250,000 |
| Drainage and irrigation | District map by the Geospatial Information Centre, S.R.K.R. Engineering College |
| Climate | Temperature from Handbook of Statistics 2015, West Godavari district. Rainfall (2018) from APSDPS. |
| Field data | Field checks with photographs |

Software: ERDAS Imagine 9.2 (image processing), ArcMap 10.1 and ArcCatalog 10.1 (digitizing, spatial database, overlays, layouts), Arc/Edit (topology cleaning), MS Office.

## 4. Method

<img src="slides/methodology_flowchart.jpg" alt="Methodology flowchart" width="560">

1. Collect collateral data and process the satellite images in ERDAS Imagine.
2. Interpret the images visually and digitize features on screen in ArcGIS. Interpretation was done at 1:50,000 and the thematic layers at 1:25,000.
3. Clean each layer of digitizing errors (dangling nodes, overshoots, undershoots) and build topology.
4. Code the point, line and polygon features. Project every layer to a polyconic projection in metres.
5. Produce six thematic layers: settlements and transport, drainage and surface water, geology, geomorphology, ground water potential zones, and land use / land cover for 2009 and 2020.
6. Integrate the layers by manual and GIS overlay, using the theme with the most polygons as the base map.
7. Check doubtful areas in the field and finalise the maps.
8. Compare the 2009 and 2020 land use maps and write the integrated analysis.

The classification was done by visual interpretation and manual digitizing, not by automated or machine-learning classification. Full details are in [docs/methodology.md](docs/methodology.md).

## 5. Results: land use / land cover change, 2009 to 2020

| 2009 | 2020 |
|---|---|
| <img src="maps/07_land_use_land_cover_2009.png" alt="Land use / land cover 2009" width="400"> | <img src="maps/08_land_use_land_cover_2020.png" alt="Land use / land cover 2020" width="400"> |

| Class | 2009 (sq km) | 2020 (sq km) | Change |
|---|---|---|---|
| Built-up land | 10.911 | 16.645 | +5.734 (+52.6%) |
| Double crop | 48.366 | 51.100 | +2.734 (+5.7%) |
| Plantation with mixed crop | 8.570 | no 2020 class | |
| Plantation | 0.500 | 0.178 | -0.322 (-64.4%) |
| Fallow land | 0.522 | 1.420 | +0.898 (+172.3%) |
| Canal / channel | 0.586 | 0.355 | -0.231 (-39.4%) |
| Drain | 0.083 | 0.065 | -0.018 (-21.7%) |
| Tanks | 0.424 | 0.116 | -0.308 (-72.6%) |
| Aquaculture | not mapped | 0.034 | new |

Built-up land grew by about half in eleven years, from 15.6% to 23.8% of the study area. The largest additions were south of Tanuku towards Velpuru and on the north-east side of the town. Agricultural land fell by 5.26 sq km, about the same amount. The area under tanks, canals and drains roughly halved. Aquaculture, industry and poultry appear on the 2020 map. Double crop rose on paper, but the 2009 class "plantation with mixed crop" has no 2020 equivalent, so part of that rise is a change in classes rather than new farmland.

Full tables: [docs/results.md](docs/results.md). Data: [docs/landuse_2009_2020.csv](docs/landuse_2009_2020.csv).

## 6. Other thematic maps

| Map | What it shows |
|---|---|
| [Settlements and transport](maps/02_settlements_and_transport_network.png) | Closely spaced villages linked by NH216A, the Tanuku-Bhimavaram state highway, major and minor roads, and the Vijayawada-Nidadavolu railway loop |
| [Drainage and irrigation](maps/03_drainage_and_irrigation_West_Godavari_district.jpg) | District-level map, used as collateral data. The Gosthani river is the major drain. The Undrajavaram channel, Gosthani-Velpuru channel, Gosthani drain, Morta drain and Ramayyagunta channel cross the study area. |
| [Geology](maps/05_geology.png) | Quaternary alluvium over a Khondalitic gneissic basement: 61.82 sq km alluvium and 8.16 sq km morphostructure near Kondayyapalem |
| [Geomorphology](maps/06_geomorphology.png) | Flood plain 38.20 sq km, palaeochannels 23.62 sq km, morphostructure 8.16 sq km |
| [Ground water potential](maps/04_groundwater_potential_zones.png) | Good potential across most of the area (about 80% according to the report text). Moderate around Kondayyapalem. |

## 7. Field validation

Areas that were uncertain after the first interpretation were checked on the ground. The team recorded terrain, cropping pattern, land use change and ground water conditions, with photographs.

| | | |
|---|---|---|
| <img src="field_photos/ground_truth_01.jpg" width="260"><br>Road and bridge over a drain (transport) | <img src="field_photos/ground_truth_04.jpg" width="260"><br>Railway yard (transport) | <img src="field_photos/ground_truth_02.jpg" width="260"><br>Pond and drainage works (surface water) |
| <img src="field_photos/ground_truth_05.jpg" width="260"><br>Drain seen from a bridge (drainage) | <img src="field_photos/ground_truth_03.jpg" width="260"><br>Checking the map against flooded paddy fields (land use) | <img src="field_photos/ground_truth_06.jpg" width="260"><br>Farm sheds beside a field drain (land use) |

## 8. Limitations

- Classes were drawn by hand from images, and no formal accuracy assessment was done. Field checks covered doubtful areas only.
- The 2009 and 2020 maps do not use the same class list, so only built-up land compares directly.
- The report and the presentation differ on some figures (for example, built-up 2020 is 16.645 or 16.61 sq km). This repository uses the report's figures.
- The 2020 table leaves out crop land, industry and poultry, which appear on the map.
- The satellite scene dates and sensor for each year are not fully recorded.
- The original GIS files are not available, so these differences cannot be reconciled against source data.

All of these are listed in [docs/limitations.md](docs/limitations.md).

## 9. Team, guide and acknowledgements

Team (Department of Civil Engineering, S.R.K.R. Engineering College, Bhimavaram, Andhra Pradesh, India; B.Tech 2017-2021):

- B. S. S. Pranai (Pranai Basava), project lead
- Y. Thirupathi Reddy
- K. Tarun Thimothy
- Shaik Sameer
- M. Santa Rao

This was a team project, and all five members took part in every stage of the work.

- Guide: Dr. P. Raghuram, Assistant Professor and Co-coordinator, WET Centre.
- Head of Department: Dr. A.C.S.V. Prasad.
- Satellite data and updated information were provided through Dr. P.A.R.K. Raju, Dean R&D and Principal Investigator of the INDO-EU collaborative research project SPRING.
- The district drainage and irrigation map was prepared by the Geospatial Information Centre, Department of Civil Engineering, S.R.K.R. Engineering College (funded by the NRDMS and ESS divisions, Department of Science and Technology).

## 10. How this relates to current practice

The 2021 workflow was manual: images were interpreted by eye and classes digitized by hand in desktop GIS. Current practice would make the same analysis reproducible and measurable:

- Pull free Landsat and Sentinel-2 images by script.
- Classify land cover with a supervised model (for example, random forest).
- Report accuracy with a confusion matrix against labelled points.
- Keep the whole workflow in Python (geopandas, rasterio, scikit-learn) under version control.

Planned, not yet done: a Python version of the 2009-2020 change analysis on free imagery, compared against the hand-digitized results above. It will be added here only once it has been built and checked.

## Repository contents

| Path | Contents |
|---|---|
| [docs/project_brief_2page.pdf](docs/project_brief_2page.pdf) | Two-page summary |
| [docs/project_report_cleaned.pdf](docs/project_report_cleaned.pdf) | The 58-page project report. Registration numbers are removed, two text errors are corrected and the certificate name is filled in. No results were changed. |
| [docs/methodology.md](docs/methodology.md) | Data, software and method steps |
| [docs/results.md](docs/results.md) | All results tables |
| [docs/limitations.md](docs/limitations.md) | Limitations and every known discrepancy in the source documents |
| [docs/landuse_2009_2020.csv](docs/landuse_2009_2020.csv) | Land use areas for 2009 and 2020 |
| [scripts/check_landuse_table.py](scripts/check_landuse_table.py) | Recalculates totals and changes from the CSV. Added in 2026, not part of the original project. |
| [maps/](maps/) | The eight map figures |
| [field_photos/](field_photos/) | Six field validation photographs |
| [slides/](slides/) | Methodology flowchart from the presentation |

## License

Text, data tables and the team's maps are licensed under [CC BY 4.0](LICENSE). Credit the project team as listed above. The district drainage map (maps/03) and the satellite image in maps/01 come from third parties and are not covered by this license. See [LICENSE](LICENSE).
