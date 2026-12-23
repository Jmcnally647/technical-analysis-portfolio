# Structured Stage 03 — Statistical and Pattern Analysis

**Project:** Georgia DOT Traffic Data Quality and Analytical Insights  
**Scenario:** Georgia Department of Transportation (GDOT)  
**Geographic Scope:** Cobb, Fulton, and Gwinnett Counties, Georgia  
**Analysis Period:** 2015–2025  
**Datasets:** Historical AADT and Truck Percentages; 2025 Annualized Statistics  
**Analysis Environment:** Microsoft Copilot  
**Assessment Type:** AI-assisted statistical and historical assessment using public GDOT datasets

---

## 1. Executive Summary

The statistical analysis examined historical Annual Average Daily Traffic (AADT) patterns, matched-station changes between 2015 and 2025, county-level differences, functional road classifications, and truck-related measurements across Cobb, Fulton, and Gwinnett counties.

Five important findings emerged:

1. **Fulton has the highest overall mean AADT in 2025, while Cobb has the highest median AADT.** This difference illustrates how high-volume observations can influence countywide station-level averages.
2. **All three counties experienced a notable reduction in reported mean AADT in 2020**, followed by varying degrees of recovery. The available datasets do not establish the cause.
3. **Matched-station comparisons show modest increases between 2015 and 2025**, although the magnitude differs by county.
4. **Functional road classification materially influences AADT distributions.** Comparing counties without accounting for road types can be misleading.
5. **Most 2025 records are classified as Estimated rather than Actual**, making GDOT's collection and estimation practices important to interpretation.

These are station-level descriptive statistics. They are not countywide traffic totals, vehicle miles traveled, or estimates of total travel demand.

## 2. Analytical Scope and Methodology

### 2.1 Geographic and temporal scope

The analysis covered three Georgia counties:

- Cobb County — Station ID prefix `067`
- Fulton County — Station ID prefix `121`
- Gwinnett County — Station ID prefix `135`

The historical analysis covered the available AADT observations from 2015 through 2025. The 2025 annualized workbook supplied additional traffic statistics, including truck-related measurements, functional classification, and statistics type.

GDOT defines its traffic reporting year as November 1 through October 31. Consequently, the year labels should not automatically be interpreted as calendar-year measurements.

### 2.2 Two approaches to historical comparison

Two distinct comparisons were performed.

**All available records:** Each year's statistics use every populated AADT observation for that year, including historical duplicate rows.

**Matched stations:** Only unambiguous Station IDs with both 2015 and 2025 AADT values were included. The 12 duplicated identifiers previously identified in the selected counties were excluded because their record identities remain unresolved.

The matched comparison therefore uses a consistent set of identifiers at the two endpoints, but does not prove that roadway configurations or station locations remained unchanged.

### 2.3 Statistical measures

The analysis used:

- Observation counts
- Arithmetic means
- Medians
- Standard deviations
- Absolute changes in AADT
- Percentage changes
- Counts of stations with increases, decreases, or unchanged values

The mean describes the arithmetic average and is sensitive to high-volume observations. The median identifies the middle observation and is less sensitive to extreme values. Standard deviation describes the spread of observations around the mean.

### 2.4 Data-handling considerations

- Missing values were not treated as zero.
- Original source values were retained.
- Duplicate records were not silently removed from the source datasets.
- Duplicate identifiers were excluded from matched-station analysis where their identity could not be established.
- Calculations used available observations, with counts reported to clarify the population supporting each result.
- Estimated and Calculated values were not assumed to be equivalent to directly measured Actual values.
- No causal explanations were assigned to observed changes without supporting evidence.

## 3. Full-Period AADT Trends (2015–2025)

### 3.1 Annual mean AADT

The following table presents mean AADT using all available observations for each county and reporting year.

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

These statistics use all available observations in each year. The contributing station populations vary by year.

### 3.2 County observations

**Cobb County**

Mean AADT increased from approximately 17,232 in 2015 to 18,412 in 2025. Following a noticeable decline in 2020, reported mean traffic recovered and remained relatively stable from 2023 through 2025.

**Fulton County**

Fulton consistently recorded the highest mean AADT among the three counties.

Its mean increased from approximately 20,999 in 2015 to 23,163 in 2019, fell to 20,062 in 2020, and reached 22,309 in 2025.

**Gwinnett County**

Gwinnett's mean AADT increased through 2018, declined in 2019 and 2020, and subsequently stabilized below its 2017–2018 levels.

The 2025 mean was approximately 17,663.

### 3.3 Interpretation of the 2020 decline

All three counties show a pronounced decline in reported mean AADT in 2020.

This is an observed change in reported traffic conditions. However, the supplied workbooks do not establish how much of the change resulted from actual traffic behavior, estimation methodology, or changes in contributing stations.

The 2020 decline should therefore be described as an **observed change in reported AADT**, not assigned a definitive cause from these datasets alone.

## 4. Paired 2015-versus-2025 Analysis

### 4.1 2025 AADT statistics

The following table provides a county-level snapshot of the 2025 annualized AADT population.

| Statistic | Cobb | Fulton | Gwinnett |
|---|---:|---:|---:|
| Contributing stations | 735 | 1,529 | 721 |
| Mean AADT | 18,412 | 22,309 | 17,663 |
| Median AADT | 9,340 | 8,560 | 9,090 |
| Standard deviation | 33,456 | 47,897 | 32,678 |

### 4.2 Mean and median interpretation

Mean AADT describes the arithmetic average across contributing stations and is sensitive to very high-volume roadways.

Median AADT identifies the middle station-level observation and is less sensitive to extreme values.

Standard deviation describes variability among stations. It is not a measure of traffic volatility over time.

**Key finding:** Fulton has the highest overall mean AADT, but Cobb has the highest median.

This difference indicates that the distribution of station-level traffic volumes matters. Fulton's relatively high mean and standard deviation are consistent with a distribution containing particularly high-volume stations.

The difference should not be interpreted as proof that Fulton has the highest traffic volume on every roadway type.

### 4.3 Matched-station historical comparison

To reduce the influence of changing station populations, the following comparison uses stations with both 2015 and 2025 AADT values.

Duplicate Station IDs were excluded from this paired analysis.

| Metric | Cobb | Fulton | Gwinnett |
|---|---:|---:|---:|
| Matched stations | 713 | 1,480 | 639 |
| Mean AADT, 2015 | 17,970 | 20,981 | 16,996 |
| Mean AADT, 2025 | 18,137 | 22,218 | 17,827 |
| Change in mean AADT | +168 | +1,237 | +831 |
| Percentage change in mean | +0.93% | +5.90% | +4.89% |
| Median station-level change | 0 | +140 | +210 |

These are endpoint comparisons, not compound annual growth rates. They do not establish that traffic increased continuously throughout the intervening years.

**Cobb:** The matched-station mean increased only slightly. The median station-level change was zero, indicating that the distribution of individual changes includes both increases and decreases.

**Fulton:** The matched-station mean increased approximately 5.90%, the largest percentage increase among the three counties.

**Gwinnett:** The matched-station mean increased approximately 4.89%, with a median station-level increase of 210 vehicles per day.

### 4.4 Direction of matched-station changes

| Change | Cobb | Fulton | Gwinnett |
|---|---:|---:|---:|
| Increased | 356 | 859 | 391 |
| Decreased | 337 | 597 | 239 |
| Unchanged | 20 | 24 | 9 |
| **Total** | **713** | **1,480** | **639** |

This provides a useful complement to the mean.

For example, Cobb's relatively small overall change does not mean every station remained stable. There were substantial numbers of stations with increases and decreases.

**Analytical implication:** County-level averages can conceal heterogeneous changes across individual roadways.

## 5. County Comparisons by Functional Classification

GDOT classifies roads according to their transportation function, including interstates, freeways, arterials, collectors, and local roads.

The 2025 annualized workbook contains enough observations to compare several urban classifications across all three counties.

The analysis preserves the workbook's classification distinctions.

### 5.1 Urban minor arterials

| County | Stations | Mean AADT | Median AADT |
|---|---:|---:|---:|
| Cobb | 174 | 21,555 | 20,700 |
| Fulton | 363 | 14,127 | 12,600 |
| Gwinnett | 157 | 21,072 | 19,200 |

Cobb and Gwinnett have similar mean AADT values among their sampled urban minor arterial stations.

Fulton's mean and median are lower.

This is a comparison of stations assigned the same functional classification, making it more directly interpretable than comparing all roadway types together. However, differences in station selection and geographic coverage remain relevant.

### 5.2 Urban principal arterials — Other

| County | Stations | Mean AADT | Median AADT |
|---|---:|---:|---:|
| Cobb | 92 | 27,670 | 30,250 |
| Fulton | 130 | 29,583 | 28,500 |
| Gwinnett | 69 | 39,296 | 39,100 |

Gwinnett has the highest mean and median within this classification.

The result is notable because Gwinnett does not have the highest overall county mean.

This demonstrates why functional-class comparisons are important. A county's overall station-level average can differ substantially from its average within a specific road classification.

### 5.3 Urban major collectors

| County | Stations | Mean AADT | Median AADT |
|---|---:|---:|---:|
| Cobb | 76 | 11,385 | 10,100 |
| Fulton | 241 | 6,330 | 5,380 |
| Gwinnett | 90 | 11,011 | 9,450 |

Cobb and Gwinnett have similar mean AADT values.

Fulton's sampled urban major collectors have lower mean and median values.

This finding should be interpreted within the classification, not generalized to all county roads.

### 5.4 Urban local roads

| County | Stations | Mean AADT | Median AADT |
|---|---:|---:|---:|
| Cobb | 261 | 1,859 | 440 |
| Fulton | 302 | 1,326 | 410 |
| Gwinnett | 232 | 2,582 | 550 |

Local roads have substantially lower mean and median AADT than the arterial categories.

GDOT's monitoring guide explains that local roads are sampled for reporting purposes and are not necessarily counted with the same coverage approach used for other road types.

Therefore, these statistics describe the sampled local-road stations. They should not be interpreted as a complete census of local roadway traffic.

### 5.5 Urban interstates

| County | Stations | Mean AADT | Median AADT |
|---|---:|---:|---:|
| Cobb | 131 | 44,892 | 12,300 |
| Fulton | 358 | 54,919 | 12,900 |
| Gwinnett | 97 | 40,427 | 11,500 |

All three counties show a large difference between interstate mean and median AADT.

The distributions are highly variable. For example, Fulton's interstate mean is approximately 54,919, while its median is 12,900.

The workbook's interstate classification includes stations with very different reported traffic volumes.

Before interpreting these results as mainline interstate traffic characteristics, station locations and roadway configurations should be examined.

This is particularly important because GDOT uses specialized methods for estimating traffic on high-volume interstates and freeways.

### 5.6 Additional classifications and sample-size limitations

**Urban freeways and expressways**

| County | Stations | Mean AADT | Median AADT |
|---|---:|---:|---:|
| Fulton | 108 | 32,134 | 11,550 |
| Gwinnett | 74 | 16,131 | 6,310 |

Cobb has no corresponding records in this 2025 extract. Consequently, a three-county comparison is not available for this classification.

**Urban minor collectors**

| County | Stations | Mean AADT | Median AADT |
|---|---:|---:|---:|
| Cobb | 1 | 5,020 | 5,020 |
| Fulton | 13 | 4,166 | 3,680 |
| Gwinnett | 2 | 4,895 | 4,895 |

These sample sizes are too small or uneven to support strong county comparisons. The values are reported for completeness, not as evidence of systematic county differences.

**Rural classifications**

Rural-classified records appear in the Fulton extract, but individual groups contain only one to five stations.

These are insufficient for meaningful three-county comparisons. Rural and urban classifications should remain separate.

## 6. Statistics Type and Collection Methodology

### 6.1 Distribution of 2025 statistics types

| County | Actual | Estimated | Calculated | Total |
|---|---:|---:|---:|---:|
| Cobb | 238 | 475 | 22 | 735 |
| Fulton | 685 | 771 | 73 | 1,529 |
| Gwinnett | 202 | 509 | 10 | 721 |
| **Total** | **1,125** | **1,755** | **105** | **2,985** |

### 6.2 Percentage distribution

| County | Actual | Estimated | Calculated |
|---|---:|---:|---:|
| Cobb | 32.4% | 64.6% | 3.0% |
| Fulton | 44.8% | 50.4% | 4.8% |
| Gwinnett | 28.0% | 70.6% | 1.4% |

**Gwinnett has the highest proportion of Estimated records**, at approximately 70.6%.

**Fulton has the highest proportion of Actual records**, at approximately 44.8%.

These differences matter when interpreting reported traffic changes.

GDOT's documentation describes:

- **Actual:** Based on data collected during the current reporting year.
- **Estimated:** Based on previous-year data adjusted using a growth factor.
- **Calculated:** Based on traffic data collected along the same corridor or route.

### 6.3 Methodological implications

GDOT's short-term monitoring program operates on a cyclical schedule.

The monitoring guide describes approximately 27,000 traffic counting locations, with approximately 9,000 collected annually under the general three-year cycle.

Consequently, a reported annual AADT does not always represent a new measurement taken at that station during that year.

This creates several limitations:

1. Estimated observations may reflect growth-factor adjustments.
2. Calculated observations may depend on measurements from other locations.
3. Changes in estimation factors can affect reported trends.
4. Actual and Estimated values should not automatically be considered equivalent evidence of direct traffic observations.

**Recommendation:** Future trend analysis should distinguish directly measured records from estimated and calculated records wherever historical statistics-type information is available.

The supplied historical workbook does not contain those classifications for 2015–2024. Therefore, consistent historical comparisons by statistics type cannot be completed with the available extracts.

## 7. Truck-Related Patterns

### 7.1 Historical truck percentages

The historical workbook provides truck percentages, but availability varies considerably.

The following comparison uses selected reporting years.

| County | Year | Contributing records | Mean truck % | Median truck % |
|---|---:|---:|---:|---:|
| Cobb | 2015 | 267 | 3.9% | 3.0% |
| Cobb | 2020 | 219 | 4.6% | 4.0% |
| Cobb | 2025 | 305 | 5.0% | 4.5% |
| Fulton | 2015 | 592 | 4.5% | 3.3% |
| Fulton | 2020 | 527 | 5.0% | 3.7% |
| Fulton | 2025 | 756 | 5.1% | 3.8% |
| Gwinnett | 2015 | 235 | 4.5% | 3.7% |
| Gwinnett | 2020 | 223 | 5.0% | 4.1% |
| Gwinnett | 2025 | 324 | 5.3% | 4.5% |

Mean reported truck percentages are higher in 2025 than in 2015 for all three counties.

However, the number of contributing observations differs substantially across years.

These comparisons should not be interpreted as definitive evidence of increased freight demand. A stronger historical assessment would compare the same stations across years and distinguish changes in classification-data availability.

### 7.2 Annualized truck AADT

| County | Metric | Contributing records | Mean | Median |
|---|---|---:|---:|---:|
| Cobb | Single-Unit Truck AADT | 353 | 640 | 400 |
| Cobb | Combination-Unit Truck AADT | 352 | 366 | 63.5 |
| Fulton | Single-Unit Truck AADT | 833 | 524 | 285 |
| Fulton | Combination-Unit Truck AADT | 831 | 344 | 29 |
| Gwinnett | Single-Unit Truck AADT | 360 | 780 | 482.5 |
| Gwinnett | Combination-Unit Truck AADT | 358 | 558 | 91 |

These statistics describe the stations with populated truck AADT values. They are not countywide truck-volume totals.

The differences between means and medians suggest that truck volumes are unevenly distributed across reporting stations.

### 7.3 Truck-data missingness

| County | Annualized stations | Missing SU Truck AADT | Missing CU Truck AADT |
|---|---:|---:|---:|
| Cobb | 735 | 382 | 383 |
| Fulton | 1,529 | 696 | 698 |
| Gwinnett | 721 | 361 | 363 |

The missing counts are substantial.

The absence of truck measurements should not be interpreted as an absence of trucks.

### 7.4 Peak-period truck percentages

| County | Available SU peak % | Available CU peak % | Missing in each |
|---|---:|---:|---:|
| Cobb | 340 | 340 | 395 |
| Fulton | 807 | 807 | 722 |
| Gwinnett | 349 | 349 | 372 |

These fields have more limited coverage than general AADT.

Their reported values should be interpreted according to GDOT's peak-hour definitions, rather than assumed to represent annual truck percentages. The units and scale of the exported values should be confirmed before further interpretation.

## 8. Notable Patterns and Analytical Observations

### Finding 1: County rankings depend on the statistic

Fulton has the highest overall mean AADT, but the median and functional-class results tell a more nuanced story.

Gwinnett leads within the sampled urban principal arterial — Other category, while Cobb and Gwinnett have similar values among urban minor arterials and major collectors.

**Conclusion:** County comparisons should account for roadway classification and the distribution of station-level observations.

### Finding 2: Historical change is modest among matched stations

Between 2015 and 2025, matched-station mean AADT changed as follows:

- Cobb: +0.93%
- Fulton: +5.90%
- Gwinnett: +4.89%

These changes are more informative than comparing unmatched station populations.

However, they remain descriptive changes in reported AADT, not causal estimates of traffic growth.

### Finding 3: AADT distributions are highly variable

Means substantially exceed medians in several classifications.

High-volume observations can strongly influence averages.

**Conclusion:** Median AADT and measures of dispersion should accompany mean AADT in comparative reporting.

### Finding 4: Estimated observations are central to the dataset

More than half of the selected counties' 2025 annualized records are Estimated.

This is consistent with GDOT's cyclical traffic collection program.

**Conclusion:** Reported traffic patterns reflect a combination of direct observations and GDOT's established estimation methods.

### Finding 5: Truck-related findings require stronger qualifications

Truck percentages and truck AADT are available for fewer stations than general traffic volume.

Historical coverage also varies considerably.

**Conclusion:** Truck-related differences are descriptive findings for reporting stations, not independent evidence of changes in freight activity or roadway conditions.

## 9. Data Limitations and Interpretation Risks

| Limitation | Effect on interpretation |
|---|---|
| Duplicate Station IDs | Prevents assuming a unique historical record for every identifier. |
| Changing station populations | Can influence annual means and medians. |
| Estimated AADT | May reflect adjustment factors rather than current-year observations. |
| Calculated AADT | May depend on corridor-level traffic calculations. |
| Missing historical statistics types | Prevents consistent Actual-versus-Estimated comparisons over time. |
| Incomplete truck data | Reduces comparability across years and counties. |
| Functional-class differences | Can distort overall county comparisons. |
| Station-location continuity | Cannot be fully established from the supplied extracts. |
| Rounding conventions | Require confirmation before precise value reconciliation. |

### 9.1 Recommended analytical controls

Before treating the results as final comparative evidence:

1. Investigate the 12 duplicated Station IDs.
2. Establish a stable matched-station population for each historical comparison.
3. Separate functional road classifications in county-level reporting.
4. Examine the effect of Estimated and Calculated records on 2025 comparisons.
5. Conduct matched-station truck percentage analysis.
6. Confirm whether historical station coordinates and functional classifications remained stable.
7. Confirm the units and scale of peak-period truck percentage fields.

## 10. Review and Interpretation Notes

The following observations were identified during review of the Stage 3 output. They distinguish definite corrections from analytical gaps and items requiring further validation.

### 10.1 Executive summary correction

The original Copilot executive summary stated that Gwinnett had the highest median AADT.

The detailed 2025 statistics show:

- Cobb: 9,340
- Gwinnett: 9,090
- Fulton: 8,560

**Correction:** Cobb has the highest 2025 median AADT. The detailed statistical table was correct; the original executive summary contained a narrative error.

### 10.2 Functional-class trend analysis is incomplete

The analysis provides a useful 2025 comparison of functional classifications across counties.

However, it does not provide a corresponding 2015-versus-2025 comparison within each functional classification.

Consequently, the analysis cannot establish which roadway classifications contributed most to the observed matched-station changes.

This is an analytical coverage gap, not evidence that the reported 2025 comparisons are incorrect.

### 10.3 Matched-station population requires clarification

The supplemental calculation output reports:

- Cobb: 713 matched stations
- Fulton: 1,480 matched stations
- Gwinnett: 639 matched stations

The total is 2,832.

Earlier paired comparisons identified 2,836 observations before the exclusion of unresolved duplicate identifiers. The difference is consistent with excluding four otherwise eligible records associated with duplicated identifiers, but the exact exclusion logic should be explicitly confirmed in independent verification.

### 10.4 Peak-period truck percentage interpretation

The supplemental results report mean values such as 0.5 for Cobb's `% Peak SU Trucks`.

The field's units and scale must be confirmed before interpreting these values as percentages or proportions.

This is particularly important because the source data contains some values greater than 1. The analysis should preserve the original values until the applicable GDOT definitions and export conventions are established.

### 10.5 Historical truck percentage comparisons

The 2015, 2020, and 2025 truck percentage summaries use different contributing station populations.

Although the report acknowledges this limitation, the results should not be treated as a matched-station measure of changing truck activity.

### 10.6 Historical statistics-type limitations

The 2025 workbook identifies Actual, Estimated, and Calculated records. The historical workbook does not provide equivalent classifications for 2015–2024.

The influence of these categories on historical trends cannot therefore be isolated using the available data.

### 10.7 Supporting calculation evidence

The supplemental Stage 3 calculation output contains the underlying annual county statistics, matched-station comparisons, statistics-type counts, functional-class summaries, and truck-related summaries.

It is retained separately as supporting evidence:

`supporting-data/stage-03-statistical-results.txt`

The calculation output should be treated as supporting analytical evidence, not as a replacement for the source workbooks or an independently audited calculation package.

## 11. Overall Analytical Assessment

The strongest supported conclusion is that the three counties have distinct station-level traffic distributions, and those differences become clearer when historical matching and functional roadway classifications are considered.

Fulton has the highest overall mean AADT, but Cobb has the highest overall median. Gwinnett leads in the sampled urban principal arterial — Other classification, while other roadway categories show different county patterns.

All three counties show a notable 2020 decline in reported AADT, followed by differing recovery patterns.

Matched-station comparisons indicate modest increases between 2015 and 2025, although these findings remain subject to GDOT's estimation practices and unresolved station-continuity questions.

Truck-related measurements suggest differences among reporting stations, but missingness and changing observation populations prevent strong conclusions about countywide freight activity.

The analysis provides a useful descriptive foundation for independent verification. It does not establish causal explanations, roadway capacity conditions, congestion, safety outcomes, or infrastructure adequacy.

**Stage 3 status:** Statistical and pattern analysis completed. Findings retained for independent verification in Stage 4.

---

*Portfolio disclosure: This is a simulated technical analysis exercise using publicly available GDOT data. It is not an official GDOT assessment, a commissioned traffic study, or a representation of findings endorsed by GDOT. AI-generated interpretations are subject to independent validation.*