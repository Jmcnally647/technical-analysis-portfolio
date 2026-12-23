# Georgia DOT Traffic Data Quality and Analytical Insights

## Data Discovery & Analytical Planning

**Portfolio Section:** 05 — AI-Assisted Analysis & Prompt Engineering  
**Project Level:** Intermediate  
**Scenario Organization:** Georgia Department of Transportation (GDOT)  
**Geographic Scope:** Cobb, Fulton, and Gwinnett Counties, Georgia  
**Analysis Period:** 2015–2025  
**Project Status:** Phase 1 — Data Discovery & Analytical Planning

---

## 1. Project Purpose and Background

This project evaluates the quality, completeness, and analytical usefulness of publicly available Georgia Department of Transportation (GDOT) traffic data.

The project uses a simulated Senior Technical Analyst assignment to examine published traffic information across three populous metro Atlanta counties: Cobb, Fulton, and Gwinnett.

The analysis has two complementary objectives:

- Assess data quality, consistency, completeness, and limitations.
- Demonstrate how structured artificial intelligence (AI) prompt architecture can improve the reliability, traceability, and usefulness of data analysis.

The project is not an official GDOT engagement, an independent audit of GDOT's internal traffic-monitoring processes, or a formal transportation engineering study. Findings and recommendations are limited to the publicly available datasets and supporting documentation reviewed.

## 2. Data Sources and Inventory

### 2.1 Primary datasets

Two GDOT traffic workbooks were selected for analysis.

| Dataset | Records | Purpose |
|---|---:|---|
| `aadt_and_truckpct_2025.xlsx` | 27,580 | Historical Average Annual Daily Traffic (AADT) and truck percentage data covering 2015–2025 |
| `annualized_statistics_2025.xlsx` | 25,790 | Supplemental 2025 traffic statistics, including truck volumes, peak-hour percentages, K-Factor, D-Factor, and station classifications |

The historical workbook contains 26 columns, including Station ID, Functional Class, Latitude, Longitude, and annual AADT and Truck Percentage fields.

The annualized workbook contains 15 columns, including Station ID, AADT, Statistics Type, truck-related measurements, K-Factor, D-Factor, Future AADT, and Station Type.

### 2.2 Supporting documentation

The following GDOT references were reviewed:

- Georgia Traffic Monitoring Guide, Office of Transportation Data, updated November 25, 2025.
- Traffic Analysis & Data Application (TADA) Quick Reference Guide.
- GDOT OTD Traffic Data Rounding Rules.

These references provide context for station identification, traffic collection methods, annualized statistics, quality-control practices, field definitions, and published rounding conventions.

### 2.3 Source locations

- [GDOT Road and Traffic Data](https://www.dot.ga.gov/GDOT/Pages/RoadTrafficData.aspx)
- [GDOT Traffic Analysis & Data Application](https://gdottrafficdata.drakewell.com/publicmultinodemap.asp)
- [GDOT Road and Traffic Data Directory](https://myfiles.dot.ga.gov/OTD/RoadAndTrafficData/)

The source workbooks were retained for analysis. The project repository will reference the public sources rather than require distribution of the complete raw datasets.

## 3. Geographic and Analytical Scope

### 3.1 Selected counties

The analysis focuses on:

| County | GDOT Station ID prefix |
|---|---|
| Cobb | 067 |
| Fulton | 121 |
| Gwinnett | 135 |

The county prefixes are derived from the county portion of GDOT Station IDs, as described in the TADA reference documentation.

### 3.2 Dataset population

The historical workbook contains 3,209 records associated with the three selected counties.

These records represent 3,197 unique Station IDs. Twelve Station IDs occur twice, producing 24 records associated with repeated identifiers.

The annualized workbook contains 2,985 records for the selected counties, each representing a unique Station ID.

The 2,985 records with populated 2025 AADT in the historical workbook reconcile exactly with the 2,985 annualized records. All Station IDs match, and all corresponding 2025 AADT values are identical.

This reconciliation establishes a reliable relationship between the two published datasets for the 2025 station population.

## 4. Preliminary Data Quality Assessment

### 4.1 Station identification and duplicate records

Twelve Station IDs appear twice in the historical workbook.

Each repeated identifier has two records with different geographic coordinates. The distance between paired coordinates ranges from approximately 11 meters to 992 meters.

Each pair contains one record with a populated 2025 AADT value and another without one.

The pattern raises questions about station identity, location changes, and historical continuity. The available workbooks do not establish whether these records represent relocated stations, historical site records, or another GDOT reporting convention.

**Disposition:**

- Preserve all 24 records associated with the repeated identifiers.
- Document the 12 identifiers as unresolved station identity and location exceptions.
- Do not automatically classify either record as erroneous.
- Do not treat repeated identifiers as separate physical stations without further evidence.
- Use same-record matching for historical comparisons rather than relying exclusively on Station ID.

The 2015-versus-2025 comparison will use records containing both endpoint values on the same source row.

### 4.2 Cross-workbook reconciliation

The 2025 AADT values in the historical workbook were compared with the corresponding records in the annualized workbook.

Results:

- 2,985 historical records contained populated 2025 AADT values.
- 2,985 annualized records were identified for the selected counties.
- All Station IDs matched.
- All corresponding AADT values matched exactly.
- No unmatched records were identified.

**Disposition:** Use the historical workbook for multi-year AADT analysis and the annualized workbook for supplemental 2025 traffic characteristics.

### 4.3 Missing data and completeness

Missing values are concentrated in truck-related measurements.

| 2025 field | Missing records | Missing percentage |
|---|---:|---:|
| Truck Percentage | 1,600 | 53.6% |
| Single-Unit Truck AADT | 1,439 | 48.2% |
| Combination-Unit Truck AADT | 1,444 | 48.4% |
| Peak Single-Unit Truck Percentage | 1,489 | 49.9% |
| Peak Combination-Unit Truck Percentage | 1,489 | 49.9% |
| K-Factor | 147 | 4.9% |
| D-Factor | 152 | 5.1% |

GDOT's monitoring guide describes both continuous count stations and short-term portable traffic counts. Short-term sites are collected on a rotating schedule rather than necessarily being measured every year.

Consequently, missing historical values are not automatically evidence of defective records.

**Disposition:**

- Distinguish missing values from recorded zeros.
- Report data completeness alongside analytical results.
- Examine completeness by county and functional road classification.
- Avoid treating truck-related statistics as representative of all stations when coverage is limited.
- Do not impute missing values without a separately justified methodology.

### 4.4 Statistics and station classifications

The selected-county annualized dataset contains the following classifications:

| Classification | Records |
|---|---:|
| Estimated | 1,755 |
| Actual | 1,125 |
| Calculated | 105 |
| **Total** | **2,985** |

Station types:

| Station Type | Records |
|---|---:|
| Short Term | 2,920 |
| Continuous Count Station (CCS) | 65 |
| **Total** | **2,985** |

These classifications will be retained as meaningful analytical attributes.

Actual, Estimated, and Calculated values should not be treated as interchangeable. The available documentation describes estimation and calculation practices, but does not establish that the generic Calculated workbook classification corresponds exclusively to one particular calculation method.

### 4.5 Value and geographic validation

Preliminary checks of the selected-county records found:

- No negative AADT or truck-related numeric values.
- No missing latitude or longitude values.
- No coordinates outside the broad geographic range expected for the selected counties.
- No negative K-Factor or D-Factor values.
- K-Factor values ranging from 0.0602 to 0.5000.
- D-Factor values ranging from 0.5000 to 1.0000.

These checks provide basic consistency evidence, not proof that the original traffic observations or calculations are accurate.

### 4.6 Rounding-rule discrepancy

The supplied GDOT rounding reference specifies the following conventions for 2015 end-of-year periods through the current reporting year:

| Original value range | Published rounding |
|---|---|
| 1–9 | Round to 10 |
| 10–999 | Nearest 10 |
| 1,000–9,999 | Nearest 100 |
| 10,000–99,999 | Nearest 500 |
| 100,000 and above | Nearest 1,000 |

A comparison of selected-county 2025 AADT values against these increments identified differences:

| AADT range | Records examined | Values not divisible by stated increment |
|---|---:|---:|
| 10–999 | 538 | 0 |
| 1,000–9,999 | 1,083 | 988 |
| 10,000–99,999 | 1,242 | 1,002 |
| 100,000 and above | 122 | 0 |

The observed values in the 1,000–9,999 range are generally multiples of 10 rather than 100. Values in the 10,000–99,999 range are generally multiples of 100 rather than 500.

This represents an unresolved discrepancy between the supplied rounding reference and the values in the published workbook.

The available documentation does not conclusively establish whether the rounding reference applies differently to this specific tabular product or whether another reporting convention is involved.

**Disposition:**

- Preserve the published AADT values without modification.
- Document the observed differences.
- Do not classify the discrepancy as a confirmed GDOT data error.
- Identify the applicable reporting convention as an unresolved limitation.

## 5. Analytical Objectives and Questions

The project will address three primary analytical questions.

### Objective 1 — Data Quality and Completeness

**Question:** How complete and internally consistent is the published traffic dataset?

Areas of examination:

- Station identification and repeated identifiers.
- Missing values and field completeness.
- Cross-workbook reconciliation.
- Actual, Estimated, and Calculated classifications.
- Station types and functional classifications.
- Numeric and geographic consistency.
- Published rounding conventions and unresolved discrepancies.

### Objective 2 — Historical Traffic Patterns

**Question:** What do the available 2015–2025 AADT records reveal about traffic-volume patterns across the three counties?

Areas of examination:

- Annual AADT availability and record coverage.
- Overall historical patterns.
- Matched 2015-versus-2025 station comparisons.
- Increases, decreases, and unchanged values.
- Mean and median traffic-volume measures.

Historical comparisons will use matched records with both endpoint values available on the same source row.

### Objective 3 — County Comparisons

**Question:** How does accounting for road classification change the interpretation of county-level differences?

Areas of examination:

- Descriptive comparisons across Cobb, Fulton, and Gwinnett.
- AADT distributions within functional road classifications.
- Differences between overall county summaries and classification-specific summaries.
- Sample sizes and data completeness supporting each comparison.

County comparisons will account for the different distributions of functional road classifications and avoid interpreting overall averages without appropriate context.

## 6. Analytical Assumptions and Exclusions

### 6.1 Assumptions

- GDOT's published datasets are the authoritative source for the traffic values examined.
- Station ID prefixes provide the basis for identifying the selected counties.
- The annualized workbook represents the supplemental 2025 traffic statistics for the corresponding Station IDs.
- Published AADT values are subject to GDOT reporting and rounding conventions.
- Missing values represent unavailable measurements or statistics unless documentation establishes otherwise.
- The three selected counties provide a manageable geographic scope for the simulated analysis.

### 6.2 Exclusions

The project will not:

- Reconstruct original traffic counts from raw vehicle observations.
- Audit GDOT's internal data collection or quality-control systems.
- Infer congestion, road safety, or infrastructure inadequacy from AADT alone.
- Impute missing truck-related measurements.
- Treat repeated Station IDs as independent physical locations without supporting evidence.
- Modify published values to conform to assumed rounding conventions.
- Make official transportation policy or infrastructure recommendations.

## 7. Validation Approach and Evidence Standards

The project will distinguish between three categories of findings:

| Evidence category | Description |
|---|---|
| Confirmed observation | Directly demonstrated through workbook inspection, calculations, or reconciliation |
| Documented interpretation | Supported by GDOT documentation but subject to analytical interpretation |
| Unresolved exception | An observed discrepancy that cannot be conclusively explained with available evidence |

All numerical findings will be independently checked against the source workbooks or reproducible calculations.

AI-generated interpretations will not be accepted as verified results without supporting evidence.

The project will preserve source values, document assumptions, identify limitations, and distinguish observed patterns from inferred explanations.

## 8. Phase 2 Handoff — AI Prompt Architecture and Comparative Analysis

Phase 2 will evaluate whether a structured prompt architecture improves the quality of AI-assisted traffic data analysis compared with a broad, baseline prompt.

Both approaches will use the same datasets, geographic scope, and analytical objectives.

The comparison will examine:

- Accuracy of extracted facts and numerical results.
- Recognition of missing data and duplicate identifiers.
- Interpretation of GDOT field definitions and reporting conventions.
- Identification of unsupported assumptions.
- Evidence traceability and validation discipline.
- Completeness and usefulness of analytical findings.

The structured approach will separate the work into stages:

1. Dataset and field interpretation.
2. Data quality and completeness assessment.
3. Historical and comparative analysis.
4. Independent verification of numerical claims.
5. Evidence-based synthesis and reporting.

The comparison will focus on whether structured prompting improves analytical reliability, consistency, and transparency—not simply the length or presentation quality of AI-generated responses.

## 9. Phase 1 Conclusion

Phase 1 established the dataset inventory, geographic scope, analytical objectives, preliminary data-quality findings, and validation requirements for the project.

The two primary workbooks reconcile exactly for the selected 2025 station population. However, repeated Station IDs with differing coordinates, substantial missingness in truck-related fields, and the unresolved rounding-rule discrepancy require explicit disclosure.

These limitations do not prevent meaningful analysis, provided that the project preserves source values, uses appropriate matched populations, accounts for data completeness, and avoids unsupported interpretations.

**Phase 1 is complete. The project is ready to proceed to Phase 2 — AI Prompt Architecture and Comparative Analysis.**