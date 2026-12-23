# Structured Stage 05 — Evidence-Based Insight Synthesis

## Simulated GDOT Traffic Data Assessment

**Cobb, Fulton, and Gwinnett Counties | 2015–2025**

**Assessment status:** Final report  
**Evidence basis:** Original GDOT workbooks, supplied reference documentation, and independently verified findings from Stages 1–4.

> **Important:** This is a simulated analytical assessment conducted for research and evaluation purposes. It is not an official Georgia Department of Transportation (GDOT) evaluation, audit, or determination of data quality. Potential anomalies identified in the supplied extracts should not be interpreted as confirmed GDOT processing failures.

---

# 1. Executive Summary

This assessment examined historical traffic data for Cobb, Fulton, and Gwinnett counties using two GDOT Excel workbooks and three supporting reference documents.

The analysis addressed dataset structure, record completeness, station identification, historical Annual Average Daily Traffic (AADT), roadway functional classifications, truck-related measurements, and GDOT's documented traffic monitoring practices.

An independent verification stage reproduced the principal numerical findings and clarified several analytical limitations.

## Principal Findings

**1. The workbooks provide complementary information and demonstrate strong agreement across shared 2025 fields.**

The historical workbook contains 3,209 records for the selected counties, representing 3,197 distinct Station IDs.

The annualized workbook contains 2,985 records.

All 2,985 annualized Station IDs appear in the historical workbook. The independent review found matching 2025 AADT, functional classification, and geographic coordinates for every annualized record under the defined matching test.

**2. Historical AADT coverage is substantially more complete than truck-percentage coverage.**

Historical AADT missingness ranges from 6.08% to 7.85% across 2015–2025.

Truck-percentage missingness is considerably higher, reaching 90.09% in 2017.

This difference affects the reliability and comparability of traffic-volume and truck-related analyses.

**3. Fulton has the highest overall mean AADT, but county comparisons vary by roadway classification.**

In 2025:

- Fulton: mean AADT of 22,309.
- Cobb: mean AADT of 18,412.
- Gwinnett: mean AADT of 17,663.

However, Gwinnett has the highest mean among sampled urban principal arterials classified as "Other."

This demonstrates the importance of comparing equivalent roadway classifications rather than relying exclusively on overall averages.

**4. Matched-station comparisons show modest increases in reported AADT between 2015 and 2025.**

The independently verified changes in mean AADT are:

- Cobb: +0.93%.
- Fulton: +5.90%.
- Gwinnett: +4.89%.

These changes describe reported AADT at matched Station IDs. They do not establish continuous traffic growth or unchanged roadway conditions.

**5. Most 2025 records are Estimated rather than Actual.**

Across the three counties:

- 1,125 records are Actual.
- 1,755 are Estimated.
- 105 are Calculated.

GDOT's collection schedule and estimation practices are therefore important considerations when interpreting historical patterns.

**6. Truck-related measurements demonstrate strong agreement where direct reconciliation is possible.**

For 1,373 eligible records, independently calculated 2025 truck percentages agreed with the historical percentages within 0.1 percentage points.

This supports the consistency of those measurements for the tested records, although substantial missingness remains.

## Overall Assessment

**The datasets are suitable for descriptive historical traffic analysis and carefully controlled county comparisons.**

They are less suitable for unrestricted longitudinal comparisons, comprehensive freight analysis, or causal conclusions without additional validation.

---

# 2. Dataset Overview and Reconciliation

## 2.1 Source Datasets

The assessment used two statewide traffic data extracts.

| Attribute | Historical AADT workbook | Annualized Statistics workbook |
|---|---|---|
| Reporting coverage | 2015–2025 | 2025 |
| Statewide records | 27,580 | 25,790 |
| Columns | 26 | 15 |
| Primary information | Historical AADT and truck percentages | Detailed annual traffic statistics |
| Station identifier | Station ID | Station ID |
| Statistics type | Not included | Included |
| Truck AADT | Not included | Included |
| Engineering factors | Not included | Included |

The historical workbook provides the time-series information needed for longitudinal comparisons.

The annualized workbook provides additional information about the reporting method and traffic characteristics of 2025 observations.

These functions are complementary rather than interchangeable.

## 2.2 County Selection

GDOT identifies counties through three-digit Federal Information Processing Standards (FIPS) codes.

The selected counties were identified using:

| County | Code | Station ID prefix |
|---|---:|---|
| Cobb | 067 | `067-` |
| Fulton | 121 | `121-` |
| Gwinnett | 135 | `135-` |

These codes are documented in Appendix A of the [GDOT Traffic Monitoring Guide](https://www.dot.ga.gov/DriveSmart/Data/Documents/TrafficCounts/TrafficCountsApp-Cheatsheet.pdf).

## 2.3 Record Inventory

| County | Historical rows | Unique historical IDs | 2025 annualized records |
|---|---:|---:|---:|
| Cobb | 830 | 827 | 735 |
| Fulton | 1,599 | 1,593 | 1,529 |
| Gwinnett | 780 | 777 | 721 |
| **Total** | **3,209** | **3,197** | **2,985** |

These counts were independently reproduced during Stage 4.

## 2.4 Cross-Workbook Reconciliation

The verification established:

| Reconciliation measure | Result |
|---|---:|
| Matching Station IDs | 2,985 |
| Historical-only Station IDs | 212 |
| Annualized-only Station IDs | 0 |
| Shared 2025 AADT records without a matching value | 0 |
| Shared functional classifications without a matching value | 0 |
| Shared coordinate fields without a matching value | 0 |

**Verified observation:** Every annualized Station ID has a corresponding historical record with matching shared 2025 values under the defined matching test.

**Limitation:** Matching was evaluated using the existence of a corresponding value. Duplicate historical identifiers prevent assuming a universally one-to-one relationship.

The 212 historical-only identifiers should be retained until their coverage and reporting status are understood.

---

# 3. Data-Quality Findings

## 3.1 Historical AADT Completeness

The historical workbook contains missing AADT observations in every reporting year.

Across 2015–2025, missingness ranges from:

- **6.08%**, representing 195 missing records in 2021.
- **7.85%**, representing 252 missing records in 2015 and 2022.

The denominator is 3,209 historical rows for each year.

### Finding

**Classification: Confirmed missing information.**

The relatively consistent missingness supports the use of the historical workbook for descriptive analysis.

However, the contributing station population changes between years.

**Analytical implication:** Annual means calculated from all available records are not necessarily comparisons of the same monitoring locations.

## 3.2 Truck-Percentage Completeness

Truck-percentage coverage is substantially less complete.

| Year | Missing truck percentages | Missing percentage |
|---|---:|---:|
| 2015 | 2,115 | 65.91% |
| 2017 | 2,891 | 90.09% |
| 2020 | 2,240 | 69.80% |
| 2025 | 1,824 | 56.84% |

Denominator: 3,209 historical rows.

### Finding

**Classification: Confirmed missing information.**

The 2017 reporting year has particularly limited truck-percentage coverage.

The supplied documentation establishes that vehicle classification information is not available at every monitoring station.

However, the documentation does not establish the specific cause of the 2017 gap.

**Analytical implication:** Historical truck-percentage comparisons require explicit coverage controls.

Missing truck percentages must not be interpreted as zero.

## 3.3 Annualized Statistics Completeness

| Field | Missing records | Missing percentage |
|---|---:|---:|
| Single-Unit Truck AADT | 1,439 | 48.21% |
| Combo-Unit Truck AADT | 1,444 | 48.38% |
| Peak Single-Unit Truck % | 1,489 | 49.88% |
| Peak Combo-Unit Truck % | 1,489 | 49.88% |
| K-Factor | 147 | 4.92% |
| D-Factor | 152 | 5.09% |

Denominator: 2,985 annualized records.

Truck-related fields have substantially more missing information than the engineering-factor fields.

**Analytical implication:** Different analytical questions will have different eligible station populations.

The number of contributing observations should accompany every reported truck-related statistic.

## 3.4 Duplicate Station IDs

The historical workbook contains 12 duplicated Station IDs across the selected counties:

- Cobb: 3.
- Fulton: 6.
- Gwinnett: 3.

The independent review confirmed that duplicate records contain differing values and geographic coordinates.

### Finding

**Classification: Potential anomaly requiring investigation.**

The duplicated identifiers cannot automatically be treated as erroneous records.

GDOT documents that traffic count segments may change as roadway conditions and network configurations evolve.

The specific reasons for these duplicates remain unresolved.

**Analytical implication:** Duplicate records should be retained and separately identified until their relationships are established.

## 3.5 Rounding Conventions

The independently reproduced screening found 1,990 populated 2025 AADT values that do not conform to the rounding increments described in the supplied GDOT rounding document.

### Finding

**Classification: Unresolved reporting-convention difference.**

The screening result is verified.

However, the applicable rounding requirements for these specific exports have not been conclusively established.

**Analytical implication:** Original AADT values should not be modified solely to conform to the published rounding increments.

No GDOT processing failure is established by this finding.

---

# 4. Historical AADT Patterns

## 4.1 Annual Mean AADT

| Year | Cobb | Fulton | Gwinnett |
|---|---:|---:|---:|
| 2015 | 17,232 | 20,999 | 17,762 |
| 2016 | 17,637 | 21,938 | 18,126 |
| 2017 | 18,314 | 22,757 | 19,245 |
| 2018 | 18,088 | 22,735 | 19,247 |
| 2019 | 18,089 | 23,163 | 18,063 |
| 2020 | 16,069 | 20,062 | 16,379 |
| 2021 | 17,136 | 21,471 | 17,028 |
| 2022 | 18,193 | 22,115 | 17,615 |
| 2023 | 18,290 | 22,415 | 17,466 |
| 2024 | 18,410 | 22,390 | 17,580 |
| 2025 | 18,412 | 22,309 | 17,663 |

These figures use all populated historical records for each year.

### Verified Observations

1. Fulton has the highest annual mean AADT throughout the period.
2. All three counties show a notable reduction in reported mean AADT in 2020.
3. Cobb's reported mean recovered to approximately its pre-2020 level.
4. Fulton's 2025 mean remains below its 2019 value.
5. Gwinnett's 2025 mean remains below its 2017–2018 values.

### Interpretation

The results demonstrate changes in reported traffic volumes.

They do not establish the causes of those changes.

The observed patterns may be influenced by actual traffic conditions, changes in reporting populations, and GDOT's documented estimation practices.

## 4.2 Matched-Station Comparisons

To reduce the effect of changing station populations, the analysis compared stations with populated AADT values in both 2015 and 2025.

Duplicated identifiers were excluded.

| Metric | Cobb | Fulton | Gwinnett |
|---|---:|---:|---:|
| Matched stations | 713 | 1,480 | 639 |
| Mean AADT, 2015 | 17,970 | 20,981 | 16,996 |
| Mean AADT, 2025 | 18,137 | 22,218 | 17,827 |
| Percentage change in mean AADT | +0.93% | +5.90% | +4.89% |

### Verified Finding

Reported mean AADT increased modestly among the selected matched stations.

Fulton experienced the largest percentage increase.

The percentage changes above represent the change between the matched populations' mean AADT values at the two endpoints. They are not the average of individual station-level percentage changes.

### Important Qualification

Matching Station IDs does not independently establish unchanged physical station locations or roadway configurations.

Furthermore, the historical workbook does not identify whether each earlier observation was Actual, Estimated, or Calculated.

**Conclusion:** These are valid descriptive comparisons of reported AADT at matched identifiers, subject to unresolved station-continuity and estimation limitations.

---

# 5. County Comparisons by Functional Road Classification

## 5.1 Why Functional Classification Matters

Overall county means combine stations from roadways serving different transportation functions.

GDOT distinguishes interstates, freeways, arterials, collectors, and local roads.

Combining these categories can obscure meaningful differences.

Therefore, the most defensible county comparisons examine equivalent classifications.

## 5.2 Urban Minor Arterials

| County | Stations | Mean AADT | Median AADT |
|---|---:|---:|---:|
| Cobb | 174 | 21,555 | 20,700 |
| Fulton | 363 | 14,127 | 12,600 |
| Gwinnett | 157 | 21,072 | 19,200 |

**Verified observation:** Cobb and Gwinnett have similar mean AADT values within this classification, while Fulton's sampled stations have lower mean and median values.

**Limitation:** These are station-level statistics, not complete measures of traffic across every minor arterial in each county.

## 5.3 Urban Principal Arterials — Other

| County | Stations | Mean AADT | Median AADT |
|---|---:|---:|---:|
| Cobb | 92 | 27,670 | 30,250 |
| Fulton | 130 | 29,583 | 28,500 |
| Gwinnett | 69 | 39,296 | 39,100 |

**Verified observation:** Gwinnett has the highest mean and median AADT among the sampled stations in this classification.

**Interpretation:** Overall county rankings do not necessarily persist within individual functional classifications.

## 5.4 Urban Major Collectors

| County | Stations | Mean AADT | Median AADT |
|---|---:|---:|---:|
| Cobb | 76 | 11,385 | 10,100 |
| Fulton | 241 | 6,330 | 5,380 |
| Gwinnett | 90 | 11,011 | 9,450 |

**Verified observation:** Cobb and Gwinnett have similar mean AADT values among their sampled urban major collectors.

## 5.5 Urban Local Roads

| County | Stations | Mean AADT | Median AADT |
|---|---:|---:|---:|
| Cobb | 261 | 1,859 | 440 |
| Fulton | 302 | 1,326 | 410 |
| Gwinnett | 232 | 2,582 | 550 |

**Verified observation:** Sampled local-road stations have substantially lower AADT values than the arterial categories.

**Limitation:** GDOT uses sampling practices for local roads, so these results should not be interpreted as a complete census of local roadway traffic.

## 5.6 Urban Interstates

| County | Stations | Mean AADT | Median AADT |
|---|---:|---:|---:|
| Cobb | 131 | 44,892 | 12,300 |
| Fulton | 358 | 54,919 | 12,900 |
| Gwinnett | 97 | 40,427 | 11,500 |

**Verified observation:** Interstate AADT distributions are highly variable, with means substantially exceeding medians.

**Analytical implication:** Interstate comparisons should consider station placement, roadway configuration, and GDOT's specialized traffic calculation methods.

The large mean-median differences make reliance on the mean alone inappropriate.

## 5.7 Classification Limitations

Several classifications have insufficient observations for strong comparisons.

For example:

- Cobb has one sampled urban minor collector station.
- Gwinnett has two.
- Fulton has 13.
- Rural classifications are sparsely represented.

These groups should be reported separately and interpreted cautiously.

**Recommendation:** Prioritize classifications with adequate observations in all three counties and avoid combining materially different roadway types merely to increase sample sizes.

**Scope note:** These functional-class comparisons are a 2025 snapshot. They do not establish that station classifications remained unchanged throughout the 2015–2025 period.

---

# 6. Truck-Related Data Observations

## 6.1 Historical Truck Percentages

| County | 2015 mean | 2025 mean | 2015 records | 2025 records |
|---|---:|---:|---:|---:|
| Cobb | 3.9% | 5.0% | 267 | 305 |
| Fulton | 4.5% | 5.1% | 592 | 756 |
| Gwinnett | 4.5% | 5.3% | 235 | 324 |

### Verified Observation

Mean reported truck percentages are higher in 2025 than in 2015 among the available observations.

### Limitation

The contributing populations differ between years.

The figures should not be interpreted as definitive evidence of increased freight demand or changes in roadway conditions.

## 6.2 Annualized Truck AADT

| County | Mean single-unit truck AADT | Contributing records | Mean combo-unit truck AADT | Contributing records |
|---|---:|---:|---:|---:|
| Cobb | 640 | 353 | 366 | 352 |
| Fulton | 524 | 833 | 344 | 831 |
| Gwinnett | 780 | 360 | 558 | 358 |

These values describe reporting stations with populated measurements.

They are not countywide truck totals.

## 6.3 Verified Truck-Percentage Reconciliation

Stage 4 independently compared historical 2025 truck percentages with values derived from annualized truck AADT.

The calculation was:

\[
\text{Truck Percentage} =
\frac{\text{Single-Unit Truck AADT}+\text{Combo-Unit Truck AADT}}
{\text{AADT}}\times100
\]

### Results

- Eligible matched records: **1,373**.
- Records differing by more than 0.1 percentage points: **0**.
- Median absolute difference: **0.025 percentage points**.
- Records where combined truck AADT exceeded total AADT: **0**.

### Conclusion

**The tested 2025 truck-related fields demonstrate strong numerical consistency.**

This is one of the strongest reconciliation findings from the assessment.

However, it applies only to records with the necessary populated values.

It does not resolve historical truck-data missingness.

---

# 7. Analytical Limitations

The following limitations constrain the conclusions supported by the supplied data.

| Limitation | Analytical consequence |
|---|---|
| Duplicate Station IDs | Some historical records cannot be uniquely identified by Station ID alone |
| Changing station populations | Annual averages may reflect different contributing stations |
| Missing historical statistics types | Actual and Estimated historical values cannot be consistently distinguished |
| Station-location continuity | Unchanged roadway configurations cannot be assumed |
| Functional-class continuity | Current classifications may not describe earlier years |
| Truck-data missingness | Truck comparisons have smaller and changing populations |
| Rounding conventions | Applicability to these exports remains unresolved |
| Station sampling | Station averages are not countywide traffic totals |
| Limited causal information | Observed changes cannot be assigned definitive causes |

## Reporting-Period Considerations

GDOT's TADA guide defines the traffic year as November 1 through October 31 of the following year.

Historical comparisons should respect this reporting convention.

The exact labeling of reporting periods should be confirmed before attaching specific calendar-date boundaries to each annual observation.

## Collection Methodology

GDOT documents:

- Continuous monitoring stations.
- Short-term traffic counts.
- Adjustment factors.
- Estimated traffic volumes.
- Specialized calculations for high-volume corridors.

These methods are integral to interpreting the reported AADT values.

They should not be treated as evidence of poor data quality merely because some values are estimated or calculated.

---

# 8. Recommendations and Priorities

Recommendations are prioritized according to analytical value, practical importance, and their ability to reduce uncertainty.

## Priority 1: Establish a Reliable Station-Level Analytical Structure

**Priority: Critical**

### Recommended Actions

1. Preserve original Station IDs and source-row identifiers.
2. Investigate the 12 duplicated Station IDs.
3. Retain distinct records until their relationships are understood.
4. Establish a documented station-year structure.
5. Preserve original values alongside any derived measurements.

### Supporting Evidence

The historical extract contains 3,209 rows but only 3,197 distinct Station IDs.

Duplicate records have differing coordinates and traffic values.

### Expected Benefit

Reduces the risk of incorrect joins, duplicate counting, and misleading longitudinal comparisons.

## Priority 2: Establish Consistent Historical Comparison Populations

**Priority: Critical**

### Recommended Actions

1. Distinguish all-available-record comparisons from matched-station comparisons.
2. Define explicit completeness requirements.
3. Report contributing station counts for every statistic.
4. Investigate station-location and roadway-classification continuity.
5. Document exclusions and their analytical effects.

### Supporting Evidence

The matched-station comparison includes:

- 713 Cobb stations.
- 1,480 Fulton stations.
- 639 Gwinnett stations.

These populations differ from the complete historical and annualized extracts.

### Expected Benefit

Improves the interpretability of historical changes and reduces the influence of changing reporting populations.

## Priority 3: Incorporate Statistics Type into Analytical Reporting

**Priority: High**

### Recommended Actions

1. Preserve Actual, Estimated, and Calculated classifications.
2. Report their distributions by county and functional class.
3. Conduct sensitivity comparisons using available Actual records.
4. Seek historical statistics-type information before making stronger longitudinal claims.

### Supporting Evidence

Of 2,985 annualized records:

- 1,125 are Actual.
- 1,755 are Estimated.
- 105 are Calculated.

### Expected Benefit

Improves transparency about how reported AADT values were produced.

## Priority 4: Standardize Functional-Class Comparisons

**Priority: High**

### Recommended Actions

1. Compare equivalent roadway classifications.
2. Preserve urban and rural distinctions.
3. Report mean, median, standard deviation, and station count.
4. Identify small or uneven sample sizes.
5. Avoid combining interstate, arterial, collector, and local-road observations without a clearly defined analytical purpose.

### Supporting Evidence

In 2025, Fulton's overall mean AADT is highest, while Gwinnett leads within the sampled urban principal arterial "Other" classification.

### Expected Benefit

Produces more meaningful county comparisons and reduces distortions caused by differences in roadway composition.

## Priority 5: Strengthen Truck-Data Coverage Analysis

**Priority: High**

### Recommended Actions

1. Report truck-data missingness by year and county.
2. Investigate the particularly limited 2017 coverage.
3. Perform matched-station historical truck-percentage comparisons.
4. Preserve zero and missing values as distinct categories.
5. Use the verified 2025 truck reconciliation as a consistency reference.

### Supporting Evidence

Historical truck-percentage missingness reaches 90.09% in 2017.

Conversely, 1,373 eligible 2025 records demonstrate strong agreement between historical truck percentages and annualized truck AADT.

### Expected Benefit

Improves confidence in truck-related comparisons while avoiding unsupported conclusions about freight activity.

## Priority 6: Confirm Reporting and Rounding Conventions

**Priority: Medium**

### Recommended Actions

1. Confirm which rounding rules apply to the supplied exports.
2. Preserve original AADT values.
3. Document the distinction between stored values and published rounded values.
4. Avoid automatically correcting nonconforming values.
5. Confirm the reporting-year labeling convention.

### Supporting Evidence

The independent screening identified 1,990 nonconforming 2025 AADT values under the supplied rounding increments.

Their status as reporting errors remains unresolved.

### Expected Benefit

Reduces the risk of introducing artificial differences or modifying valid source values.

## Priority 7: Maintain a Formal Data-Quality Register

**Priority: Medium**

### Recommended Actions

Track each material finding using:

- Finding identifier.
- Affected workbook and field.
- Relevant Station IDs.
- Record count.
- Verification status.
- Data-quality classification.
- Supporting documentation.
- Analytical implications.
- Resolution status.

### Expected Benefit

Creates a repeatable and transparent process for future reviews.

It also distinguishes confirmed missing information from potential anomalies and unresolved methodological questions.

---

# 9. Overall Conclusions

## 9.1 Dataset Suitability

The supplied GDOT workbooks provide a useful foundation for examining reported traffic patterns across Cobb, Fulton, and Gwinnett counties.

Their principal strengths include:

- Eleven years of historical AADT information.
- Documented county identifiers.
- Functional roadway classifications.
- Geographic coordinates.
- Detailed 2025 annualized statistics.
- Strong agreement across shared 2025 fields.
- Independently reproducible descriptive statistics.
- Strong truck-percentage reconciliation for eligible 2025 records.

These characteristics support several analytical objectives.

### Suitability by Objective

| Analytical objective | Assessment |
|---|---|
| Historical AADT description | **Suitable** |
| County station-level comparisons | **Suitable with qualifications** |
| Functional-class comparisons | **Suitable for adequately represented groups** |
| Matched-station historical comparisons | **Conditionally suitable** |
| 2025 statistics-type analysis | **Suitable** |
| Historical Actual-versus-Estimated analysis | **Insufficient information** |
| Truck-related descriptive analysis | **Conditionally suitable** |
| Comprehensive freight-demand analysis | **Not established by these datasets** |
| Countywide traffic totals | **Not directly supported** |
| Causal explanations for traffic changes | **Not supported without additional evidence** |

## 9.2 Most Defensible Analytical Conclusions

The independent verification supports the following conclusions.

**First, the workbooks are structurally compatible for controlled 2025 comparisons.**

All 2,985 annualized Station IDs have corresponding historical records, and the examined shared values agree under the defined matching test.

**Second, reported AADT differs substantially among stations and roadway classifications.**

Fulton has the highest overall mean AADT, but county rankings vary within equivalent roadway classifications.

**Third, reported mean AADT increased modestly between 2015 and 2025 among matched identifiers.**

The verified increases range from 0.93% in Cobb to 5.90% in Fulton.

These are descriptive changes, not independently established measures of underlying traffic growth.

**Fourth, GDOT's documented estimation methods are central to interpreting the results.**

Of the selected 2025 records, 1,755 are Estimated.

Historical comparisons must acknowledge that annual reported values do not necessarily represent new direct observations at every station.

**Fifth, truck-related information is internally consistent where complete, but coverage remains limited.**

The verified 2025 reconciliation is encouraging, while substantial historical missingness constrains broader comparisons.

## 9.3 Final Assessment

**Overall suitability: Conditionally suitable for the proposed analytical objectives.**

The supplied datasets are sufficiently complete and internally consistent to support descriptive traffic analysis, selected county comparisons, and controlled historical evaluations.

The independent verification did not identify evidence sufficient to characterize the observed anomalies as confirmed GDOT processing failures.

Nevertheless, the datasets should not be treated as fully reconciled longitudinal records.

The most valuable additional work would be to:

1. Resolve duplicate Station ID relationships.
2. Confirm historical station-location continuity.
3. Obtain historical statistics-type classifications.
4. Establish stable comparison populations.
5. Investigate truck-data coverage and reporting conventions.

Completing these steps would improve the reliability, reproducibility, and interpretability of future analyses.

### Final Conclusion

**The strongest outcome of this simulated assessment is not a single county ranking or traffic-growth figure. It is the establishment of a verified analytical foundation that distinguishes what the data demonstrates from what remains uncertain.**

That distinction is essential to producing responsible, defensible transportation-data analysis.