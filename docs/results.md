# Results

All figures come from the 2021 project report (chapters 1 and 4) unless marked otherwise. Where the report and the presentation disagree, the report's figure is used and the difference is listed in [limitations.md](limitations.md).

## Study area

| Item | Value |
|---|---|
| Location | Tanuku and Undrajavaram mandals, West Godavari district, Andhra Pradesh, India |
| Extent | 16°42' N to 16°48' N, 81°39' E to 81°42' E |
| Area | 69.93 sq km |
| Setting | Deltaic plain with a connected irrigation and drainage network. Fluvial alluvial deposits, mostly clayey soil. |
| Boundaries | Undrajavaram and Palangi to the north and east, Kondayyapalem to the west, Velpuru to the south |
| Major settlements | Tanuku, Undrajavaram, Velpuru, Paidiparru, Tetali, Chivatam |
| Rainfall, 2018 (APSDPS) | Tanuku mandal 833.5 mm. Undrajavaram mandal 894.0 mm. District range 694.7 mm (Mogalturu) to 1597.5 mm (Buttayagudem). |
| Temperature, 2015 (West Godavari district) | Highest monthly maximum 36.7 °C (May). Lowest monthly minimum 19.3 °C (January). |

## Settlements and transport network

Map: [../maps/02_settlements_and_transport_network.png](../maps/02_settlements_and_transport_network.png)

| Type | Name | Passes through |
|---|---|---|
| National highway | NH216A (Chennai-Kolkata) | Tetali, Sajjapuram, Vemavaram, Tanuku |
| State highway | Tanuku-Bhimavaram | Tanuku, Velpuru |
| Railway | Vijayawada-Nidadavolu loop line (South Central Railway, Vijayawada division, 1,676 mm broad gauge) | Velpuru, Mandapaka, Paidiparru, Chivatam |

The settlements are closely spaced and well connected by major roads, minor roads and the railway.

## Drainage and surface water bodies

Map: [../maps/03_drainage_and_irrigation_West_Godavari_district.jpg](../maps/03_drainage_and_irrigation_West_Godavari_district.jpg). This is a district-level map from the college's Geospatial Information Centre, used as collateral data. It is not a study-area map made by the team.

- The Gosthani river is the major drain through the area. The presentation describes it as a major source for irrigation and industrial use.
- Channels and drains through the study area: Undrajavaram channel, Gosthani-Velpuru channel, Gosthani drain, Morta drain, Ramayyagunta channel.
- Minor water bodies: Venkaiah canal, Chakala cheruvu, Mahalakshmi cheruvu.
- Drainage was mapped at 1:50,000 from collateral data and IRS Resourcesat LISS-III and LISS-IV images.

## Geology

Map: [../maps/05_geology.png](../maps/05_geology.png)

The area lies on Quaternary (recent) alluvial formations deposited by running water. The basement is a Khondalitic gneissic complex.

| Unit | Area (sq km) |
|---|---|
| Alluvium | 61.82 |
| Alluvium - morphostructure (around Kondayyapalem) | 8.16 |
| Total | 69.98 |

## Geomorphology

Map: [../maps/06_geomorphology.png](../maps/06_geomorphology.png)

| Unit | Area (sq km) | Villages |
|---|---|---|
| Flood plain (alluvium) | 38.20 | Velpuru, Tetali, Virabhadrapuram, Vadluru, Mahalakshmi cheruvu |
| Palaeochannel (alluvium) | 23.62 | Velpuru, Mandapaka, Paidiparru, Sajjapuram, Chivatam, Undrajavaram, Palangi, Karravarisavaram, Tanuku, Gopalapuram |
| Morphostructure | 8.16 | Kondayyapalem |
| Total | 69.98 | |

## Ground water potential

Map: [../maps/04_groundwater_potential_zones.png](../maps/04_groundwater_potential_zones.png)

- Two zones are mapped: good and moderate.
- The moderate zone is around Kondayyapalem, in the west. The rest of the area is good.
- The report text says about 80% of the area has good ground water availability, in the flood plain and palaeochannel zones. The conclusions separately say ground water is available in about 33% of the area for domestic and other needs. See [limitations.md](limitations.md).

## Land use / land cover, 2009 and 2020

Maps: [../maps/07_land_use_land_cover_2009.png](../maps/07_land_use_land_cover_2009.png) and [../maps/08_land_use_land_cover_2020.png](../maps/08_land_use_land_cover_2020.png). Data: [landuse_2009_2020.csv](landuse_2009_2020.csv).

| Class | 2009 (sq km) | 2020 (sq km) | Change (sq km) | Change |
|---|---|---|---|---|
| Built-up land | 10.911 | 16.645 | +5.734 | +52.6% |
| Double crop | 48.366 | 51.100 | +2.734 | +5.7% |
| Plantation with mixed crop | 8.570 | no 2020 class | | |
| Plantation | 0.500 | 0.178 | -0.322 | -64.4% |
| Fallow land | 0.522 | 1.420 | +0.898 | +172.3% |
| Canal / channel | 0.586 | 0.355 | -0.231 | -39.4% |
| Drain | 0.083 | 0.065 | -0.018 | -21.7% |
| Tanks | 0.424 | 0.116 | -0.308 | -72.6% |
| Aquaculture | not mapped | 0.034 | +0.034 | new |
| Crop land, industry, poultry | not mapped | on map, no area reported | | |
| Total as stated | 69.97 | 69.97 | | |

Change values are calculated from the report's areas. They are checked by [../scripts/check_landuse_table.py](../scripts/check_landuse_table.py).

Groups of classes (calculated from the table above):

- Agricultural classes (double crop, plantation with mixed crop, plantation, fallow land): 57.96 sq km in 2009, 52.70 sq km in 2020. That is a fall of 5.26 sq km (-9.1%).
- Water classes (canal / channel, drain, tanks): 1.09 sq km in 2009, 0.54 sq km in 2020. That is a fall of 0.56 sq km (-51%).

What the change shows:

- Built-up land grew by about 53%, from 10.91 to 16.64 sq km. Its share of the area rose from about 15.6% to 23.8%.
- Comparing the two maps, the largest additions are south of Tanuku (between Mandapaka, Velpuru and Virabhadrapuram) and on the north-east side of the town (towards Karravarisavaram and Palangi).
- Agricultural land fell by about as much as built-up land grew. Double crop on its own increased, but the 2009 "plantation with mixed crop" class (8.57 sq km) has no 2020 equivalent. Much of that area north of Tanuku is mapped as double crop or built-up in 2020. The double crop increase therefore partly reflects a change in classes.
- Tanks, canals and drains all decreased.
- Aquaculture, industry and poultry appear on the 2020 map.

## Conclusions in the report

1. Settlements are well connected by state highway, NH216A and the Vijayawada-Nidadavolu railway loop. This supports industry and small-scale industry.
2. Irrigation channels support cultivation, and ground water supports domestic and other needs.
3. The alluvial deposits favour agriculture. The geomorphology gives good scope for agriculture and industry.
4. Agricultural land decreased, built-up area increased and aquaculture developed. This large change in land use shows pressure on land and water resources.

Recommendations in the report:

- Adopt sustainable land use practices.
- Improve the carrying capacity of canals and drains, for example with side walls. This would also protect the transport network.
- Future work: a detailed urban study at 1:1,000 scale for town planning.
