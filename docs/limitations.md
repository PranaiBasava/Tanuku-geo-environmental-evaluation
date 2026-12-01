# Limitations and data notes

This file lists the known limits of the 2021 work and every place where the source documents disagree with each other. The original GIS files (shapefiles and attribute tables) are not available, so these differences cannot be checked against the source data. Where the report and the presentation differ, this repository uses the report's figures.

## Method limitations

1. Visual interpretation and manual digitizing. Classes were drawn by hand from satellite images, not produced by an automated or statistical classification. Results depend on the interpreter, and no formal accuracy assessment (for example, a confusion matrix) was done. Field checks covered doubtful areas only.
2. Scale. Interpretation was done at 1:50,000 and the thematic layers at 1:25,000. Small features (individual buildings, small ponds, narrow drains) are generalised or missed. The report itself recommends a 1:1,000 study for town planning.
3. The 2009 and 2020 classes are not the same.
   - 2009 has "plantation with mixed crop" (8.57 sq km, 12.25%), which has no 2020 equivalent.
   - 2020 has aquaculture, crop land, industry and poultry, which 2009 does not.
   - Crop land, industry and poultry are shown on the 2020 map, but no areas are reported for them.
   - Because of this, changes in double crop and plantation should be read with care. The built-up change is the most reliable comparison, because built-up land is a class in both years.
4. Satellite data record. The report gives four 2020 scene dates: 9 and 19 February 2020 (Rabi) and 9 and 19 April 2020 (labelled Kharif). It gives no 2009 scene dates.
   - The report's own definition puts the Kharif season in June to October, so the April scenes are probably not Kharif.
   - The report names IRS-P6 (Resourcesat-1) LISS-III for both years. ESA lists the IRS-P6 mission as ending in 2013, but ISRO describes the satellite as still serving users in 2023.
   - The report also uses Sentinel imagery (Fig 3.2).
   - The exact sensor and dates behind the 2020 map cannot be confirmed without the original files.
5. Collateral data. The geology map source is 1:250,000, much coarser than the thematic maps. The drainage map in this repository is a district-level map (see below).

## Differences between the report and the presentation

| # | Item | Report | Presentation | Used here |
|---|---|---|---|---|
| 1 | Built-up land 2020 | 16.645 sq km (23.802%) in Table 4.4. Section 4.6 says 16.61. | 16.61 sq km (23.79%) | 16.645 (Table 4.4) |
| 2 | Plantation 2020 | 0.178 sq km (0.255%) | 0.1788 sq km shown as 2.036%, which is the fallow-land percentage copied | 0.178 (0.255%) |
| 3 | Fallow land 2020 | 1.42 sq km | 1.423 sq km | 1.42 |
| 4 | Total area | 69.93 sq km (study area, section 1.3) | 69.97 sq km (both land use tables) | Both shown, with the source |
| 5 | Ground water | About 80% of the area has good availability (section 4.5). About 33% of the area for domestic and other needs (conclusions). | About 33% (conclusions) | No single percentage. Both statements are quoted. |
| 6 | Highway | NH216A (Chennai-Kolkata) | NH216A. An earlier PowerPoint version said NH16. | NH216A |
| 7 | Title | "Geo-Environmental Evaluation of Tanuku and Its Environs" | The PDF file's internal title is "Optimal Land Use Planning of Tanuku..." | Report title |

## Arithmetic checks on the land use tables

Run `python scripts/check_landuse_table.py` to reproduce these.

- 2009 rows add up to 69.962 sq km, against a stated total of 69.97.
- 2020 rows add up to 69.913 sq km, against a stated total of 69.97. The 0.057 sq km gap may be the unreported crop land, industry and poultry areas. It cannot be confirmed.
- The printed percentages match area divided by 69.93 (the study area), not by the stated table total of 69.97.

## Ground water percentage

- The report gives two different figures: about 80% good availability, and about 33% available for domestic use.
- On the map, the moderate zone appears to cover the same area as the 8.16 sq km morphostructure unit around Kondayyapalem. If so, the good zone would be about 61.8 sq km, about 88% of the area. This is an inference from the maps, not a figure stated in the report.

## Other errors found in the original documents

| Item | Where | Handling |
|---|---|---|
| Section 1.1 says "Geo-Environmental Evaluation of Bhimavaram" | Report, page 1 of chapter 1 | Corrected to Tanuku in the cleaned report |
| Stray text "gfdgg" above Fig 1.1 | Report, page 3 | Removed in the cleaned report |
| Certificate page had a blank student name | Report, page ii | The certificate is a per-student form. Filled in for B. S. S. Pranai in this copy. |
| Student registration numbers | Report title page and presentation slide 1 | Removed from the cleaned report. Slide 1 is not published. |
| The drainage map and the ground water map are both captioned "map of West Godavari district" | Report Fig 4.2 and Fig 4.5 | The drainage map is district-level. The ground water map covers the study area only. |
| Section 4.6 mentions Denduluru mandal and the Krishna eastern delta | Report, land use descriptions | General class descriptions from other studies. These places are not in the study area. Not used here. |
| Temperature Table 1.1: the "average" column is higher than the maximum in some months (June: average 35.1 °C, maximum 32.6 °C) | Report, page 4 | Only the maximum and minimum columns are quoted. |
| Satellite data source | Report section 3.2.1 says NRSA, Hyderabad. The acknowledgements credit the SPRING research project. | Both are recorded in methodology.md. |

The cleaned report ([project_report_cleaned.pdf](project_report_cleaned.pdf)) fixes only the four items marked above. No results, numbers or other text were changed.
