# GDOT Traffic Data Review

## Phase 1: Dataset Inventory, Structure, and Documentation Assessment

**Scope:** 2025 Georgia Department of Transportation (GDOT) traffic datasets, with particular attention to Cobb, Fulton, and Gwinnett counties.

**Assessment status:** Initial structural review completed. No extensive statistical or traffic trend analysis performed.

---

## Executive Summary

I reviewed both supplied Excel workbooks and the three supporting GDOT reference documents.

**The principal finding is that the workbooks are complementary, but they are not interchangeable.**

- The **AADT and Truck Percentage workbook** provides historical traffic volumes and truck percentages from 2015 through 2025.
- The **Annualized Statistics workbook** provides additional information about 2025 traffic measurements, including statistical classification, truck volumes, station types, and traffic engineering factors.
- Both contain Station IDs that can be used to relate records.
- All 25,790 Station IDs in the Annualized Statistics workbook appear in the historical workbook.
- However, the historical workbook contains additional stations and duplicate Station IDs.

An initial comparison also found that the 2025 AADT values and shared location fields agree for the matching records when duplicate historical records are accounted for.

This is encouraging, but it does not establish that all fields or historical records are consistent.

**Recommendation:** Treat the historical workbook as the primary source for longitudinal coverage and the Annualized Statistics workbook as the source of 2025 measurement context.

---

## 1. Dataset Inventory

### 1.1 Workbook A: Historical AADT and Truck Percentages

**File:** `aadt_and_truckpct_2025 1.xlsx`

| Attribute | Finding |
|---|---|
| Worksheet | `aadt_and_truckpct_2025` |
| Total rows | 27,581 |
| Header rows | 1 |
| Data records | **27,580** |
| Columns | 26 |
| Unique Station IDs | 27,536 |
| Duplicate Station IDs | 44 |
| Reporting years | 2015–2025 |
| Geographic scope | Georgia statewide |
| Primary subject | Historical traffic volume and truck percentages |

#### Purpose

This workbook provides a historical view of Annual Average Daily Traffic (AADT) and truck percentages at traffic monitoring locations.

Its structure is **wide-format**: each station occupies a row, with separate columns for each reporting year's traffic measurements.

#### Field inventory

**Station information**

1. Station ID
2. Functional Class
3. Latitude
4. Longitude

**Annual measurements**

Each year has two fields:

- `AADT_YYYY`
- `Truck%_YYYY`

The available years are 2025, 2024, 2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, and 2015.

#### Apparent data types

| Field | Observed type |
|---|---|
| Station ID | Text |
| Functional Class | Text |
| Latitude | Decimal number |
| Longitude | Decimal number |
| AADT fields | Integer |
| Truck percentage fields | Integer or decimal number |

The numeric fields also contain blanks.

#### Initial structural observations

- The workbook contains **44 more rows than unique Station IDs**.
- Some historical traffic values are missing.
- Truck percentage fields contain substantially more missing values than AADT fields.
- The 2025 AADT column contains 25,790 populated records and 1,790 blanks.
- Historical values are organized by reporting year, but the workbook does not contain a separate statistics-type field for each year.

**Important limitation:** A historical AADT value cannot automatically be classified as Actual, Estimated, or Calculated using this workbook alone.

### 1.2 Workbook B: Annualized Traffic Statistics

**File:** `annualized_statistics_2025 1.xlsx`

| Attribute | Finding |
|---|---|
| Worksheet | `annualized_statistics_2025` |
| Total rows | 25,791 |
| Header rows | 1 |
| Data records | **25,790** |
| Columns | 15 |
| Unique Station IDs | 25,790 |
| Duplicate Station IDs | 0 |
| Reporting year | 2025 |
| Geographic scope | Georgia statewide |
| Primary subject | Annualized traffic statistics and measurement context |

#### Purpose

This workbook provides a more detailed description of traffic statistics for the 2025 reporting year.

It contains fields that help explain how traffic measurements were obtained or derived.

#### Complete field inventory

| Field | Apparent data type |
|---|---|
| Station ID | Text |
| Functional Class | Text |
| Latitude | Decimal |
| Longitude | Decimal |
| Year | Integer |
| AADT | Integer |
| Statistics type | Text |
| Single-Unit Truck AADT | Integer |
| Combo-Unit Truck AADT | Integer |
| % Peak SU Trucks | Decimal |
| % Peak CU Trucks | Decimal |
| K-Factor | Decimal |
| D-Factor | Decimal |
| Future AADT | Integer |
| Station Type | Text |

#### Initial observations

Every record has a Year value of 2025.

The workbook contains three statistics classifications:

| Statistics type | Records |
|---|---:|
| Actual | 8,160 |
| Estimated | 17,185 |
| Calculated | 445 |
| **Total** | **25,790** |

It also distinguishes between:

| Station type | Records |
|---|---:|
| Short Term | 25,502 |
| CCS | 288 |
| **Total** | **25,790** |

These are record counts from the supplied workbook, not estimates of GDOT's total monitoring infrastructure.

---

## 2. Field Interpretation Summary

The primary field-definition reference is the supplied *Traffic Analysis and Data Application (TADA) Quick Reference Guide*, page 10, Table 2.

### 2.1 Identification and geographic fields

| Field | Documented meaning |
|---|---|
| Station ID | Identifier composed of a three-digit county FIPS code and four-digit site number |
| Functional Class | Classification of a road according to its transportation function |
| Latitude | Geographic coordinate indicating north-south position |
| Longitude | Geographic coordinate indicating east-west position |
| Year | Reporting year associated with the traffic data |

GDOT identifies seven broad functional classes:

1. Interstate
2. Freeways/Expressways
3. Other Principal Arterial
4. Minor Arterial
5. Major Collector
6. Minor Collector
7. Local

The actual workbook values also include rural and urban distinctions.

For example:

`3R : Rural Principal Arterial - Other`

The meaning is apparent from the descriptive label, although the supplied field-definition table does not separately document every encoded suffix.

### 2.2 Traffic volume and truck fields

| Field | Documented meaning |
|---|---|
| AADT | Average number of vehicles passing a counter during a 24-hour period |
| Single-Unit Truck AADT | Average daily traffic volume for FHWA vehicle categories 4–7, including buses |
| Combo-Unit Truck AADT | Average daily traffic volume for FHWA categories 8–13 |
| % Peak SU Trucks | Percentage of single-unit trucks during the hour with the highest total traffic volume |
| % Peak CU Trucks | Percentage of combination-unit trucks during that hour |
| Future AADT | Estimated AADT projected 20 years into the future |

#### Truck percentage fields in the historical workbook

The GDOT Traffic Monitoring Guide, Appendix D, defines truck percentage using vehicles in FHWA classes 4–13 divided by total vehicle volume, multiplied by 100.

This provides a documented interpretation of the historical truck percentage fields.

However, the supplied documentation does not explicitly establish how missing historical truck percentages should be interpreted.

They should remain missing rather than being treated as zero.

### 2.3 Traffic engineering factors

| Field | Documented meaning |
|---|---|
| K-Factor | Ratio of the 30th-highest hourly traffic volume to AADT |
| D-Factor | Proportion of traffic traveling in the predominant direction during a selected peak hour |

The GDOT monitoring guide provides equations for both measures in Appendix D.

**Data-format caution:** The workbooks store some percentages and factors as decimal values. Their display conventions must be distinguished from their mathematical definitions.

For example, a D-Factor of `0.54` represents a proportion of 54%.

The precise display convention for the `% Peak SU Trucks` and `% Peak CU Trucks` fields should be confirmed before transforming or comparing them with other percentages.

---

## 3. County Identification and Record Selection

GDOT's *Georgia Traffic Monitoring Guide*, Appendix A, identifies the following county Federal Information Processing Standards (FIPS) codes.

| County | FIPS code | Station ID prefix |
|---|---:|---|
| Cobb | **067** | `067-` |
| Fulton | **121** | `121-` |
| Gwinnett | **135** | `135-` |

### Recommended selection method

The Station ID should be retained as text.

Records can then be selected using the first three characters of the Station ID, with the expected hyphen delimiter.

For example:

- `067-2330` belongs to Cobb County.
- A Station ID beginning with `121-` belongs to Fulton County.
- A Station ID beginning with `135-` belongs to Gwinnett County.

This approach preserves leading zeros and avoids numeric conversion problems.

### Initial county coverage

| County | Historical rows | Historical unique IDs | 2025 annualized records |
|---|---:|---:|---:|
| Cobb | 830 | 827 | 735 |
| Fulton | 1,599 | 1,593 | 1,529 |
| Gwinnett | 780 | 777 | 721 |
| **Total** | **3,209** | **3,197** | **2,985** |

These counts show that the historical workbook has broader station coverage than the 2025 annualized workbook in all three counties.

They do not establish that every historical station was active in 2025.

---

## 4. Relationship Between the Workbooks

### 4.1 Shared fields

Both workbooks contain:

- Station ID
- Functional Class
- Latitude
- Longitude
- AADT information

The historical workbook contains annual AADT fields.

The annualized workbook contains a single AADT field associated with the Year field.

For 2025, the corresponding comparison is:

`Historical.AADT_2025` versus `Annualized.AADT`

### 4.2 Station ID overlap

The initial structural comparison produced these results:

| Relationship | Count |
|---|---:|
| Unique IDs in historical workbook | 27,536 |
| Unique IDs in annualized workbook | 25,790 |
| IDs appearing in both | 25,790 |
| IDs only in historical workbook | 1,746 |
| IDs only in annualized workbook | 0 |

**All Station IDs in the 2025 annualized workbook are represented in the historical workbook.**

This supports using the annualized dataset to supplement the historical records.

However, the reverse is not true.

The historical workbook includes additional stations without corresponding 2025 annualized records.

### 4.3 Initial shared-field consistency

For matching Station IDs, I compared:

- 2025 AADT
- Functional Class
- Latitude
- Longitude

The comparison found no mismatches in these fields when each annualized record was checked against the available historical records for that Station ID.

This is a limited consistency check, not proof of full dataset equivalence.

It does not establish that:

- All historical values are accurate.
- Duplicate Station IDs are interchangeable.
- Truck percentages reconcile with truck AADT fields.
- Station characteristics remained unchanged historically.
- Matching identifiers always refer to unchanged physical monitoring locations.

Those questions require additional validation.

---

## 5. Primary Keys and Identifier Limitations

### 5.1 Potential primary keys

#### Historical workbook

**Candidate:** Station ID

**Finding:** Not unique.

The workbook contains 44 duplicate Station IDs.

Consequently, Station ID alone is not a valid primary key for the supplied historical worksheet.

The duplicate records must be examined before choosing a definitive key.

#### Annualized Statistics workbook

**Candidate:** Station ID

**Finding:** Unique within the supplied 2025 extract.

All 25,790 Station IDs are unique.

For this particular extract, Station ID can function as a candidate primary key.

For a dataset containing multiple reporting years, a more appropriate candidate would be:

**Station ID + Year**

This would still require uniqueness testing.

### 5.2 Historical identity limitations

GDOT explains that traffic count segments are dynamic.

Segments may be:

- Added
- Removed
- Extended
- Divided
- Reconfigured following roadway changes

GDOT's monitoring guide, Section 11.2, describes the management of these segments.

Therefore, matching Station IDs should not automatically be interpreted as proof that the underlying roadway configuration remained unchanged.

**Recommendation:** Preserve Station ID, year, location, and available roadway classification information when preparing longitudinal records.

---

## 6. Overlapping Versus Complementary Information

The two datasets contain both overlapping and complementary information.

| Information | Historical workbook | Annualized workbook |
|---|---|---|
| Station ID | Yes | Yes |
| Functional Class | Yes | Yes |
| Geographic coordinates | Yes | Yes |
| 2025 AADT | Yes | Yes |
| Historical AADT | Yes, 2015–2025 | No |
| Historical truck percentages | Yes, 2015–2025 | No |
| Statistics type | No | Yes |
| Station type | No | Yes |
| Single-unit truck AADT | No | Yes |
| Combination-unit truck AADT | No | Yes |
| Peak truck percentages | No | Yes |
| K-Factor | No | Yes |
| D-Factor | No | Yes |
| Future AADT | No | Yes |

### Interpretation

The historical workbook provides the **time dimension**.

The annualized workbook provides additional **measurement and engineering context**.

Together, they could support more informed historical analysis, provided that the limitations of the relationship are respected.

One important restriction is that 2025 statistics classifications cannot automatically be assigned to earlier years.

---

## 7. Actual, Estimated, and Calculated Statistics

GDOT documents three distinct statistics types in the TADA reference guide, page 10.

### Actual

AADT based on traffic data collected during the current reporting year.

An Actual classification indicates that current-year observations contributed to the reported AADT.

It does not necessarily mean that the published AADT is an unadjusted raw count.

### Estimated

AADT based on traffic data collected during the previous reporting year and adjusted using a growth factor.

This allows GDOT to report traffic volumes for locations that were not directly counted during the current year.

### Calculated

AADT derived using data collected along the same corridor or route.

The monitoring guide describes a relevant method called the **Step-Down Method**, used for estimating traffic on interstates and freeways.

The method uses mainline control points and ramp traffic volumes to calculate traffic on roadway segments.

### Analytical significance

These classifications distinguish different methods of producing AADT values.

They should be retained during subsequent analysis.

For example, a year-to-year change involving an Estimated record may partly reflect GDOT's growth-factor methodology rather than a new traffic observation at that location.

Similarly, a Calculated record may depend on measurements taken elsewhere along the corridor.

---

## 8. Reporting Periods and Traffic Collection Practices

### 8.1 Reporting year

The TADA guide defines the traffic reporting year as:

**November 1 through October 31 of the following year.**

This is important because GDOT's traffic year does not align with the calendar year.

The workbook's Year field should therefore not automatically be interpreted as January 1 through December 31.

The supplied documentation does not explicitly identify which date is used to label a reporting year that crosses two calendar years. That convention should be confirmed before assigning exact start and end dates to historical observations.

### 8.2 Continuous monitoring

GDOT's monitoring guide describes approximately 330 operational permanent Continuous Count Stations as of November 2025.

These stations collect traffic data continuously, subject to maintenance interruptions.

Continuous monitoring provides observations across different days, seasons, and traffic conditions.

### 8.3 Short-term monitoring

GDOT describes a statewide program involving approximately 27,000 short-term traffic counting locations.

The program generally operates on a three-year cycle, with approximately 9,000 sites counted annually.

Typical monitoring periods are 48 hours, commonly collected Tuesday through Thursday.

This distinction is important.

A short-term AADT value is not simply a full year's directly observed average.

GDOT applies adjustment methods to represent annual conditions.

### 8.4 Traffic adjustment factors

The monitoring guide identifies several adjustments:

| Factor | Purpose |
|---|---|
| Daily | Accounts for differences among days of the week |
| Monthly | Accounts for seasonal traffic patterns |
| Axle | Adjusts portable counts for vehicle axle configurations |
| Growth | Estimates traffic where current-year observations are unavailable |

GDOT recalculates adjustment factors as part of its annual processing program.

These methodological differences should be considered when comparing traffic volumes across years.

---

## 9. Historical Comparison Considerations

Several documented practices may affect future trend analysis.

### A. Traffic collection cycles

Not every station is directly measured annually.

Some historical AADT values may be estimates rather than current-year observations.

### B. Adjustment factors

Daily, monthly, axle, and growth factors may differ between reporting periods.

### C. Roadway changes

Construction, new intersections, roadway extensions, and changes in surrounding development can affect traffic patterns.

### D. Station continuity

Station identifiers and traffic count segments should be evaluated for changes over time.

### E. Rounding rules

The supplied GDOT rounding document identifies different rules for earlier and later reporting periods.

For 2015 through the current End of Year Process, the documented rules include:

| Traffic value | Rounding |
|---|---|
| 1–9 | To 10 |
| 10–999 | Nearest 10 |
| 1,000–9,999 | Nearest 100 |
| 10,000–99,999 | Nearest 500 |
| 100,000+ | Nearest 1,000 |

These differ from the rules documented for 2013–2014.

**Important:** The historical workbook's displayed values should not automatically be assumed to follow the published end-of-year rounding table. Some observed values warrant confirmation of whether the export contains rounded or differently processed figures.

Rounding may also obscure small changes in traffic volumes.

---

## 10. Initial Coverage and Structural Observations

The review establishes several useful facts before statistical analysis begins.

### Observation 1: The datasets have different reporting structures

The historical workbook contains multiple years in separate columns.

The annualized workbook contains one reporting year with additional statistical fields.

### Observation 2: The historical dataset contains additional stations

There are 1,746 unique Station IDs in the historical workbook that are absent from the 2025 annualized workbook.

This difference is consistent with the historical file containing stations without populated 2025 AADT, but the reasons for their absence have not been established individually.

### Observation 3: Historical truck data is less complete

Truck percentage fields have substantial missing coverage.

This may affect the number of stations available for future truck-traffic comparisons.

### Observation 4: The annualized workbook contains methodological information

Statistics type and station type provide important context for interpreting 2025 measurements.

### Observation 5: The initial matching results are favorable

The shared 2025 AADT and geographic fields agree across matching Station IDs.

However, the historical workbook's duplicate identifiers mean that a simple one-to-one merge cannot be assumed safe.

---

## 11. Unresolved Questions and Limitations

The following issues should be addressed before undertaking extensive analysis.

| Priority | Issue | Why it matters |
|---|---|---|
| High | Duplicate Station IDs in historical workbook | Prevents treating Station ID as a unique primary key |
| High | Historical statistics types unavailable | Actual and Estimated values cannot be distinguished across 2015–2024 |
| High | Station and segment continuity | Historical comparisons may involve changing roadway configurations |
| High | Missing truck percentages | Limits truck-traffic comparisons |
| High | 2025-only station coverage differences | Some historical stations have no annualized counterpart |
| Medium | Meaning of missing values | Blank fields should not be interpreted as zero |
| Medium | Percentage storage conventions | Prevents incorrect percentage transformations |
| Medium | Rounding practices | May influence comparisons of published values |
| Medium | Functional Class changes | Current classifications may not describe historical conditions |
| Medium | Future AADT methodology | The exact forecasting assumptions are not provided |
| Medium | Reporting-year labeling | Exact date boundaries associated with year labels need confirmation |

### Additional definitions requiring confirmation

The supplied documents do not conclusively establish:

1. Whether duplicate historical Station IDs represent separate records, export duplication, or another data structure.
2. Whether the historical truck percentages are directly comparable with values derived from the annualized truck AADT fields.
3. Whether the workbook's current geographic coordinates represent station locations throughout the entire historical period.
4. Whether a missing historical truck percentage means no classification data was collected, the result was unavailable, or the value was excluded.
5. The precise unit and display convention used for the peak truck percentage fields.
6. Whether the 20-year Future AADT projection is anchored to the Year field or another forecasting reference date.

These should remain explicitly unresolved rather than being filled through assumptions.

---

## 12. Recommended Data Structure for Subsequent Analysis

For later analysis, I recommend preparing a normalized dataset.

### Suggested record structure

| Field | Purpose |
|---|---|
| Station ID | Monitoring location identifier |
| County FIPS | County selection |
| Reporting Year | Historical comparison period |
| AADT | Annual traffic volume |
| Truck Percentage | Truck share of traffic |
| Functional Class | Road classification |
| Latitude | Geographic reference |
| Longitude | Geographic reference |
| Statistics Type | Actual, Estimated, or Calculated |
| Station Type | Short Term or CCS |
| Data Source | Original workbook |
| Validation Status | Indicates unresolved or reviewed records |

The historical AADT and truck percentage columns could be transformed from wide format into station-year records.

The annualized workbook could then supplement the corresponding 2025 records.

**However, duplicate identifiers should be investigated before constructing the final joined dataset.**

No records should be removed merely because their Station IDs repeat.

---

## 13. Source Documentation

The assessment uses the five supplied files.

### Data sources

1. [aadt_and_truckpct_2025 1](https://onedrive.live.com/personal/e6ac8fd3935b638a/_layouts/15/doc.aspx?resid=3d134221-4d08-4e04-90cd-382767e676c0&cid=e6ac8fd3935b638a) — Historical AADT and truck percentage data.
2. [annualized_statistics_2025 1](https://onedrive.live.com/personal/e6ac8fd3935b638a/_layouts/15/doc.aspx?resid=f35363cd-ade7-4c4f-9924-f2932c1f78f3&cid=e6ac8fd3935b638a) — Detailed 2025 annualized traffic statistics.

### Reference documentation

3. [2025_Georgia_Traffic_Monitoring_Program 1](https://onedrive.live.com?cid=e6ac8fd3935b638a&id=E6AC8FD3935B638A!s2033345ab5684129bebef109dd70a7f5) — Primary reference for GDOT traffic collection, processing, quality control, adjustment factors, and county identification.
4. [Doc_TrafficRoundingRules 1](https://onedrive.live.com?cid=e6ac8fd3935b638a&id=E6AC8FD3935B638A!sf734ecfb29b440cd8ac26ba51b2fe10c) — Reference for published traffic data rounding rules.
5. [TrafficCountsApp-Cheatsheet 1](https://onedrive.live.com?cid=e6ac8fd3935b638a&id=E6AC8FD3935B638A!sb300bcc2dd7b4fc9b180c25445680eb1) — Primary reference for annualized statistics field definitions and report interpretation.

The monitoring guide is also available from the [official GDOT website](https://www.dot.ga.gov/DriveSmart/Data/Documents/Guides/2025_Georgia_Traffic_Monitoring_Program.pdf).

---

## Final Assessment

**The supplied datasets provide a suitable foundation for a historical traffic analysis of Cobb, Fulton, and Gwinnett counties, subject to several important data-quality and methodological limitations.**

The initial review establishes that:

1. Both workbooks have identifiable structures and documented core fields.
2. County records can be selected using Station ID prefixes `067-`, `121-`, and `135-`.
3. The 2025 annualized records are represented within the historical workbook.
4. The workbooks provide complementary historical and methodological information.
5. Station ID is unique within the annualized extract but not within the historical extract.
6. GDOT's Actual, Estimated, and Calculated classifications must be distinguished.
7. Historical comparisons will require careful treatment of missing values, collection cycles, roadway changes, and rounding.

### Recommended next phase

**Data preparation and quality assessment should precede statistical analysis.**

That phase should focus on:

- Investigating duplicate Station IDs.
- Establishing a reliable station-year structure.
- Documenting missing-value patterns.
- Preserving statistics classifications where available.
- Confirming the meaning and comparability of truck percentage measurements.
- Establishing rules for comparing stations across historical reporting periods.

This approach will help ensure that subsequent findings reflect meaningful traffic patterns rather than differences in data coverage, collection practices, or reporting methodology.