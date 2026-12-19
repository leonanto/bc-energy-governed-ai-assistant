# Excel source profile

Generated: 2026-11-04T13:44:11-07:00

Source workbooks were opened read-only. This report describes patterns; it does not define suppression semantics, a governed data grain, or a production join.

## 1. Structure

| Workbook | Sheet | Dimensions (Excel-reported) | Header row (heuristic) | Detected header labels | Year orientation | Years found | Note/total keyword rows |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | ReadMe | 2 rows × 3 cols | 1 | CEEI Buildings Data 2007 – 2022 This spreadsheet contains community energy and GHG emissions data that replaces the previously produced provincial Community Energy & Emissions Inventory (CEEI). Data sources and methodologies are detailed in the previous CEEI Technical Methods and Guidance Document 2007 – 2012. This document and other supporting information may be found at https://www2.gov.bc.ca/gov/content/environment/climate-change/data/ceei.  The CEEI and the Provincial Inventory (PI) are distinct data products and should not be compared. The CEEI and PI used distinct methodologies due to different data sources and use-cases. The CEEI is reported at the community-level and the PI is reported at the Provincial level. The buildings CEEI data do not map directly to line items in the PI. It is not appropriate to compare progress to targets published in the Climate Change Accountability Report with aggregated CEEI data. Methodological differences and data inputs can also differ between local governmnet inventories and the CEEI.   Please note that regional district and provincial totals are included in the inventory. Please note that electricity consumption is reported in kWh.  The following notes are supplementary to information in the CEEI Technical Methods and Guidance Document 2007 – 2012 and explain some variations in the data and methodological changes that have occurred since 2012.  1. For the major utilities (BC Hydro, Fortis BC Gas and Electric, Pacific Northern Gas) and residential wood, heating oil and delivered propane data is provided for the years 2007, 2010, 2012-2022. For the other utilities, no data is available for 2013.  2. Fortis BC has changed their data collection system and the manner in which data is provided to CEEI. The new data (from 2012 - 2022) is considered to be less accurate than the previous data in its allocation of accounts and energy consumption to each municipality. Therefore, the residential data has been adjusted to align with the older data. This was done by applying consumption per capita from the old data to the appropriate municipal population, and then adjusting so the total consumption of each regional district matched the new data. CSMI (Commercial & Small-Medium Industrial) data was not adjusted. Fortis BC renewable natural gas data cannot be corrected in the same way, since we do not have historical data to align with. The raw data values for RNG have been subtracted from the Fortis BC NG figures. 3. Pacific Northern Gas, Fortis BC Gas and Fortis Electric data from 2007 to 2022 includes large industrial customers within CSMI. 4. For a number of small utilities, some data was missing and has been pro-rated based on previous years: a. Calgas – Split of Residential/CSMI accounts for 2015, 2016. Data has not been acquired from Calgas which is now called Superior since 2016. b. Nelson Hydro -  Split of Residential/CSMI accounts for 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022. c. Nelson Hydro -  Split of Residential/CSMI and City/Rural consumption for 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022.  d. Stargas – Split of Residential/CSMI accounts for 2015.                                                                                                                                                                                                             e. Corix - Data has not been acquired since 2017.  f. Big White Gas - Data was not acquired for 2022. g. Atco (Yukon) - Data has not been acquired since 2020.                                                                                                                                                                                                                         5. Princeton Power & Light was sold to Fortis BC in 2005. Consumption after 2007 is included within Fortis BC Electric data. 6. The City of Kelowna electrical utility was sold to Fortis BC in 2013. Consumption after 2012 is included within Fortis BC Electric data.                                    7. An emissions column for electricity has been removed to better align with emissions scenarios based on the methodology prescribed under the Greenhouse Gas Industrial Reporting and Control Act. The Electricity Emissions Intensity Factors (EEIFs) methodology was updated in 2021 to include net imports and a 4-year rolling average. The EEIFs have been backcasted and posted to the electricity emission intensity factors for grid-connected entities webpage. The factors should be updated in local government GHG measurement tools to ensure a consistent quantification methodology from 2010 is applied. This has resulted in a reduction of reported emissions associated with the integrated grid. - https://www2.gov.bc.ca/gov/content/environment/climate-change/industry/reporting/quantify/electricity 8. A new methodology for Wood/Oil/Propane estimates was completed in 2023 using more up-to-date sources. The old methodology was based on a 2007 study and was adjusted for population and weather. 9. BC Hydro now provides raw data that is disaggregated by residential, commercial, industrial and mixed sub-sectors. 10. Minor adjustments were made to the BC Hydro model to allocate the islands trust consumption and accounts to the relevant unincorporated area and to prorate the Sechelt Indian Government District's consumption and acocunts using the Sunshine Coast unincorported areas population, consumption and accounts.                                                                                                                                                                                                       11. Statistics data for per capita normalization was acquired from https://www2.gov.bc.ca/gov/content/data/statistics/people-population-community/population/population-estimates.  12. All analysis, inferences, opinions, and conclusions drawn in this data are those of the Climate Action Secretariat, and do not reflect the opinions, position or policies of utilities. Numbers provided by the Climate Action Secretariat may not align with raw data extracts from utilities due to measures taken to adjust data to align within municipal boundaries., Acronyms | no year field/header detected | — | 0 in scanned rows (1 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | Analysis | 236 rows × 47 cols | 5 | ORG_UNIT, ORG_NAME, ORG_PART, 2007, 2010, 2012, 2014, 2015, 2016, 2017, 2018, 2007 … | years in columns | 2007, 2010, 2012, 2014–2018 | 0 in scanned rows (231 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | Combined | 20203 rows × 22 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS NET IMPORTS (TCO2e) … | years in rows | 2022 | 0 in scanned rows (199 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | BC Hydro | 5543 rows × 22 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS NET IMPORTS (TCO2e) … | years in rows | 2022 | 0 in scanned rows (5542 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | BC Hydro RES Sector | 5523 rows × 23 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_SINGLE/DUPLEX, CONNECTION_SINGLE/DUPLEX, CONSUMPTION_ROW HOME … | years in rows | 2022 | 0 in scanned rows (5522 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | BC Hydro CSMI Sector | 399 rows × 67 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_CONSTRUCTION, CONNECTION_CONSTRUCTION, CONSUMPTION_FOOD RETAIL … | years in rows | 2022 | 0 in scanned rows (398 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | FBC Elec | 781 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS NET IMPORTS (TCO2e) … | years in rows | 2019–2022 | 0 in scanned rows (780 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | FBC Gas | 3848 rows × 17 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS (TCO2e) … | years in rows | 2022 | 0 in scanned rows (3847 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | FBC RNG | 439 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS (TCO2e) … | years in rows | 2022 | 0 in scanned rows (438 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | FBC PPRO | 1045451 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS (TCO2e) … | years in rows | 2007, 2010, 2012–2022 | 0 in scanned rows (199 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | PNG Gas | 601 rows × 17 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS (TCO2e) … | years in rows | 2018–2022 | 0 in scanned rows (600 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | PNG PPRO | 53 rows × 17 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS (TCO2e) … | years in rows | 2007, 2010, 2012–2022 | 0 in scanned rows (52 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | BigWhiteGas | 23 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS (TCO2e) … | years in rows | 2007, 2010, 2012, 2014–2021 | 0 in scanned rows (22 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | CalGas | 31 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS (TCO2e) … | years in rows | 2007, 2010, 2012, 2014–2016 | 0 in scanned rows (30 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | Corix | 29 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS (TCO2e) … | years in rows | 2007, 2010, 2012, 2014–2017 | 0 in scanned rows (28 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | Kelowna | 25 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS NET IMPORTS (TCO2e) … | years in rows | 2007, 2010, 2012 | 0 in scanned rows (24 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | NewWest | 49 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS NET IMPORTS (TCO2e) … | years in rows | 2007, 2010, 2012, 2014–2022 | 0 in scanned rows (48 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | NelsonHydro | 73 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS (TCO2e) … | years in rows | 2007, 2010, 2012, 2014–2022 | 0 in scanned rows (72 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | GrandForks | 49 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS NET IMPORTS (TCO2e) … | years in rows | 2007, 2010, 2012, 2014–2022 | 0 in scanned rows (48 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | Penticton | 49 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS NET IMPORTS (TCO2e) … | years in rows | 2007, 2010, 2012, 2014–2022 | 0 in scanned rows (48 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | PortAliceGas | 49 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS (TCO2e) … | years in rows | 2007, 2010, 2012, 2014–2022 | 0 in scanned rows (48 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | Princeton | 17 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS NET IMPORTS (TCO2e) … | years in rows | 2007 | 0 in scanned rows (16 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | StarGas | 43 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS (TCO2e) … | years in rows | 2007, 2010, 2012, 2014–2020 | 0 in scanned rows (42 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | Summerland | 49 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS NET IMPORTS (TCO2e) … | years in rows | 2007, 2010, 2012, 2014–2022 | 0 in scanned rows (48 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | SunPeaks | 49 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS (TCO2e) … | years in rows | 2007, 2010, 2012, 2014–2022 | 0 in scanned rows (48 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | YukonElec | 21 rows × 14 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS NET IMPORTS (TCO2e) … | years in rows | 2007, 2010, 2012, 2014–2020 | 0 in scanned rows (20 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | Wood | 2848 rows × 15 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS (TCO2e) … | years in rows | 2022 | 0 in scanned rows (2847 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | HtgOil | 2848 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS (TCO2e) … | years in rows | 2022 | 0 in scanned rows (2847 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | Propane | 2848 rows × 13 cols | 1 | YEAR, SOURCE, Data Source ID, ORG_UNIT, ORG_NAME, ORG_PART, ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL, CONNECTION_TOTAL, EMISSIONS (TCO2e) … | years in rows | 2022 | 0 in scanned rows (2847 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | Lists | 23 rows × 6 cols | 1 | SOURCE, ENERGY_TYPE | no year field/header detected | — | 0 in scanned rows (22 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | Pop | 235 rows × 24 cols | 1 | Org Unit, LG, RD, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009 … | years in columns | 2001–2021 | 0 in scanned rows (234 scanned) |
| bc_utilities_energy_and_emissions_data_at_the_community_level.xlsx | EFs | 893 rows × 17 cols | 2 | 2007NGMJ, 2007, NG, Canada, MJ, 4.9385589820573e-05, 9.605399792315699e-10, 9.086188992730999e-10, 2.4013499480789e-08, 2.7076843198339e-07, 4.9680371752037e-05, 0 … | years in columns | 2007 | 0 in scanned rows (891 scanned) |
| pop_municipal_subprov_areas.xlsx | Mun-RD | 276 rows × 33 cols | 3 | SGC, Name, Area Type, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019 … | years in columns | 2011–2025 | 1 in scanned rows (273 scanned) |
| pop_municipal_subprov_areas.xlsx | Dev-RD | 250 rows × 33 cols | 3 | SGC, Name, Area Type, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019 … | years in columns | 2011–2025 | 1 in scanned rows (247 scanned) |
| pop_municipal_subprov_areas.xlsx | Dev-Mun | 231 rows × 33 cols | 3 | SGC, Name, Area Type, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019 … | years in columns | 2011–2025 | 1 in scanned rows (228 scanned) |
| pop_municipal_subprov_areas.xlsx | Mun Name Sort | 193 rows × 33 cols | 3 | Name, Area Type, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 … | years in columns | 2011–2025 | 2 in scanned rows (190 scanned) |
| pop_municipal_subprov_areas.xlsx | Mun Size Sort | 193 rows × 33 cols | 3 | Name, Area Type, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 … | years in columns | 2011–2025 | 2 in scanned rows (190 scanned) |
| pop_municipal_subprov_areas.xlsx | CMA-CA | 51 rows × 33 cols | 3 | SGC, Name, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 … | years in columns | 2011–2025 | 1 in scanned rows (48 scanned) |
| pop_municipal_subprov_areas_2001_2011.xlsx | Mun-RD | 276 rows × 25 cols | 3 | SGC, Name, Area Type, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009 … | years in columns | 2001–2011 | 1 in scanned rows (273 scanned) |
| pop_municipal_subprov_areas_2001_2011.xlsx | Dev-RD | 250 rows × 25 cols | 3 | SGC, Name, Area Type, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009 … | years in columns | 2001–2011 | 1 in scanned rows (247 scanned) |
| pop_municipal_subprov_areas_2001_2011.xlsx | Dev-Mun | 231 rows × 25 cols | 3 | SGC, Name, Area Type, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009 … | years in columns | 2001–2011 | 1 in scanned rows (228 scanned) |
| pop_municipal_subprov_areas_2001_2011.xlsx | Mun Name Sort | 193 rows × 25 cols | 3 | Name, Area Type, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 … | years in columns | 2001–2011 | 2 in scanned rows (190 scanned) |
| pop_municipal_subprov_areas_2001_2011.xlsx | Mun Size Sort | 193 rows × 25 cols | 3 | Name, Area Type, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 … | years in columns | 2001–2011 | 2 in scanned rows (190 scanned) |
| pop_municipal_subprov_areas_2001_2011.xlsx | CMA-CA | 51 rows × 25 cols | 3 | SGC, Name, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 … | years in columns | 2001–2011 | 1 in scanned rows (48 scanned) |

Header rows are heuristic candidates based on recognizable column labels. Keyword rows are a scan for note/total/suppression wording, not a definitive classification.

### Candidate note/total rows

| Workbook | Sheet | Sample row(s) |
| --- | --- | --- |
| pop_municipal_subprov_areas.xlsx | Mun-RD | 263: Notes: |
| pop_municipal_subprov_areas.xlsx | Dev-RD | 59: Notes: |
| pop_municipal_subprov_areas.xlsx | Dev-Mun | 201: Notes: |
| pop_municipal_subprov_areas.xlsx | Mun Name Sort | 166: Muncipality Total; 180: Notes: |
| pop_municipal_subprov_areas.xlsx | Mun Size Sort | 166: Muncipality Total; 180: Notes: |
| pop_municipal_subprov_areas.xlsx | CMA-CA | 44: Notes: |
| pop_municipal_subprov_areas_2001_2011.xlsx | Mun-RD | 263: Notes: |
| pop_municipal_subprov_areas_2001_2011.xlsx | Dev-RD | 59: Notes: |
| pop_municipal_subprov_areas_2001_2011.xlsx | Dev-Mun | 201: Notes: |
| pop_municipal_subprov_areas_2001_2011.xlsx | Mun Name Sort | 166: Muncipality Total; 180: Notes: |
| pop_municipal_subprov_areas_2001_2011.xlsx | Mun Size Sort | 166: Muncipality Total; 180: Notes: |
| pop_municipal_subprov_areas_2001_2011.xlsx | CMA-CA | 44: Notes: |

### CEEI long-format sheets (rows actually read)

Reading stops after 100 consecutive empty rows, so these counts can be far below the Excel-reported dimensions.

| Sheet | Data rows | Rows without a valid YEAR | Years | Top sources (rows) |
| --- | --- | --- | --- | --- |
| Combined | 20200 | 0 | 2007, 2010, 2012–2022 | BC Hydro (5518), Fortis Gas (3751), Estimate-Wood (2847), Estimate-Heating Oil (2847), Estimate-Propane (2847), Fortis Electric (780) … |
| BC Hydro | 5518 | 0 | 2007, 2010, 2012–2022 | BC Hydro (5518) |
| BC Hydro RES Sector | 199 | 0 | 2022 | BC Hydro (199) |
| BC Hydro CSMI Sector | 199 | 0 | 2022 | BC Hydro (199) |
| FBC Elec | 780 | 0 | 2007, 2010, 2012–2022 | Fortis Electric (780) |
| FBC Gas | 3697 | 0 | 2007, 2010, 2012–2022 | Fortis Gas (3697) |
| FBC RNG | 438 | 0 | 2022 | Fortis RNG (438) |
| FBC PPRO | 54 | 0 | 2007, 2010, 2012–2022 | Fortis Gas (54) |
| PNG Gas | 600 | 0 | 2007, 2010, 2012–2022 | Pacific Northern Gas (600) |
| PNG PPRO | 52 | 0 | 2007, 2010, 2012–2022 | Pacific Northern Gas (52) |
| BigWhiteGas | 22 | 0 | 2007, 2010, 2012, 2014–2021 | Big White Gas (22) |
| CalGas | 30 | 0 | 2007, 2010, 2012, 2014–2016 | Cal-gas (30) |
| Corix | 28 | 0 | 2007, 2010, 2012, 2014–2017 | Corix Utilities (28) |
| Kelowna | 12 | 0 | 2007, 2010, 2012 | Kelowna Electrical (12) |
| NewWest | 48 | 0 | 2007, 2010, 2012, 2014–2022 | New Westminster Electrical Utility (48) |
| NelsonHydro | 72 | 0 | 2007, 2010, 2012, 2014–2022 | Nelson Electric (72) |
| GrandForks | 48 | 0 | 2007, 2010, 2012, 2014–2022 | City of Grand Forks (48) |
| Penticton | 48 | 0 | 2007, 2010, 2012, 2014–2022 | City of Penticton (48) |
| PortAliceGas | 48 | 0 | 2007, 2010, 2012, 2014–2022 | Port Alice Gas (48) |
| Princeton | 6 | 0 | 2007 | Princeton Electric (6) |
| StarGas | 40 | 0 | 2007, 2010, 2012, 2014–2020 | Star Gas (40) |
| Summerland | 48 | 0 | 2007, 2010, 2012, 2014–2022 | City of Summerland (48) |
| SunPeaks | 48 | 0 | 2007, 2010, 2012, 2014–2022 | Sun Peaks Utilities (48) |
| YukonElec | 20 | 0 | 2007, 2010, 2012, 2014–2020 | Yukon Electric (Atco) (20) |
| Wood | 2847 | 0 | 2007, 2010, 2012–2022 | Estimate-Wood (2847) |
| HtgOil | 2847 | 0 | 2007, 2010, 2012–2022 | Estimate-Heating Oil (2847) |
| Propane | 2847 | 0 | 2007, 2010, 2012–2022 | Estimate-Propane (2847) |

### `Combined` rows without a valid YEAR

| Excel row | Non-empty values |
| --- | --- |

### Is `Combined` the union of the per-utility sheets?

| SOURCE | Combined rows | Rows in other sheets | Sheets with an exact count match |
| --- | --- | --- | --- |
| BC Hydro | 5518 | BC Hydro=5518; BC Hydro RES Sector=199; BC Hydro CSMI Sector=199 | BC Hydro |
| Big White Gas | 24 | BigWhiteGas=22 | no single sheet matches |
| Cal-gas | 30 | CalGas=30 | CalGas |
| City of Grand Forks | 48 | GrandForks=48 | GrandForks |
| City of Penticton | 48 | Penticton=48 | Penticton |
| City of Summerland | 48 | Summerland=48 | Summerland |
| Corix Utilities | 28 | Corix=28 | Corix |
| Estimate-Heating Oil | 2847 | HtgOil=2847 | HtgOil |
| Estimate-Propane | 2847 | Propane=2847 | Propane |
| Estimate-Wood | 2847 | Wood=2847 | Wood |
| Fortis Electric | 780 | FBC Elec=780 | FBC Elec |
| Fortis Gas | 3751 | FBC Gas=3697; FBC PPRO=54 | no single sheet matches |
| Fortis RNG | 438 | FBC RNG=438 | FBC RNG |
| Kelowna Electrical | 12 | Kelowna=12 | Kelowna |
| Nelson Electric | 72 | NelsonHydro=72 | NelsonHydro |
| New Westminster Electrical Utility | 48 | NewWest=48 | NewWest |
| Pacific Northern Gas | 652 | PNG Gas=600; PNG PPRO=52 | no single sheet matches |
| Port Alice Gas | 48 | PortAliceGas=48 | PortAliceGas |
| Princeton Electric | 6 | Princeton=6 | Princeton |
| Star Gas | 40 | StarGas=40 | StarGas |
| Sun Peaks Utilities | 48 | SunPeaks=48 | SunPeaks |
| Yukon Electric (Atco) | 20 | YukonElec=20 | YukonElec |

SOURCE/YEAR combinations where no single sheet has the same row count as `Combined`:

| SOURCE | Year | Combined rows | Rows in other sheets |
| --- | --- | --- | --- |
| Big White Gas | 2021 | 4 | BigWhiteGas=2 |
| Fortis Gas | 2007 | 291 | FBC Gas=285; FBC PPRO=6 |
| Fortis Gas | 2010 | 289 | FBC Gas=285; FBC PPRO=4 |
| Fortis Gas | 2012 | 287 | FBC Gas=283; FBC PPRO=4 |
| Fortis Gas | 2013 | 287 | FBC Gas=283; FBC PPRO=4 |
| Fortis Gas | 2014 | 287 | FBC Gas=283; FBC PPRO=4 |
| Fortis Gas | 2015 | 287 | FBC Gas=283; FBC PPRO=4 |
| Fortis Gas | 2016 | 288 | FBC Gas=284; FBC PPRO=4 |
| Fortis Gas | 2017 | 289 | FBC Gas=285; FBC PPRO=4 |
| Fortis Gas | 2018 | 289 | FBC Gas=285; FBC PPRO=4 |
| Fortis Gas | 2019 | 289 | FBC Gas=285; FBC PPRO=4 |
| Fortis Gas | 2020 | 288 | FBC Gas=284; FBC PPRO=4 |
| Fortis Gas | 2021 | 289 | FBC Gas=285; FBC PPRO=4 |
| Fortis Gas | 2022 | 291 | FBC Gas=287; FBC PPRO=4 |
| Pacific Northern Gas | 2007 | 50 | PNG Gas=46; PNG PPRO=4 |
| Pacific Northern Gas | 2010 | 50 | PNG Gas=46; PNG PPRO=4 |
| Pacific Northern Gas | 2012 | 50 | PNG Gas=46; PNG PPRO=4 |
| Pacific Northern Gas | 2013 | 50 | PNG Gas=46; PNG PPRO=4 |
| Pacific Northern Gas | 2014 | 50 | PNG Gas=46; PNG PPRO=4 |
| Pacific Northern Gas | 2015 | 50 | PNG Gas=46; PNG PPRO=4 |
| Pacific Northern Gas | 2016 | 50 | PNG Gas=46; PNG PPRO=4 |
| Pacific Northern Gas | 2017 | 50 | PNG Gas=46; PNG PPRO=4 |
| Pacific Northern Gas | 2018 | 50 | PNG Gas=46; PNG PPRO=4 |
| Pacific Northern Gas | 2019 | 50 | PNG Gas=46; PNG PPRO=4 |
| Pacific Northern Gas | 2020 | 50 | PNG Gas=46; PNG PPRO=4 |
| Pacific Northern Gas | 2021 | 51 | PNG Gas=47; PNG PPRO=4 |
| Pacific Northern Gas | 2022 | 51 | PNG Gas=47; PNG PPRO=4 |

## 2. Geography arithmetic

Regional district **Metro Vancouver** → CEEI `ORG_UNIT` **1005915**; unincorporated row `2005915`; municipalities `5915xxx`. Year **2022**. Children are identified by code, not by `ORG_PART` or name. Blank and non-numeric values are treated as null (excluded from sums, never counted as zero).

Column guide: **Implied remainder** = RD − munis (what the unincorporated row should be *if the RD row is a total*). **Implied total** = RD + munis (the RD-wide total *if the RD row is only the remainder*). **RD − (munis + uninc)** is ≈ 0 when the RD row is a total. Pattern tolerance: 0.1%.

### Consumption

Pattern counts: RD = munis + uninc (total): **12**

| Source | Fuel | Unit | Sector | RD rows | RD value | Muni rows | Muni sum | Uninc value | Implied remainder | Implied total | RD − (munis + uninc) | Pattern |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BC Hydro | ELEC | kWh | CSMI | 1 | 9,411,131,446.64 | 20 | 9,358,411,292.92 | 52,720,153.71 | 52,720,153.71 | 18,769,542,739.56 | -0.00 | RD = munis + uninc (total) |
| BC Hydro | ELEC | kWh | MIXED | 1 | 100,375,232.54 | 21 | 99,970,369.73 | 404,862.80 | 404,862.80 | 200,345,602.27 | 0.00 | RD = munis + uninc (total) |
| BC Hydro | ELEC | kWh | Res | 1 | 9,208,714,688.87 | 20 | 9,140,640,708.07 | 68,073,980.80 | 68,073,980.80 | 18,349,355,396.95 | 0.00 | RD = munis + uninc (total) |
| Estimate-Heating Oil | OIL | GJ | Res | 1 | 4,251.70 | 21 | 2,661.11 | 1,590.59 | 1,590.59 | 6,912.80 | 0.00 | RD = munis + uninc (total) |
| Estimate-Propane | DPRO | GJ | Res | 1 | 4,660.25 | 21 | 2,916.82 | 1,743.43 | 1,743.43 | 7,577.07 | -0.00 | RD = munis + uninc (total) |
| Estimate-Wood | WOOD | GJ | Res | 1 | 78,108.26 | 21 | 48,887.39 | 29,220.87 | 29,220.87 | 126,995.64 | 0.00 | RD = munis + uninc (total) |
| Fortis Gas | NG | GJ | CSMI | 1 | 68,321,099.97 | 17 | 68,321,099.97 | — | 0.00 | 136,642,199.94 | 0.00 | RD = munis + uninc (total) |
| Fortis Gas | NG | GJ | Res | 1 | 49,660,300.71 | 19 | 49,660,300.71 | — | 0.00 | 99,320,601.42 | 0.00 | RD = munis + uninc (total) |
| Fortis RNG | RNG | GJ | CSMI | 1 | 658,088.70 | 21 | 658,088.70 | 0.00 | 0.00 | 1,316,177.40 | 0.00 | RD = munis + uninc (total) |
| Fortis RNG | RNG | GJ | Res | 1 | 65,549.50 | 21 | 65,549.50 | 0.00 | 0.00 | 131,099.00 | 0.00 | RD = munis + uninc (total) |
| New Westminster Electrical Utility | ELEC | kWh | CSMI | 1 | 237,362,371.00 | 1 | 237,362,371.00 | — | 0.00 | 474,724,742.00 | 0.00 | RD = munis + uninc (total) |
| New Westminster Electrical Utility | ELEC | kWh | Res | 1 | 221,899,593.00 | 1 | 221,899,593.00 | — | 0.00 | 443,799,186.00 | 0.00 | RD = munis + uninc (total) |

### Emissions (tCO2e)

Pattern counts: RD = munis + uninc (total): **12**

| Source | Fuel | Unit | Sector | RD rows | RD value | Muni rows | Muni sum | Uninc value | Implied remainder | Implied total | RD − (munis + uninc) | Pattern |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BC Hydro | ELEC | kWh | CSMI | 1 | 108,212.95 | 20 | 107,606.76 | 606.20 | 606.20 | 215,819.71 | -0.00 | RD = munis + uninc (total) |
| BC Hydro | ELEC | kWh | MIXED | 1 | 1,154.15 | 21 | 1,149.50 | 4.66 | 4.66 | 2,303.65 | 0.00 | RD = munis + uninc (total) |
| BC Hydro | ELEC | kWh | Res | 1 | 105,885.48 | 20 | 105,102.74 | 782.74 | 782.74 | 210,988.23 | 0.00 | RD = munis + uninc (total) |
| Estimate-Heating Oil | OIL | GJ | Res | 1 | 292.51 | 21 | 183.08 | 109.43 | 109.43 | 475.59 | 0.00 | RD = munis + uninc (total) |
| Estimate-Propane | DPRO | GJ | Res | 1 | 284.34 | 21 | 177.97 | 106.38 | 106.38 | 462.31 | -0.00 | RD = munis + uninc (total) |
| Estimate-Wood | WOOD | GJ | Res | 1 | 3,749.28 | 21 | 2,346.64 | 1,402.63 | 1,402.63 | 6,095.92 | 0.00 | RD = munis + uninc (total) |
| Fortis Gas | NG | GJ | CSMI | 1 | 3,431,180.35 | 17 | 3,431,180.35 | — | 0.00 | 6,862,360.70 | 0.00 | RD = munis + uninc (total) |
| Fortis Gas | NG | GJ | Res | 1 | 2,494,009.14 | 19 | 2,494,009.14 | — | 0.00 | 4,988,018.28 | 0.00 | RD = munis + uninc (total) |
| Fortis RNG | RNG | GJ | CSMI | 1 | 175.38 | 21 | 175.38 | 0.00 | 0.00 | 350.76 | 0.00 | RD = munis + uninc (total) |
| Fortis RNG | RNG | GJ | Res | 1 | 17.47 | 21 | 17.47 | 0.00 | 0.00 | 34.94 | 0.00 | RD = munis + uninc (total) |
| New Westminster Electrical Utility | ELEC | kWh | CSMI | 1 | 2,729.29 | 1 | 2,729.29 | — | 0.00 | 5,458.57 | 0.00 | RD = munis + uninc (total) |
| New Westminster Electrical Utility | ELEC | kWh | Res | 1 | 2,551.49 | 1 | 2,551.49 | — | 0.00 | 5,102.98 | 0.00 | RD = munis + uninc (total) |


## 3. Name matching and code candidates

### Names (exact after case/accent/punctuation/whitespace normalization)

| BC Stats workbook | Direction | Name |
| --- | --- | --- |
| pop_municipal_subprov_areas.xlsx | CEEI only | Alberni-Clayoquot Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Bulkley-Nechako Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Capital Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Cariboo Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Central Coast Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Central Kootenay Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Central Okanagan Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Columbia-Shuswap Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Comox Valley Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Cowichan Valley Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | East Kootenay Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Fraser Valley Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Fraser-Fort George Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Kitimat-Stikine Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Kootenay Boundary Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Langley City |
| pop_municipal_subprov_areas.xlsx | CEEI only | Langley Township |
| pop_municipal_subprov_areas.xlsx | CEEI only | Metro-Vancouver Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Mount Waddington Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Nanaimo RD |
| pop_municipal_subprov_areas.xlsx | CEEI only | Nanaimo Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | North Okanagan Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | North Vancouver City |
| pop_municipal_subprov_areas.xlsx | CEEI only | North Vancouver District |
| pop_municipal_subprov_areas.xlsx | CEEI only | Norther Rockies Regional Municipality |
| pop_municipal_subprov_areas.xlsx | CEEI only | Northern Rockies |
| pop_municipal_subprov_areas.xlsx | CEEI only | Northern Rockies RD |
| pop_municipal_subprov_areas.xlsx | CEEI only | Northern Rockies Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Okanagan-Similkameen Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | One Hundred Mile House |
| pop_municipal_subprov_areas.xlsx | CEEI only | Peace River Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Powell River Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Queen Charlotte |
| pop_municipal_subprov_areas.xlsx | CEEI only | Sechelt |
| pop_municipal_subprov_areas.xlsx | CEEI only | Sechelt IGD |
| pop_municipal_subprov_areas.xlsx | CEEI only | Skeena-Queen Charlotte |
| pop_municipal_subprov_areas.xlsx | CEEI only | Skeena-Queen Charlotte Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Squamish-Lillooet Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Stikine |
| pop_municipal_subprov_areas.xlsx | CEEI only | Stikine Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Strathcona Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Sun Peaks Mountain Resort |
| pop_municipal_subprov_areas.xlsx | CEEI only | Sunshine Coast Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | CEEI only | Thompson-Nicola Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | BC Stats only | 100 Mile House |
| pop_municipal_subprov_areas.xlsx | BC Stats only | Daajing Giids |
| pop_municipal_subprov_areas.xlsx | BC Stats only | Langley, City of |
| pop_municipal_subprov_areas.xlsx | BC Stats only | Langley, District Municipality |
| pop_municipal_subprov_areas.xlsx | BC Stats only | North Coast |
| pop_municipal_subprov_areas.xlsx | BC Stats only | North Vancouver, City of |
| pop_municipal_subprov_areas.xlsx | BC Stats only | North Vancouver, District Municipality |
| pop_municipal_subprov_areas.xlsx | BC Stats only | Northern Rockies (Census Division) |
| pop_municipal_subprov_areas.xlsx | BC Stats only | Sechelt District Municipality |
| pop_municipal_subprov_areas.xlsx | BC Stats only | Stikine (Census Division) |
| pop_municipal_subprov_areas.xlsx | BC Stats only | Sun Peaks Mountain |
| pop_municipal_subprov_areas.xlsx | BC Stats only | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | BC Stats only | qathet |
| pop_municipal_subprov_areas.xlsx | BC Stats only | shíshálh Nation Gov Dist (Part-Sunshine Coast) |
| pop_municipal_subprov_areas.xlsx | BC Stats only | shíshálh Nation Gov Dist (Part-qathet) |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Alberni-Clayoquot Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Bulkley-Nechako Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Capital Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Cariboo Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Central Coast Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Central Kootenay Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Central Okanagan Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Columbia-Shuswap Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Comox Valley Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Cowichan Valley Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | East Kootenay Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Fraser Valley Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Fraser-Fort George Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Kitimat-Stikine Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Kootenay Boundary Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Langley City |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Langley Township |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Metro-Vancouver Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Mount Waddington Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Nanaimo RD |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Nanaimo Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | North Okanagan Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | North Vancouver City |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | North Vancouver District |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Norther Rockies Regional Municipality |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Northern Rockies |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Northern Rockies RD |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Northern Rockies Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Okanagan-Similkameen Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | One Hundred Mile House |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Peace River Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Powell River Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Queen Charlotte |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Sechelt |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Sechelt IGD |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Skeena-Queen Charlotte |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Skeena-Queen Charlotte Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Squamish-Lillooet Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Stikine |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Stikine Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Strathcona Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Sun Peaks Mountain Resort |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Sunshine Coast Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | Thompson-Nicola Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | BC Stats only | 100 Mile House |
| pop_municipal_subprov_areas_2001_2011.xlsx | BC Stats only | Daajing Giids |
| pop_municipal_subprov_areas_2001_2011.xlsx | BC Stats only | Langley, City of |
| pop_municipal_subprov_areas_2001_2011.xlsx | BC Stats only | Langley, District Municipality |
| pop_municipal_subprov_areas_2001_2011.xlsx | BC Stats only | North Coast |
| pop_municipal_subprov_areas_2001_2011.xlsx | BC Stats only | North Vancouver, City of |
| pop_municipal_subprov_areas_2001_2011.xlsx | BC Stats only | North Vancouver, District Municipality |
| pop_municipal_subprov_areas_2001_2011.xlsx | BC Stats only | Northern Rockies (Census Division) |
| pop_municipal_subprov_areas_2001_2011.xlsx | BC Stats only | Sechelt District Municipality |
| pop_municipal_subprov_areas_2001_2011.xlsx | BC Stats only | Stikine (Census Division) |
| pop_municipal_subprov_areas_2001_2011.xlsx | BC Stats only | Sun Peaks Mountain |
| pop_municipal_subprov_areas_2001_2011.xlsx | BC Stats only | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | BC Stats only | qathet |
| pop_municipal_subprov_areas_2001_2011.xlsx | BC Stats only | shíshálh Nation Gov Dist (Part-Sunshine Coast) |
| pop_municipal_subprov_areas_2001_2011.xlsx | BC Stats only | shíshálh Nation Gov Dist (Part-qathet) |

### Codes: CEEI `ORG_UNIT` → BC Stats `SGC` (candidate rule)

Rule tested: `59CDCSD → CDCSD` (municipality), `10059CD → CD000` (regional district), `20059CD → CD999` (unincorporated). BC Stats SGC has no leading zeros (e.g. `9052`). This is a candidate mapping inferred from the data, not a documented crosswalk.

| BC Stats workbook | CEEI codes mapped | BC Stats codes | Matched | CEEI only | BC Stats only |
| --- | --- | --- | --- | --- | --- |
| pop_municipal_subprov_areas.xlsx | 220 | 220 | 219 | 1 | 1 |
| pop_municipal_subprov_areas_2001_2011.xlsx | 220 | 220 | 219 | 1 | 1 |

| BC Stats workbook | Direction | CEEI ORG_UNIT | SGC | Name | BC Stats area type |
| --- | --- | --- | --- | --- | --- |
| pop_municipal_subprov_areas.xlsx | CEEI only | 5959816 | 59816 | Norther Rockies Regional Municipality, Northern Rockies Regional Municipality | — |
| pop_municipal_subprov_areas.xlsx | BC Stats only | — | 27806 | shíshálh Nation Gov Dist (Part-qathet) | IGD |
| pop_municipal_subprov_areas_2001_2011.xlsx | CEEI only | 5959816 | 59816 | Norther Rockies Regional Municipality, Northern Rockies Regional Municipality | — |
| pop_municipal_subprov_areas_2001_2011.xlsx | BC Stats only | — | 27806 | shíshálh Nation Gov Dist (Part-qathet) | IGD |

Code matches whose names differ (these pairs are what a name join would miss):

| BC Stats workbook | CEEI ORG_UNIT | SGC | CEEI name(s) | BC Stats name |
| --- | --- | --- | --- | --- |
| pop_municipal_subprov_areas.xlsx | 2005901 | 1999 | East Kootenay, East Kootenay Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005903 | 3999 | Central Kootenay, Central Kootenay Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005905 | 5999 | Kootenay Boundary, Kootenay Boundary Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005907 | 7999 | Okanagan-Similkameen, Okanagan-Similkameen Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005909 | 9999 | Fraser Valley, Fraser Valley Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 5915001 | 15001 | Langley Township | Langley, District Municipality |
| pop_municipal_subprov_areas.xlsx | 5915002 | 15002 | Langley City | Langley, City of |
| pop_municipal_subprov_areas.xlsx | 5915046 | 15046 | North Vancouver District | North Vancouver, District Municipality |
| pop_municipal_subprov_areas.xlsx | 5915051 | 15051 | North Vancouver City | North Vancouver, City of |
| pop_municipal_subprov_areas.xlsx | 2005915 | 15999 | Metro-Vancouver, Metro-Vancouver Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005917 | 17999 | Capital Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005919 | 19999 | Cowichan Valley, Cowichan Valley Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005921 | 21999 | Nanaimo Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005923 | 23999 | Alberni-Clayoquot, Alberni-Clayoquot Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005924 | 24999 | Strathcona, Strathcona Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005926 | 26999 | Comox Valley, Comox Valley Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 1005927 | 27000 | Powell River | qathet |
| pop_municipal_subprov_areas.xlsx | 2005927 | 27999 | Powell River, Powell River Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 5929011 | 29011 | Sechelt | Sechelt District Municipality |
| pop_municipal_subprov_areas.xlsx | 5929803 | 29803 | Sechelt IGD | shíshálh Nation Gov Dist (Part-Sunshine Coast) |
| pop_municipal_subprov_areas.xlsx | 2005929 | 29999 | Sunshine Coast, Sunshine Coast Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005931 | 31999 | Squamish-Lillooet Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 5933045 | 33045 | Sun Peaks Mountain Resort | Sun Peaks Mountain |
| pop_municipal_subprov_areas.xlsx | 2005933 | 33999 | Thompson-Nicola, Thompson-Nicola Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005935 | 35999 | Central Okanagan, Central Okanagan Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005937 | 37999 | North Okanagan, North Okanagan Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005939 | 39999 | Columbia-Shuswap Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 5941005 | 41005 | One Hundred Mile House | 100 Mile House |
| pop_municipal_subprov_areas.xlsx | 2005941 | 41999 | Cariboo, Cariboo Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005943 | 43999 | Mount Waddington Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005945 | 45999 | Central Coast Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 1005947 | 47000 | Skeena-Queen Charlotte | North Coast |
| pop_municipal_subprov_areas.xlsx | 5947026 | 47026 | Queen Charlotte | Daajing Giids |
| pop_municipal_subprov_areas.xlsx | 2005947 | 47999 | Skeena-Queen Charlotte Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005949 | 49999 | Kitimat-Stikine Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005951 | 51999 | Bulkley-Nechako Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005953 | 53999 | Fraser-Fort George, Fraser-Fort George Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 2005955 | 55999 | Peace River, Peace River Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 1005957 | 57000 | Stikine | Stikine (Census Division) |
| pop_municipal_subprov_areas.xlsx | 2005957 | 57999 | Stikine Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas.xlsx | 1005959 | 59000 | Northern Rockies, Northern Rockies RD | Northern Rockies (Census Division) |
| pop_municipal_subprov_areas.xlsx | 5959007 | 59007 | Northern Rockies | Northern Rockies Regional Municipality |
| pop_municipal_subprov_areas.xlsx | 2005959 | 59999 | Northern Rockies Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005901 | 1999 | East Kootenay, East Kootenay Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005903 | 3999 | Central Kootenay, Central Kootenay Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005905 | 5999 | Kootenay Boundary, Kootenay Boundary Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005907 | 7999 | Okanagan-Similkameen, Okanagan-Similkameen Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005909 | 9999 | Fraser Valley, Fraser Valley Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 5915001 | 15001 | Langley Township | Langley, District Municipality |
| pop_municipal_subprov_areas_2001_2011.xlsx | 5915002 | 15002 | Langley City | Langley, City of |
| pop_municipal_subprov_areas_2001_2011.xlsx | 5915046 | 15046 | North Vancouver District | North Vancouver, District Municipality |
| pop_municipal_subprov_areas_2001_2011.xlsx | 5915051 | 15051 | North Vancouver City | North Vancouver, City of |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005915 | 15999 | Metro-Vancouver, Metro-Vancouver Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005917 | 17999 | Capital Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005919 | 19999 | Cowichan Valley, Cowichan Valley Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005921 | 21999 | Nanaimo Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005923 | 23999 | Alberni-Clayoquot, Alberni-Clayoquot Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005924 | 24999 | Strathcona, Strathcona Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005926 | 26999 | Comox Valley, Comox Valley Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 1005927 | 27000 | Powell River | qathet |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005927 | 27999 | Powell River, Powell River Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 5929011 | 29011 | Sechelt | Sechelt District Municipality |
| pop_municipal_subprov_areas_2001_2011.xlsx | 5929803 | 29803 | Sechelt IGD | shíshálh Nation Gov Dist (Part-Sunshine Coast) |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005929 | 29999 | Sunshine Coast, Sunshine Coast Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005931 | 31999 | Squamish-Lillooet Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 5933045 | 33045 | Sun Peaks Mountain Resort | Sun Peaks Mountain |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005933 | 33999 | Thompson-Nicola, Thompson-Nicola Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005935 | 35999 | Central Okanagan, Central Okanagan Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005937 | 37999 | North Okanagan, North Okanagan Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005939 | 39999 | Columbia-Shuswap Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 5941005 | 41005 | One Hundred Mile House | 100 Mile House |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005941 | 41999 | Cariboo, Cariboo Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005943 | 43999 | Mount Waddington Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005945 | 45999 | Central Coast Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 1005947 | 47000 | Skeena-Queen Charlotte | North Coast |
| pop_municipal_subprov_areas_2001_2011.xlsx | 5947026 | 47026 | Queen Charlotte | Daajing Giids |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005947 | 47999 | Skeena-Queen Charlotte Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005949 | 49999 | Kitimat-Stikine Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005951 | 51999 | Bulkley-Nechako Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005953 | 53999 | Fraser-Fort George, Fraser-Fort George Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005955 | 55999 | Peace River, Peace River Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 1005957 | 57000 | Stikine | Stikine (Census Division) |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005957 | 57999 | Stikine Unincorporated Areas | Unincorporated Areas |
| pop_municipal_subprov_areas_2001_2011.xlsx | 1005959 | 59000 | Northern Rockies, Northern Rockies RD | Northern Rockies (Census Division) |
| pop_municipal_subprov_areas_2001_2011.xlsx | 5959007 | 59007 | Northern Rockies | Northern Rockies Regional Municipality |
| pop_municipal_subprov_areas_2001_2011.xlsx | 2005959 | 59999 | Northern Rockies Unincorporated Areas | Unincorporated Areas |

CEEI codes the rule does not cover:

| ORG_UNIT | ORG_NAME | Rows |
| --- | --- | --- |
| 9000000 | British Columbia | 28 |

### CEEI `ORG_UNIT` codes with more than one name or parent

| ORG_UNIT | ORG_NAME / ORG_PART (years) |
| --- | --- |
| 1005901 | East Kootenay / part 1005901 (2007, 2010, 2012–2021); East Kootenay / part 9000000 (2007, 2010, 2012–2022) |
| 1005903 | Central Kootenay / part 1005903 (2007, 2010, 2012–2021); Central Kootenay / part 9000000 (2007, 2010, 2012–2022) |
| 1005905 | Kootenay Boundary / part 1005905 (2007, 2010, 2012–2021); Kootenay Boundary / part 9000000 (2007, 2010, 2012–2022) |
| 1005907 | Okanagan-Similkameen / part 1005907 (2007, 2010, 2012–2021); Okanagan-Similkameen / part 9000000 (2007, 2010, 2012–2022) |
| 1005909 | Fraser Valley / part 1005909 (2007, 2010, 2012–2021); Fraser Valley / part 9000000 (2007, 2010, 2012–2022) |
| 1005915 | Metro-Vancouver / part 1005915 (2007, 2010, 2012–2021); Metro-Vancouver / part 9000000 (2007, 2010, 2012–2022) |
| 1005917 | Capital / part 1005917 (2007, 2010, 2012–2021); Capital / part 9000000 (2007, 2010, 2012–2022) |
| 1005919 | Cowichan Valley / part 1005919 (2007, 2010, 2012–2021); Cowichan Valley / part 9000000 (2007, 2010, 2012–2022) |
| 1005921 | Nanaimo / part 9000000 (2022); Nanaimo RD / part 1005921 (2007, 2010, 2012–2021); Nanaimo RD / part 9000000 (2007, 2010, 2012–2022) |
| 1005923 | Alberni-Clayoquot / part 1005923 (2007, 2010, 2012–2021); Alberni-Clayoquot / part 9000000 (2007, 2010, 2012–2022) |
| 1005924 | Strathcona / part 1005924 (2007, 2010, 2012–2021); Strathcona / part 9000000 (2007, 2010, 2012–2022) |
| 1005926 | Comox Valley / part 1005926 (2007, 2010, 2012–2021); Comox Valley / part 9000000 (2007, 2010, 2012–2022) |
| 1005927 | Powell River / part 1005927 (2007, 2010, 2012–2021); Powell River / part 9000000 (2007, 2010, 2012–2022) |
| 1005929 | Sunshine Coast / part 1005929 (2007, 2010, 2012–2021); Sunshine Coast / part 9000000 (2007, 2010, 2012–2022) |
| 1005931 | Squamish-Lillooet / part 1005931 (2007, 2010, 2012–2021); Squamish-Lillooet / part 9000000 (2007, 2010, 2012–2022) |
| 1005933 | Thompson-Nicola / part 1005933 (2007, 2010, 2012–2021); Thompson-Nicola / part 9000000 (2007, 2010, 2012–2022) |
| 1005935 | Central Okanagan / part 1005935 (2007, 2010, 2012–2021); Central Okanagan / part 9000000 (2007, 2010, 2012–2022) |
| 1005937 | North Okanagan / part 1005937 (2007, 2010, 2012–2021); North Okanagan / part 9000000 (2007, 2010, 2012–2022) |
| 1005939 | Columbia-Shuswap / part 1005939 (2007, 2010, 2012–2021); Columbia-Shuswap / part 9000000 (2007, 2010, 2012–2022) |
| 1005941 | Cariboo / part 1005941 (2007, 2010, 2012–2021); Cariboo / part 9000000 (2007, 2010, 2012–2022) |
| 1005943 | Mount Waddington / part 1005943 (2007, 2010, 2012–2021); Mount Waddington / part 9000000 (2007, 2010, 2012–2022) |
| 1005945 | Central Coast / part 1005945 (2007, 2010, 2012–2021); Central Coast / part 9000000 (2007, 2010, 2012–2022) |
| 1005947 | Skeena-Queen Charlotte / part 1005947 (2007, 2010, 2012–2021); Skeena-Queen Charlotte / part 9000000 (2007, 2010, 2012–2022) |
| 1005949 | Kitimat-Stikine / part 1005949 (2007, 2010, 2012–2021); Kitimat-Stikine / part 9000000 (2007, 2010, 2012–2022) |
| 1005951 | Bulkley-Nechako / part 1005951 (2007, 2010, 2012–2021); Bulkley-Nechako / part 9000000 (2007, 2010, 2012–2022) |
| 1005953 | Fraser-Fort George / part 1005953 (2007, 2010, 2012–2021); Fraser-Fort George / part 9000000 (2007, 2010, 2012–2022) |
| 1005955 | Peace River / part 1005955 (2007, 2010, 2012–2021); Peace River / part 9000000 (2007, 2010, 2012–2022) |
| 1005957 | Stikine / part 1005957 (2007, 2010, 2012–2021); Stikine / part 9000000 (2007, 2010, 2012–2022) |
| 1005959 | Northern Rockies / part 1005959 (2007, 2010, 2012–2021); Northern Rockies / part 9000000 (2021–2022); Northern Rockies RD / part 9000000 (2007, 2010, 2012–2022) |
| 2005901 | East Kootenay / part 1005901 (2007, 2010); East Kootenay Unincorporated Areas / part 1005901 (2007, 2010, 2012–2022) |
| 2005903 | Central Kootenay / part 1005903 (2007, 2010); Central Kootenay Unincorporated Areas / part 1005903 (2007, 2010, 2012–2022) |
| 2005905 | Kootenay Boundary / part 1005905 (2007, 2010); Kootenay Boundary Unincorporated Areas / part 1005905 (2007, 2010, 2012–2022) |
| 2005907 | Okanagan-Similkameen / part 1005907 (2007, 2010); Okanagan-Similkameen Unincorporated Areas / part 1005907 (2007, 2010, 2012–2022) |
| 2005909 | Fraser Valley / part 1005909 (2007, 2010); Fraser Valley Unincorporated Areas / part 1005909 (2007, 2010, 2012–2022) |
| 2005915 | Metro-Vancouver / part 1005915 (2007, 2010); Metro-Vancouver Unincorporated Areas / part 1005915 (2007, 2010, 2012–2022) |
| 2005919 | Cowichan Valley / part 1005919 (2007, 2010); Cowichan Valley Unincorporated Areas / part 1005919 (2007, 2010, 2012–2022) |
| 2005923 | Alberni-Clayoquot / part 1005923 (2007, 2010); Alberni-Clayoquot Unincorporated Areas / part 1005923 (2007, 2010, 2012–2022) |
| 2005924 | Strathcona / part 1005924 (2007, 2010); Strathcona Unincorporated Areas / part 1005924 (2007, 2010, 2012–2022) |
| 2005926 | Comox Valley / part 1005926 (2007, 2010); Comox Valley Unincorporated Areas / part 1005926 (2007, 2010, 2012–2022) |
| 2005927 | Powell River / part 1005927 (2007, 2010); Powell River Unincorporated Areas / part 1005927 (2007, 2010, 2012–2022) |
| 2005929 | Sunshine Coast / part 1005929 (2007, 2010); Sunshine Coast Unincorporated Areas / part 1005929 (2007, 2010, 2012–2022) |
| 2005933 | Thompson-Nicola / part 1005933 (2007, 2010); Thompson-Nicola Unincorporated Areas / part 1005933 (2007, 2010, 2012–2022) |
| 2005935 | Central Okanagan / part 1005935 (2007, 2010); Central Okanagan Unincorporated Areas / part 1005935 (2007, 2010, 2012–2022) |
| 2005937 | North Okanagan / part 1005937 (2007, 2010); North Okanagan Unincorporated Areas / part 1005937 (2007, 2010, 2012–2022) |
| 2005941 | Cariboo / part 1005941 (2007, 2010); Cariboo Unincorporated Areas / part 1005941 (2007, 2010, 2012–2022) |
| 2005953 | Fraser-Fort George / part 1005953 (2007, 2010); Fraser-Fort George Unincorporated Areas / part 1005953 (2007, 2010, 2012–2022) |
| 2005955 | Peace River / part 1005955 (2007, 2010); Peace River Unincorporated Areas / part 1005955 (2007, 2010, 2012–2022) |
| 5901022 | Cranbrook / part 1005901 (2007, 2010, 2012–2022); Cranbrook / part 9000000 (2021) |
| 5901028 | Kimberley / part 1005901 (2007, 2010, 2012–2022); Kimberley / part 9000000 (2021) |
| 5901039 | Invermere / part 1005901 (2007, 2010, 2012–2022); Invermere / part 9000000 (2021) |
| 5901040 | Radium Hot Springs / part 1005901 (2007, 2010, 2012–2022); Radium Hot Springs / part 9000000 (2021) |
| 5901043 | Canal Flats / part 1005901 (2007, 2010, 2012–2022); Canal Flats / part 9000000 (2021) |
| 5939007 | Golden / part 1005939 (2007, 2010, 2012–2022); Golden / part 1005940 (2015–2016) |
| 5951032 | Bulkley-Nechako / part 1005951 (2021–2022); Granisle / part 1005951 (2007, 2010, 2012–2022) |
| 5959816 | Norther Rockies Regional Municipality / part 1005959 (2007, 2010, 2012–2022); Northern Rockies Regional Municipality / part 1005959 (2007, 2010, 2012–2022) |

## 4. Years by sector and fuel (`Combined`)

| Sector | Fuel | Unit | Years |
| --- | --- | --- | --- |
| CSMI | ELEC | kWh | 2007, 2010, 2012–2022 |
| CSMI | NG | GJ | 2007, 2010, 2012–2022 |
| CSMI | PPRO | GJ | 2007, 2010, 2012–2022 |
| CSMI | RNG | GJ | 2022 |
| MIXED | ELEC | kWh | 2021–2022 |
| Res | DPRO | GJ | 2007, 2010, 2012–2022 |
| Res | ELEC | kWh | 2007, 2010, 2012–2022 |
| Res | NG | GJ | 2007, 2010, 2012–2022 |
| Res | OIL | GJ | 2007, 2010, 2012–2022 |
| Res | PPRO | GJ | 2007, 2010, 2012–2022 |
| Res | RNG | GJ | 2022 |
| Res | WOOD | GJ | 2007, 2010, 2012–2022 |

## 5. Values (all long-format sheets)

Blank cells are counted as **null** (missing), never as zero. Excel errors (`#REF!`, `#N/A` …) are counted separately from other text.

| Sheet | Value field | Rows | Blank (null) | Numeric zero | Numeric-looking text | Excel errors | Other text | Non-numeric examples | Sources with blanks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Combined | CONSUMPTION_TOTAL | 20200 | 2 | 276 | 0 | 0 | 788 | 'W' (729), '-' (59) | Fortis Gas (2) |
| Combined | CONNECTION_TOTAL | 20200 | 2 | 276 | 0 | 0 | 59 | '-' (59) | Fortis Gas (2) |
| Combined | EMISSIONS NET IMPORTS (TCO2e) | 20200 | 0 | 337 | 0 | 0 | 729 | 'W' (729) | — |
| BC Hydro | CONSUMPTION_TOTAL | 5518 | 0 | 18 | 0 | 0 | 0 | — | — |
| BC Hydro | CONNECTION_TOTAL | 5518 | 0 | 18 | 0 | 0 | 0 | — | — |
| BC Hydro | EMISSIONS NET IMPORTS (TCO2e) | 5518 | 0 | 18 | 0 | 0 | 0 | — | — |
| BC Hydro RES Sector | CONSUMPTION_SINGLE/DUPLEX | 199 | 0 | 2 | 0 | 0 | 0 | — | — |
| BC Hydro RES Sector | CONNECTION_SINGLE/DUPLEX | 199 | 0 | 2 | 0 | 0 | 0 | — | — |
| BC Hydro RES Sector | CONSUMPTION_ROW HOME | 199 | 0 | 35 | 0 | 0 | 0 | — | — |
| BC Hydro RES Sector | CONNECTION_ROW HOME | 199 | 0 | 35 | 0 | 0 | 0 | — | — |
| BC Hydro RES Sector | CONSUMPTION_APARTMENT | 199 | 0 | 23 | 0 | 0 | 0 | — | — |
| BC Hydro RES Sector | CONNECTION_APARTMENT | 199 | 0 | 23 | 0 | 0 | 0 | — | — |
| BC Hydro RES Sector | CONSUMPTION_MOBILE/OTHER | 199 | 0 | 9 | 0 | 0 | 0 | — | — |
| BC Hydro RES Sector | CONNECTION_MOBILE/OTHER | 199 | 0 | 9 | 0 | 0 | 0 | — | — |
| BC Hydro RES Sector | CONSUMPTION_COMMON USE | 199 | 0 | 48 | 0 | 0 | 0 | — | — |
| BC Hydro RES Sector | CONNECTION_COMMON USE | 199 | 0 | 48 | 0 | 0 | 0 | — | — |
| BC Hydro RES Sector | RES_CONSUMPTION_TOTAL | 199 | 0 | 2 | 0 | 0 | 0 | — | — |
| BC Hydro RES Sector | RES_ CONNECTION_TOTAL | 199 | 0 | 2 | 0 | 0 | 0 | — | — |
| BC Hydro RES Sector | EMISSIONS NET IMPORTS (TCO2e) | 199 | 0 | 2 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_CONSTRUCTION | 199 | 0 | 61 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_CONSTRUCTION | 199 | 0 | 61 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_FOOD RETAIL | 199 | 0 | 40 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_FOOD RETAIL | 199 | 0 | 40 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_HEALTH SERVICES | 199 | 0 | 69 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_HEALTH SERVICES | 199 | 0 | 69 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_HOTELS | 199 | 0 | 21 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_HOTELS | 199 | 0 | 21 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_IRRIGATION | 199 | 0 | 125 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_IRRIGATION | 199 | 0 | 125 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_NON-FOOD RETAIL | 199 | 0 | 10 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_NON-FOOD RETAIL | 199 | 0 | 10 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_NURSING HOME | 199 | 0 | 115 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_NURSING HOME | 199 | 0 | 115 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_OFFICES | 199 | 0 | 2 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_OFFICES | 199 | 0 | 2 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_PUBLIC EV CHARGING | 199 | 0 | 159 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_PUBLIC EV CHARGING | 199 | 0 | 159 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_PUBLIC HOSPITAL | 199 | 0 | 176 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_PUBLIC HOSPITAL | 199 | 0 | 176 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_RESTAURANT | 199 | 0 | 32 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_RESTAURANT | 199 | 0 | 32 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_SCHOOL | 199 | 0 | 37 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_SCHOOL | 199 | 0 | 37 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_STREET LIGHT | 199 | 0 | 9 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_STREET LIGHT | 199 | 0 | 9 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_UNIVERSITY/COLLEGE | 199 | 0 | 152 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_UNIVERSITY/COLLEGE | 199 | 0 | 152 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_WAREHOUSES | 199 | 0 | 26 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_WAREHOUSES | 199 | 0 | 26 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_OTHER COMMERCIAL | 199 | 0 | 9 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_OTHER COMMERCIAL | 199 | 0 | 8 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_IND_AGRICULTURE | 199 | 0 | 75 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_IND_AGRICULTURE | 199 | 0 | 75 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_IND_CHEMICAL | 199 | 0 | 119 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_IND_CHEMICAL | 199 | 0 | 119 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_IND_FOOD/BEVERAGES | 199 | 0 | 62 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_IND_FOOD/BEVERAGES | 199 | 0 | 62 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_IND_MANUFACTURING | 199 | 0 | 25 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_IND_MANUFACTURING | 199 | 0 | 25 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_IND_MUNICIPAL PUMPING | 199 | 0 | 29 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_IND_MUNICIPAL PUMPING | 199 | 0 | 29 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_IND_NON-BUILDINGS | 199 | 0 | 3 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_IND_NON-BUILDINGS | 199 | 0 | 3 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_IND_TRANSPORTATION | 199 | 0 | 30 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_IND_TRANSPORTATION | 199 | 0 | 30 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_IND_WOOD | 199 | 0 | 51 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_IND_WOOD | 199 | 0 | 51 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONSUMPTION_IND_OTHER INDUSTRIAL | 199 | 0 | 33 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CONNECTION_IND_OTHER INDUSTRIAL | 199 | 0 | 33 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | COM_CONSUMPTION_TOTAL | 199 | 0 | 2 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | COM_CONNECTION_TOTAL | 199 | 0 | 2 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | IND_CONSUMPTION_TOTAL | 199 | 0 | 3 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | IND_CONNECTION_TOTAL | 199 | 0 | 3 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CSMI_CONSUMPTION_TOTAL | 199 | 0 | 2 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | CSMI_CONNECTION_TOTAL | 199 | 0 | 2 | 0 | 0 | 0 | — | — |
| BC Hydro CSMI Sector | EMISSIONS NET IMPORTS (TCO2e) | 199 | 0 | 2 | 0 | 0 | 0 | — | — |
| FBC Elec | CONSUMPTION_TOTAL | 780 | 0 | 20 | 0 | 0 | 59 | '-' (59) | — |
| FBC Elec | CONNECTION_TOTAL | 780 | 0 | 20 | 0 | 0 | 59 | '-' (59) | — |
| FBC Elec | EMISSIONS NET IMPORTS (TCO2e) | 780 | 0 | 79 | 0 | 0 | 0 | — | — |
| FBC Gas | CONSUMPTION_TOTAL | 3697 | 2 | 0 | 0 | 0 | 0 | — | Fortis Gas (2) |
| FBC Gas | CONNECTION_TOTAL | 3697 | 2 | 0 | 0 | 0 | 0 | — | Fortis Gas (2) |
| FBC Gas | EMISSIONS (TCO2e) | 3697 | 0 | 2 | 0 | 0 | 0 | — | — |
| FBC RNG | CONSUMPTION_TOTAL | 438 | 0 | 238 | 0 | 0 | 0 | — | — |
| FBC RNG | CONNECTION_TOTAL | 438 | 0 | 238 | 0 | 0 | 0 | — | — |
| FBC RNG | EMISSIONS (TCO2e) | 438 | 0 | 238 | 0 | 0 | 0 | — | — |
| Corix | EMISSIONS (TCO2e) | 28 | 0 | 0 | 0 | 0 | 28 | '2017PPROGJ' (4), '2016PPROGJ' (4), '2015PPROGJ' (4), '2014PPROGJ' (4) | — |
| Wood | CONSUMPTION_TOTAL | 2847 | 0 | 0 | 0 | 0 | 243 | 'W' (243) | — |
| Wood | EMISSIONS (TCO2e) | 2847 | 0 | 0 | 0 | 0 | 243 | 'W' (243) | — |
| HtgOil | CONSUMPTION_TOTAL | 2847 | 0 | 0 | 0 | 0 | 243 | 'W' (243) | — |
| HtgOil | EMISSIONS (TCO2e) | 2847 | 0 | 0 | 0 | 0 | 243 | 'W' (243) | — |
| Propane | CONSUMPTION_TOTAL | 2847 | 0 | 0 | 0 | 0 | 243 | 'W' (243) | — |
| Propane | EMISSIONS (TCO2e) | 2847 | 0 | 0 | 0 | 0 | 243 | 'W' (243) | — |

53 other sheet/field combinations are fully numeric with no zeros or blanks and are not listed.

## 6. Category labels by year (`Combined`)

| Field | Year | Observed labels | Label count |
| --- | --- | --- | --- |
| ENERGY TYPE | 2007 | DPRO, ELEC, NG, OIL, PPRO, WOOD | 6 |
| ENERGY TYPE | 2010 | DPRO, ELEC, NG, OIL, PPRO, WOOD | 6 |
| ENERGY TYPE | 2012 | DPRO, ELEC, NG, OIL, PPRO, WOOD | 6 |
| ENERGY TYPE | 2013 | DPRO, ELEC, NG, OIL, PPRO, WOOD | 6 |
| ENERGY TYPE | 2014 | DPRO, ELEC, NG, OIL, PPRO, WOOD | 6 |
| ENERGY TYPE | 2015 | DPRO, ELEC, NG, OIL, PPRO, WOOD | 6 |
| ENERGY TYPE | 2016 | DPRO, ELEC, NG, OIL, PPRO, WOOD | 6 |
| ENERGY TYPE | 2017 | DPRO, ELEC, NG, OIL, PPRO, WOOD | 6 |
| ENERGY TYPE | 2018 | DPRO, ELEC, NG, OIL, PPRO, WOOD | 6 |
| ENERGY TYPE | 2019 | DPRO, ELEC, NG, OIL, PPRO, WOOD | 6 |
| ENERGY TYPE | 2020 | DPRO, ELEC, NG, OIL, PPRO, WOOD | 6 |
| ENERGY TYPE | 2021 | DPRO, ELEC, NG, OIL, PPRO, WOOD | 6 |
| ENERGY TYPE | 2022 | DPRO, ELEC, NG, OIL, PPRO, RNG, WOOD | 7 |
| ENERGY UNIT | 2007 | GJ, kWh | 2 |
| ENERGY UNIT | 2010 | GJ, kWh | 2 |
| ENERGY UNIT | 2012 | GJ, kWh | 2 |
| ENERGY UNIT | 2013 | GJ, kWh | 2 |
| ENERGY UNIT | 2014 | GJ, kWh | 2 |
| ENERGY UNIT | 2015 | GJ, kWh | 2 |
| ENERGY UNIT | 2016 | GJ, kWh | 2 |
| ENERGY UNIT | 2017 | GJ, kWh | 2 |
| ENERGY UNIT | 2018 | GJ, kWh | 2 |
| ENERGY UNIT | 2019 | GJ, kWh | 2 |
| ENERGY UNIT | 2020 | GJ, kWh | 2 |
| ENERGY UNIT | 2021 | GJ, kWh | 2 |
| ENERGY UNIT | 2022 | GJ, kWh | 2 |
| SUB SECTOR | 2007 | CSMI, Res | 2 |
| SUB SECTOR | 2010 | CSMI, Res | 2 |
| SUB SECTOR | 2012 | CSMI, Res | 2 |
| SUB SECTOR | 2013 | CSMI, Res | 2 |
| SUB SECTOR | 2014 | CSMI, Res | 2 |
| SUB SECTOR | 2015 | CSMI, Res | 2 |
| SUB SECTOR | 2016 | CSMI, Res | 2 |
| SUB SECTOR | 2017 | CSMI, Res | 2 |
| SUB SECTOR | 2018 | CSMI, Res | 2 |
| SUB SECTOR | 2019 | CSMI, Res | 2 |
| SUB SECTOR | 2020 | CSMI, Res | 2 |
| SUB SECTOR | 2021 | CSMI, MIXED, Res | 3 |
| SUB SECTOR | 2022 | CSMI, MIXED, Res | 3 |

## 7. Hand reconciliation

Community: **Abbotsford**; year: **2022**; `Combined` rows: **10**.

No rows are aggregated here — the hand calculation is yours. The last column shows the consumption value for the same year/source/code/fuel/unit/sector in each per-utility sheet, so you can check `Combined` against its source sheet.

| Combined row | Source | Fuel | Unit | Sector | Consumption | Connections | Emissions (tCO2e) | Per-utility sheet consumption |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | BC Hydro | ELEC | kWh | Res | 538,127,235.52 | 48,760.00 | 6,187.60 | BC Hydro r2: 538,127,235.52; BC Hydro RES Sector r2: null |
| 199 | BC Hydro | ELEC | kWh | CSMI | 885,066,470.33 | 9,428.00 | 10,176.85 | BC Hydro r199: 885,066,470.33; BC Hydro CSMI Sector r2: null |
| 396 | BC Hydro | ELEC | kWh | MIXED | 15,147,269.91 | 2.00 | 174.17 | BC Hydro r396: 15,147,269.91 |
| 724 | Fortis Gas | NG | GJ | Res | 2,953,169.73 | 33,171.09 | 148,312.28 | FBC Gas r72: 2,953,169.73 |
| 866 | Fortis Gas | NG | GJ | CSMI | 5,769,100.80 | 4,210.00 | 289,732.24 | FBC Gas r214: 5,769,100.80 |
| 1034 | Fortis RNG | RNG | GJ | Res | 2,501.10 | 265.00 | 0.67 | FBC RNG r95: 2,501.10 |
| 1253 | Fortis RNG | RNG | GJ | CSMI | 51,623.00 | 10.00 | 13.76 | FBC RNG r314: 51,623.00 |
| 1529 | Estimate-Wood | WOOD | GJ | Res | 'W' | 1.00 | 'W' | Wood r67: 'W' |
| 1748 | Estimate-Heating Oil | OIL | GJ | Res | 'W' | 1.00 | 'W' | HtgOil r67: 'W' |
| 1967 | Estimate-Propane | DPRO | GJ | Res | 'W' | 1.00 | 'W' | Propane r67: 'W' |
