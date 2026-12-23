# Structured Stage 04 — Independent Verification

**Project:** Georgia DOT Traffic Data Quality and Analytical Insights  
**Phase:** Phase 2 — AI Prompt Architecture & Comparative Analysis  
**Stage:** 04 — Independent Verification  
**Geographic Scope:** Cobb, Fulton, and Gwinnett Counties, Georgia  
**Analysis Period:** 2015–2025  
**Execution Platform:** Microsoft Copilot  
**Assessment Status:** Independent numerical verification completed, with methodological qualifications.

---

## 1. Executive Verification Summary

The independent verification stage returned to the two original Georgia Department of Transportation (GDOT) Excel workbooks and recalculated the principal findings from Stages 1–3 rather than relying on the previous analysis scripts or reported results.

**Overall conclusion:** The major numerical findings from Stages 1–3 are reproducible. Several interpretations require qualification, and one previously unresolved truck-data relationship can now be substantially reconciled.

### Verification Summary

| Area | Verification Result |
|---|---|
| Workbook and county record counts | Verified |
| County-selection logic | Verified |
| Duplicate Station IDs | Verified |
| Cross-workbook 2025 AADT agreement | Verified, with qualifications |
| Missing-value counts and percentages | Verified |
| Annual means and medians | Verified |
| Historical percentage changes | Verified |
| Matched-station comparisons | Verified, with qualifications |
| Functional-class comparisons | Verified |
| Statistics-type counts | Verified |
| Rounding discrepancies | Numerically verified; interpretation unresolved |
| Truck-related field reconciliation | Corrected and expanded |
| Causal explanations for traffic changes | Unresolved |

The most significant new finding concerns truck percentages. A direct calculation shows that the historical 2025 truck percentages closely agree with the annualized truck AADT fields wherever all necessary values are available.

## 2. Record Counts and County Selection

### Original Finding

The historical workbook contains 3,209 records for the three selected counties, representing 3,197 unique Station IDs. The annualized workbook contains 2,985 records.

### Independent Verification

The original workbooks were reloaded, and records were selected using the three-digit county prefix followed by a hyphen.

| County | Historical Rows | Unique Historical IDs | Annualized Rows |
|---|---:|---:|---:|
| Cobb | 830 | 827 | 735 |
| Fulton | 1,599 | 1,593 | 1,529 |
| Gwinnett | 780 | 777 | 721 |
| **Total** | **3,209** | **3,197** | **2,985** |

**Status: VERIFIED**

The counts agree with the earlier findings.

County codes also agree with Appendix A of GDOT's *Georgia Traffic Monitoring Guide*:

- Cobb: `067`
- Fulton: `121`
- Gwinnett: `135`

**Qualification:** The historical row count is not equivalent to the number of distinct monitoring stations because duplicate identifiers exist.

## 3. Duplicate Station IDs

### Original Finding

Twelve Station IDs are duplicated in the historical workbook for the three selected counties.

### Independent Verification

The independent review identified the following identifiers.

**Cobb**
- `067-2330`
- `067-2334`
- `067-2429`

**Fulton**
- `121-0124`
- `121-0456`
- `121-0989`
- `121-5016`
- `121-5108`
- `121-5419`

**Gwinnett**
- `135-0229`
- `135-0245`
- `135-6287`

All 12 identifiers appear twice.

The review also confirmed that:

- The duplicate records are not identical.
- Their coordinate pairs differ.
- Their traffic fields contain differences.

**Status: VERIFIED**

### Analytical Interpretation

The earlier reports appropriately avoided automatically deleting duplicate records. That approach remains correct.

However, a duplicated Station ID should not be described as a confirmed data error without establishing the intended record structure.

**Final classification:** Potential identity or location-continuity anomaly requiring investigation.

The records should remain preserved in the analytical source data until their intended relationship is established.

## 4. Cross-Workbook Agreement

### Original Finding

All 2,985 annualized Station IDs match historical Station IDs, and the shared 2025 AADT values agree.

### Independent Verification

| Test | Result |
|---|---:|
| Annualized IDs matching historical IDs | 2,985 |
| Annualized IDs without historical match | 0 |
| Historical IDs without annualized match | 212 |
| Annualized AADT values with a matching historical value | 2,985 |
| Functional classifications with a matching historical value | 2,985 |
| Latitude values with a matching historical value | 2,985 |
| Longitude values with a matching historical value | 2,985 |

**Status: VERIFIED, WITH QUALIFICATIONS**

The comparison uses an existence test: at least one historical record must agree with the annualized record.

That distinction matters for duplicated identifiers.

### Important Qualification

A successful Station ID match does not establish that every historical record associated with that identifier is equivalent.

Nor does agreement in the four examined fields establish complete agreement across both workbooks.

**Conclusion:** The shared 2025 information is consistent under the specified matching test, but the duplicate-record relationships remain unresolved.

## 5. Missing-Value Counts and Percentages

### Original Finding

Historical truck percentages are substantially less complete than AADT values.

### Independent Verification

The independent calculations reproduced the previously reported missing-value counts.

Selected examples:

| Field | Missing | Denominator | Missing Percentage |
|---|---:|---:|---:|
| AADT 2025 | 224 | 3,209 | 6.98% |
| AADT 2020 | 230 | 3,209 | 7.17% |
| Truck % 2025 | 1,824 | 3,209 | 56.84% |
| Truck % 2017 | 2,891 | 3,209 | 90.09% |
| Historical Functional Class | 76 | 3,209 | 2.37% |
| Single-Unit Truck AADT | 1,439 | 2,985 | 48.21% |
| Combo-Unit Truck AADT | 1,444 | 2,985 | 48.38% |
| K-Factor | 147 | 2,985 | 4.92% |
| D-Factor | 152 | 2,985 | 5.09% |

**Status: VERIFIED**

### Denominator Qualification

These percentages measure missing cells among the selected workbook rows.

They do not represent the percentage of all physical roadway locations lacking measurements.

Because the historical dataset contains duplicate records, a station-level missingness calculation could differ.

### Missing Versus Zero

The independent calculations excluded missing values from numeric averages. Missing values were not converted to zero.

**Status: VERIFIED**

This distinction remains important when interpreting traffic and truck-related measurements.

## 6. Mean, Median, and Historical AADT Calculations

### Original Finding

Fulton has the highest 2025 mean AADT, while Cobb has the highest median.

### Independent Verification

| County | Records | Mean AADT | Median AADT |
|---|---:|---:|---:|
| Cobb | 735 | 18,411.6 | 9,340 |
| Fulton | 1,529 | 22,308.6 | 8,560 |
| Gwinnett | 721 | 17,662.5 | 9,090 |

**Status: VERIFIED**

The independent results reproduce the previously reported rounded values.

### Interpretation

The conclusion that Fulton has the highest mean, while Cobb has the highest median, is supported.

However, these are statistics across reporting stations. They are not countywide traffic totals.

The difference between means and medians also supports reporting both measures rather than relying on averages alone.

## 7. Matched-Station Historical Comparisons

### Original Finding

The matched-station mean AADT increased between 2015 and 2025 by:

- Cobb: 0.93%
- Fulton: 5.90%
- Gwinnett: 4.89%

### Independent Verification

The calculation was repeated using:

- Station IDs appearing exactly once in the historical extract.
- Populated AADT values for both 2015 and 2025.
- The same contributing records at both endpoints.

Percentage change was calculated as:

\[
\frac{\text{Mean AADT}_{2025}-\text{Mean AADT}_{2015}}
{\text{Mean AADT}_{2015}}\times100
\]

| County | Matched Stations | 2015 Mean | 2025 Mean | Percentage Change |
|---|---:|---:|---:|---:|
| Cobb | 713 | 17,969.6 | 18,137.4 | +0.93% |
| Fulton | 1,480 | 20,980.5 | 22,217.8 | +5.90% |
| Gwinnett | 639 | 16,995.5 | 17,826.7 | +4.89% |

**Status: VERIFIED**

The matched-station calculations are reproducible.

### Important Limitation

The comparison establishes consistent identifiers at the two endpoints.

It does not establish that:

- The physical roadway remained unchanged.
- The station's functional classification remained unchanged.
- Both years were directly measured.
- The intervening trend was continuous.

Therefore, the findings support changes in reported AADT for matched identifiers, not definitive estimates of underlying traffic growth.

## 8. Functional Classification Comparisons

### Original Finding

AADT distributions differ substantially by roadway classification.

### Independent Verification

The 2025 annualized workbook was independently grouped by county and exact Functional Class value.

Selected results:

| Classification | County | Stations | Mean AADT | Median AADT |
|---|---|---:|---:|---:|
| Urban Minor Arterial | Cobb | 174 | 21,554.8 | 20,700 |
| Urban Minor Arterial | Fulton | 363 | 14,127.0 | 12,600 |
| Urban Minor Arterial | Gwinnett | 157 | 21,071.5 | 19,200 |
| Urban Major Collector | Cobb | 76 | 11,384.6 | 10,100 |
| Urban Major Collector | Fulton | 241 | 6,330.1 | 5,380 |
| Urban Major Collector | Gwinnett | 90 | 11,011.2 | 9,450 |
| Urban Local | Cobb | 261 | 1,859.0 | 440 |
| Urban Local | Fulton | 302 | 1,325.9 | 410 |
| Urban Local | Gwinnett | 232 | 2,582.1 | 550 |

**Status: VERIFIED**

The results agree with Stage 3.

### Methodological Qualification

Equivalent functional classifications were compared without combining different road categories. That is appropriate.

However, the 2025 classification cannot automatically be assumed to describe a station's classification throughout 2015–2025.

The earlier functional-class analysis is therefore verified as a 2025 cross-sectional comparison, not a fully verified historical classification analysis.

## 9. Actual, Estimated, and Calculated Statistics

### Original Finding

Estimated observations account for most 2025 records across the three counties.

### Independent Verification

| County | Actual | Estimated | Calculated | Total |
|---|---:|---:|---:|---:|
| Cobb | 238 | 475 | 22 | 735 |
| Fulton | 685 | 771 | 73 | 1,529 |
| Gwinnett | 202 | 509 | 10 | 721 |
| **Total** | **1,125** | **1,755** | **105** | **2,985** |

**Status: VERIFIED**

The original statistics-type counts were reproduced.

### Documentation Verification

GDOT's Traffic Analysis & Data Application (TADA) guide distinguishes:

- **Actual:** Observations based on current reporting-year data.
- **Estimated:** AADT based on previous reporting-year data adjusted by growth factors.
- **Calculated:** AADT based on data collected along the same corridor or route.

These interpretations agree with the supplied documentation.

### Limitation

The historical workbook does not contain statistics-type classifications for every historical year.

Consequently, the proportion of Actual, Estimated, and Calculated observations cannot be independently reconstructed for 2015–2024 using these two workbooks alone.

**Historical statistics-type analysis: UNRESOLVED**

## 10. GDOT Rounding Conventions

### Original Finding

Numerous historical AADT values do not conform to the rounding increments documented by GDOT.

### Independent Verification

The supplied rounding increments were independently applied to populated historical AADT values.

Selected results:

| Year | Populated AADT | Nonconforming Values |
|---|---:|---:|
| 2015 | 2,957 | 1,915 |
| 2020 | 2,979 | 1,928 |
| 2025 | 2,985 | 1,990 |

These reproduce the earlier counts.

**Numerical test: VERIFIED**

**Interpretation as a rule violation: UNRESOLVED**

### Why the Distinction Matters

The supplied rounding document specifies increments for GDOT's End of Year Process.

However, the documentation does not conclusively establish that the particular Excel exports must contain values rounded according to those presentation rules.

Additionally, the test uses the displayed value to select the applicable rounding band. Values near a rounding threshold may require examination of the original unrounded value.

Therefore, the counts are valid as rounding-increment screening results, but they should not be described as confirmed data errors.

**The original values should remain unchanged.**

## 11. Truck-Related Fields: New Verification Finding

This area produced the most useful additional result.

### 11.1 Original Finding

Stage 3 reported historical truck percentage averages and annualized truck AADT statistics but left their direct reconciliation unresolved.

### 11.2 Independent Test

GDOT defines truck percentage using Federal Highway Administration (FHWA) vehicle classes 4–13.

The annualized workbook contains:

- Single-Unit Truck AADT, covering classes 4–7.
- Combo-Unit Truck AADT, covering classes 8–13.

The independent calculation was:

\[
\text{Derived Truck \%}=
\frac{\text{Single-Unit Truck AADT}+\text{Combo-Unit Truck AADT}}
{\text{Total AADT}}\times100
\]

The derived percentage was compared with the historical workbook's `Truck%_2025` value.

The test required:

- A unique historical Station ID.
- Populated historical 2025 truck percentage.
- Populated single-unit and combination-unit truck AADT.
- Positive total AADT.

### 11.3 Results

| Test | Result |
|---|---:|
| Eligible matched records | 1,373 |
| Records differing by more than 0.1 percentage points | 0 |
| Median absolute difference | 0.025 percentage points |
| Records where SU + CU AADT exceeded total AADT | 0 |

**Verification conclusion: CORRECTED AND EXPANDED**

### 11.4 Interpretation

The earlier analysis correctly identified truck-field reconciliation as outstanding.

The new calculation demonstrates strong agreement among the relevant 2025 fields for the 1,373 eligible records.

The small differences are consistent with differences in numeric precision or rounding, although their exact cause has not been individually established.

This finding materially strengthens confidence in the internal consistency of the eligible 2025 truck-related records.

### 11.5 Important Limitations

This finding does not prove that:

- Missing truck percentages can be reconstructed reliably in every case.
- Historical truck percentages follow identical conventions in every year.
- Truck measurements are equally representative across stations.
- Truck percentage differences establish changes in freight demand.

The reconciliation applies to the tested 2025 records only.

## 12. Interpretation and Causal Claims

Several conclusions from the earlier stages are numerically supported but require careful wording.

### 12.1 The 2020 AADT Decline

**Original finding:** All three counties experienced a notable reduction in reported mean AADT in 2020.

**Verification:** Supported by the independently reproduced annual means.

**Status: VERIFIED**

However, the datasets do not independently establish the cause.

The change could reflect a combination of observed traffic conditions, estimation methods, and changes in contributing stations.

Any definitive causal explanation would exceed the available evidence.

### 12.2 County Traffic Rankings

**Original finding:** Fulton has the highest mean AADT.

**Verification:** Correct for the reporting stations included in the 2025 extract.

**Status: VERIFIED**

It should not be restated as Fulton having the highest total traffic volume without an appropriate countywide traffic measure.

### 12.3 Historical Growth

**Original finding:** Matched-station mean AADT increased between 2015 and 2025.

**Verification:** Correct.

**Status: VERIFIED, WITH QUALIFICATIONS**

The results represent changes in reported AADT for selected matched identifiers.

They do not establish continuous annual growth or unchanged roadway conditions.

### 12.4 Truck-Related Patterns

**Original finding:** Mean reported truck percentages are higher in 2025 than in 2015.

**Verification:** The descriptive averages are reproducible.

**Status: VERIFIED**

However, contributing station populations differ.

The result does not independently establish increased freight activity.

## 13. Final Verification Register

| Finding | Verification Status | Final Interpretation |
|---|---|---|
| County record counts | Verified | Correct |
| County FIPS selection | Verified | Correct |
| Twelve duplicate IDs | Verified | Correct |
| Duplicate records differ | Verified | Correct |
| All annualized IDs match historical IDs | Verified | Correct |
| Shared 2025 AADT agreement | Verified | Correct under existence matching |
| Historical missingness | Verified | Correct row-based calculations |
| Annualized missingness | Verified | Correct row-based calculations |
| Annual mean and median AADT | Verified | Correct |
| Matched-station percentage changes | Verified | Correct for defined population |
| Functional-class statistics | Verified | Correct for 2025 |
| Statistics-type counts | Verified | Correct |
| Historical statistics types | Unresolved | Not available in historical workbook |
| Rounding discrepancy counts | Verified | Correct screening results |
| Rounding violations | Unresolved | Export convention not established |
| 2025 truck-percentage reconciliation | Corrected and expanded | Strong agreement demonstrated |
| Geographic continuity | Unresolved | Cannot be established from these extracts |
| Causal explanations | Unresolved | Not established by descriptive data |

## 14. Final Independent Assessment

Stages 1–3 are broadly numerically reliable, but their conclusions should remain bounded by the datasets' structure and GDOT's documented methodology.

The independent review confirms the major record counts, missingness measures, county comparisons, matched-station calculations, and functional-class statistics.

It also establishes an important additional finding:

**For 1,373 eligible records, the historical 2025 truck percentages reconcile closely with the annualized single-unit and combination-unit truck AADT values.**

The principal unresolved issues are:

1. The meaning of duplicated Station IDs and differing coordinates.
2. Historical station-location and roadway-classification continuity.
3. The applicability of published rounding rules to these exports.
4. Historical Actual, Estimated, and Calculated classifications.
5. The causes of observed traffic changes.

These limitations do not invalidate the descriptive analysis, but they constrain the conclusions that can responsibly be drawn from it.

## 15. Review and Interpretation Notes

The following points should be retained when using this stage in the overall portfolio project.

### Independent Verification Versus Prior Analysis

Stage 4 reports that the original workbooks were reloaded and the principal calculations independently reproduced. The accompanying Python script provides supporting evidence of the calculation process.

This strengthens confidence in the numerical findings, but it does not establish that every interpretation or assumption in the earlier stages is correct.

### Truck Reconciliation Scope

The 1,373 eligible records represent a subset of the annualized dataset. The test requires unique historical identifiers and complete values for the relevant truck and total AADT fields.

The results support internal consistency for this subset, not universal reconstruction of missing values.

### Duplicate Identifier Treatment

All 12 duplicate Station IDs remain unresolved potential identity or location-continuity anomalies. Their records should be preserved rather than automatically deduplicated.

### Rounding Interpretation

The rounding screening counts are reproducible. However, the applicability of the supplied End of Year Process rounding conventions to the particular Excel exports remains unconfirmed.

### Limits of the Independent Review

The analysis uses the supplied public workbooks and GDOT documentation. It does not include GDOT's raw traffic observations, complete station histories, internal processing records, or direct confirmation from GDOT.

The assessment therefore focuses on reproducibility and internal consistency within the available data.

### Portfolio Context

This is a simulated Senior Technical Analyst portfolio assignment using publicly available GDOT data. It is not an official GDOT assessment, commissioned study, or GDOT-endorsed set of findings.

AI-generated interpretations and calculations were subject to independent review and validation against the original source workbooks.

## 16. Stage 4 Conclusion and Handoff

Stage 4 successfully completed the independent verification objective.

The principal numerical findings from the preceding stages were reproduced, unresolved methodological issues were retained, and the truck-percentage reconciliation added a new, evidence-supported finding.

The project is now positioned to move into its final phase:

**Phase 3 — Validation, Findings & Portfolio Presentation**

The remaining work should focus on consolidating the validated findings, evaluating the baseline and structured prompt approaches, documenting the value and limitations of the prompt architecture, and preparing the final project presentation.