# Structured Stage 02 — Data Quality Assessment

## GDOT Traffic Data Quality Assessment

**Assessment scope:** 2015–2025 historical traffic data and 2025 annualized statistics for Cobb, Fulton, and Gwinnett Counties.

**Overall finding:** The workbooks have strong agreement across their shared 2025 fields, but historical completeness, duplicate Station IDs, and unresolved reporting conventions require attention before statistical analysis.

The review identified:

- **12 duplicate Station IDs** in the three-county historical extract.
- **212 historical Station IDs** without a corresponding 2025 annualized record.
- Substantial missing truck-related information.
- No conflicting 2025 AADT, functional classification, or coordinate values in the initial matched-record comparison.
- Numerous AADT values that do not follow the supplied rounding increments. These are reporting-convention differences requiring investigation, not confirmed invalid traffic counts.

---

## 1. Assessment Population

| County | Historical records | Unique historical stations | Annualized 2025 records |
|---|---:|---:|---:|
| Cobb | 830 | 827 | 735 |
| Fulton | 1,599 | 1,593 | 1,529 |
| Gwinnett | 780 | 777 | 721 |
| **Total** | **3,209** | **3,197** | **2,985** |

The county selection used GDOT's documented county prefixes:

- Cobb: `067-`
- Fulton: `121-`
- Gwinnett: `135-`

### Denominator conventions

Unless otherwise indicated:

- Historical missingness percentages use **3,209 historical rows**.
- Annualized missingness percentages use **2,985 annualized rows**.
- Cross-workbook matching uses **distinct Station IDs**.
- Value-validation counts use the number of nonmissing numeric observations.

Duplicate historical rows remain included. They have not been removed or consolidated.

---

## 2. Record Completeness

### 2.1 Historical AADT and Truck Percentage Missingness

| Year | Missing AADT | AADT missing % | Missing Truck % | Truck % missing |
|---|---:|---:|---:|---:|
| 2025 | 224 | 6.98% | 1,824 | 56.84% |
| 2024 | 227 | 7.07% | 2,019 | 62.92% |
| 2023 | 234 | 7.29% | 2,125 | 66.22% |
| 2022 | 252 | 7.85% | 2,149 | 66.97% |
| 2021 | 195 | 6.08% | 2,138 | 66.63% |
| 2020 | 230 | 7.17% | 2,240 | 69.80% |
| 2019 | 241 | 7.51% | 2,335 | 72.76% |
| 2018 | 235 | 7.32% | 2,546 | 79.34% |
| 2017 | 233 | 7.26% | 2,891 | 90.09% |
| 2016 | 251 | 7.82% | 2,028 | 63.20% |
| 2015 | 252 | 7.85% | 2,115 | 65.91% |

**Denominator:** 3,209 historical rows per year.

#### Finding A1: Historical AADT missingness

**Classification:** Confirmed missing information.

AADT missingness ranges from 6.08% to 7.85% across the reporting years.

This indicates that the historical workbook contains relatively consistent annual AADT coverage, although the available stations may differ between years.

**Analytical implication:** Historical comparisons should use clearly defined station populations rather than assuming every station has a complete 11-year series.

#### Finding A2: Historical truck percentage missingness

**Classification:** Confirmed missing information.

Truck percentage coverage is substantially less complete than AADT coverage.

The most pronounced gap occurs in 2017:

**2,891 of 3,209 records, or 90.09%, have no truck percentage.**

This is an important coverage limitation.

GDOT documents that vehicle classification information is not necessarily available at every station.

However, that general limitation does not explain the unusually large 2017 gap.

**Analytical implication:** Truck percentage comparisons should not be treated as representative of the same station population across all years without further coverage analysis.

The 2017 reporting pattern warrants specific investigation.

---

### 2.2 Annualized Statistics Missingness

| Field | Missing records | Missing % |
|---|---:|---:|
| Single-Unit Truck AADT | 1,439 | 48.21% |
| Combo-Unit Truck AADT | 1,444 | 48.38% |
| % Peak SU Trucks | 1,489 | 49.88% |
| % Peak CU Trucks | 1,489 | 49.88% |
| K-Factor | 147 | 4.92% |
| D-Factor | 152 | 5.09% |
| Functional Class | 0 | 0.00% |
| Latitude | 0 | 0.00% |
| Longitude | 0 | 0.00% |

**Denominator:** 2,985 annualized records.

#### Finding A3: Missing truck AADT and peak percentages

**Classification:** Confirmed missing information; possible expected collection limitation.

Approximately half of the annualized records lack truck AADT or peak-period truck percentage information.

GDOT distinguishes between traffic volume collection and vehicle classification collection. Its documentation also explains that not every station has classification data available.

**Analytical implication:** Truck-specific analyses will have a smaller eligible population than general AADT analyses.

The missing records should be examined by station type and statistics type before concluding whether the pattern is expected.

#### Finding A4: Missing K-Factor and D-Factor

**Classification:** Confirmed missing information.

- K-Factor: 147 missing records.
- D-Factor: 152 missing records.

These fields have substantially better coverage than the truck-specific fields.

**Analytical implication:** Engineering-factor analysis may be feasible for most annualized stations, but the missing records should be identified before filtering or aggregation.

#### Finding A5: Geographic completeness

**Classification:** No issue identified in the available evidence.

All annualized records have populated functional classifications and geographic coordinates.

In the historical workbook:

| Field | Missing | Percentage |
|---|---:|---:|
| Functional Class | 76 | 2.37% |
| Latitude | 0 | 0.00% |
| Longitude | 0 | 0.00% |

The historical functional-class blanks are confirmed missing information.

---

## 3. Duplicate Station IDs and Geographic Consistency

### 3.1 Duplicate Inventory

The historical workbook contains **12 duplicate Station IDs** within the selected counties.

| County | Duplicate Station IDs |
|---|---|
| Cobb | `067-2330`, `067-2334`, `067-2429` |
| Fulton | `121-0124`, `121-0456`, `121-0989`, `121-5016`, `121-5108`, `121-5419` |
| Gwinnett | `135-0229`, `135-0245`, `135-6287` |

Each duplicated identifier accounts for two historical rows.

The duplicate records were examined for differences across their fields.

#### Finding B1: Duplicate records contain differing values

**Classification:** Potential anomaly requiring investigation.

The examined duplicate records are not simply identical copies.

Differences include combinations of:

- Latitude
- Longitude
- Historical AADT
- Historical truck percentages
- Missing versus populated measurements

For example, Station ID `067-2330` appears with two coordinate pairs:

| Record | Latitude | Longitude |
|---|---:|---:|
| First | 33.850103 | -84.695758 |
| Second | 33.858920 | -84.697425 |

These are different geographic positions.

Station `135-0229` also has differing coordinates:

| Record | Latitude | Longitude |
|---|---:|---:|
| First | 33.967900 | -84.222200 |
| Second | 33.975778 | -84.218626 |

The differences should not automatically be classified as errors.

Possible explanations include changes in monitoring locations, distinct counting arrangements, or historical station-management practices.

Those explanations remain hypotheses.

#### Finding B2: Geographic continuity cannot be assumed

**Classification:** Potential anomaly requiring investigation.

GDOT documents that traffic count segments may be added, deleted, or adjusted to reflect changes in roadway conditions.

Therefore, duplicate identifiers with different coordinates deserve special attention.

**Analytical implications:**

1. A Station ID may not be sufficient to establish a unique geographic observation.
2. A simple database join could duplicate matched records.
3. Historical traffic measurements should not be combined until the duplicate records are understood.
4. Coordinates should be preserved rather than overwritten.

**Recommended treatment:** Retain both records and assign an internal record identifier until their relationship is established.

---

## 4. Cross-Workbook Consistency

### 4.1 Identifier Matching

| Matching result | Count |
|---|---:|
| Unique historical Station IDs | 3,197 |
| Annualized Station IDs | 2,985 |
| Matching Station IDs | 2,985 |
| Historical-only Station IDs | 212 |
| Annualized-only Station IDs | 0 |

**Classification:** No issue identified in identifier coverage for the annualized dataset.

Every annualized Station ID has a corresponding historical Station ID.

However, 212 unique historical stations have no annualized counterpart.

**Classification of unmatched records:** Expected reporting or collection limitation, with individual causes unresolved.

These records should remain in the historical dataset.

Their absence from the annualized workbook does not establish that they are invalid.

### 4.2 Shared-Field Reconciliation

The following fields were compared for the 2,985 annualized records.

| Field comparison | Records without a matching historical value |
|---|---:|
| Annualized AADT versus AADT_2025 | 0 |
| Functional Class | 0 |
| Latitude | 0 |
| Longitude | 0 |

For duplicate historical IDs, the comparison checked whether at least one historical record contained the corresponding value.

#### Finding C1: Shared 2025 values agree

**Classification:** No issue identified in the available evidence.

The initial comparison found no conflicts in the four examined shared fields.

This supports the conclusion that the workbooks are related extracts of GDOT traffic information.

**Important limitation:** A successful identifier match is not a complete field-level reconciliation.

The comparison does not establish consistency between historical truck percentages and annualized truck AADT measurements.

Nor does it resolve the meaning of duplicate historical records.

---

## 5. Value Validation and Reporting Conventions

### 5.1 Negative and Zero Values

The review examined numeric values in the selected counties.

#### Historical AADT

Across the reporting years:

- No negative AADT values were identified.
- No zero AADT values were identified.
- The minimum populated AADT was 10.
- Annual maximum values ranged from 323,000 to 420,000.

**Classification:** No issue identified in the available evidence.

These findings do not prove every AADT is accurate, but they reveal no negative or zero-volume anomalies.

#### Historical Truck Percentages

No negative or zero truck percentages were identified among populated values.

Observed percentages ranged from 0.2% to 38.3% across the historical reporting years.

**Classification:** No issue identified in basic range checks.

---

### 5.2 Annualized Truck Measurements

| Field | Populated records | Zero values | Minimum | Maximum |
|---|---:|---:|---:|---:|
| Single-Unit Truck AADT | 1,546 | 1 | 0 | 11,344 |
| Combo-Unit Truck AADT | 1,541 | 156 | 0 | 24,069 |
| % Peak SU Trucks | 1,496 | 101 | 0 | 15.798 |
| % Peak CU Trucks | 1,496 | 468 | 0 | 2.339 |

#### Finding D1: Zero truck measurements

**Classification:** Potential anomaly requiring investigation, not a confirmed error.

Zero values occur in several truck-related fields.

They should not automatically be replaced with missing values.

For example, a zero combination-unit truck measurement may represent a valid observation, depending on the station and reporting method.

**Analytical implication:** Zero and missing values must remain distinct.

The zero values should be reviewed alongside station type, statistics type, and available classification data.

---

### 5.3 K-Factor and D-Factor

| Field | Populated records | Minimum | Maximum | Negative values |
|---|---:|---:|---:|---:|
| K-Factor | 2,838 | 0.0602 | 0.5 | 0 |
| D-Factor | 2,833 | 0.5 | 1.0 | 0 |

GDOT defines K-Factor and D-Factor in its monitoring documentation.

#### Finding D2: Factor ranges

**Classification:** No confirmed issue identified.

No negative factors were observed.

However, unusually high K-Factor values and D-Factor values near 1.0 merit contextual review.

These values should be assessed against station characteristics rather than rejected using arbitrary thresholds.

---

### 5.4 AADT Rounding Conventions

The supplied rounding document specifies rounding increments for GDOT's End of Year Process.

For 2015 onward, the published increments include:

- Nearest 10 for values from 10 to 999.
- Nearest 100 for values from 1,000 to 9,999.
- Nearest 500 for values from 10,000 to 99,999.
- Nearest 1,000 for values of 100,000 or greater.

The historical AADT values were tested against these increments.

| Year | Populated AADT | Values not conforming to stated increments |
|---|---:|---:|
| 2015 | 2,957 | 1,915 |
| 2016 | 2,958 | 1,947 |
| 2017 | 2,976 | 1,902 |
| 2018 | 2,974 | 1,926 |
| 2019 | 2,968 | 1,926 |
| 2020 | 2,979 | 1,928 |
| 2021 | 3,014 | 1,959 |
| 2022 | 2,957 | 1,968 |
| 2023 | 2,975 | 1,936 |
| 2024 | 2,982 | 1,956 |
| 2025 | 2,985 | 1,990 |

#### Finding D3: Rounding discrepancies

**Classification:** Potential anomaly requiring investigation.

Many AADT values do not follow the published rounding increments.

For example, a reported AADT of 29,600 does not fall on a 500-vehicle increment.

However, this is **not sufficient evidence to classify the value as invalid**.

The supplied documentation does not conclusively establish whether these particular Excel exports are required to contain the rounded end-of-year presentation values.

The workbooks may use a different export or processing convention.

**Analytical implication:** Do not round or overwrite the original values until the applicable reporting convention is confirmed.

The observed differences should be documented, not silently corrected.

---

## 6. Data-Quality Classification Summary

The following register summarizes the findings using the requested categories.

| ID | Classification | Affected field | Evidence and count | Analytical implication |
|---|---|---|---|---|
| DQ-01 | Confirmed missing information | Historical AADT | 195–252 missing records annually | Historical station populations vary |
| DQ-02 | Confirmed missing information | Historical Truck % | 1,824–2,891 missing annually | Truck trend analysis has limited coverage |
| DQ-03 | Confirmed missing information | Single-Unit Truck AADT | 1,439 missing | Reduced truck-volume coverage |
| DQ-04 | Confirmed missing information | Combo-Unit Truck AADT | 1,444 missing | Reduced truck-volume coverage |
| DQ-05 | Confirmed missing information | Peak truck percentages | 1,489 missing in each field | Peak-period analysis requires filtering |
| DQ-06 | Confirmed missing information | K-Factor | 147 missing | Some stations unavailable for factor analysis |
| DQ-07 | Confirmed missing information | D-Factor | 152 missing | Some stations unavailable for directional analysis |
| DQ-08 | Confirmed missing information | Historical Functional Class | 76 missing | Classification-based analysis requires handling blanks |
| DQ-09 | Potential anomaly requiring investigation | Station ID | 12 duplicated IDs | Join cardinality and record identity require review |
| DQ-10 | Potential anomaly requiring investigation | Coordinates | Duplicate IDs have differing coordinates | Geographic continuity cannot be assumed |
| DQ-11 | Expected reporting or collection limitation | Station coverage | 212 historical-only IDs | Historical and current-year populations differ |
| DQ-12 | No issue identified in available evidence | Shared 2025 AADT | 0 conflicts in 2,985 matched records | Supports limited cross-workbook consistency |
| DQ-13 | No issue identified in available evidence | Shared Functional Class and coordinates | 0 unmatched values in the comparison | Supports consistency of shared current-year attributes |
| DQ-14 | Potential anomaly requiring investigation | AADT rounding | 1,990 nonconforming 2025 values | Export conventions require confirmation |
| DQ-15 | Potential anomaly requiring investigation | Zero truck measurements | 1 SU AADT zero; 156 CU AADT zeros | Zero must remain distinct from missing |
| DQ-16 | No issue identified in available evidence | AADT numeric range | No negative or zero historical AADT values | Basic range checks passed |

**Classification note:** A confirmed issue should be reserved for a demonstrated violation of an applicable data rule. The duplicate identifiers and rounding differences are observable facts, but their status as errors remains unresolved.

---

## 7. Implications for Subsequent Analysis

The assessment suggests five priorities.

### Priority 1: Resolve Duplicate-Record Relationships

The 12 duplicate Station IDs should be reviewed individually.

Determine whether they represent:

- Different physical locations.
- Changes in roadway segmentation.
- Different counting arrangements.
- Duplicate exports.
- Another documented GDOT practice.

Until resolved, they should not be automatically deduplicated.

### Priority 2: Establish Historical Completeness Rules

A station with an incomplete historical record should not automatically be excluded.

Instead, later analyses should distinguish:

- All available observations.
- Stations with complete AADT histories.
- Stations with complete truck percentage histories.
- Stations meeting a specified minimum coverage requirement.

### Priority 3: Investigate Truck Data Availability

The historical truck percentage gaps, especially 2017, deserve additional attention.

A future comparison should examine missingness by:

- County.
- Reporting year.
- Station type, where known.
- Functional classification.

### Priority 4: Confirm Rounding and Percentage Conventions

The original values should be preserved.

Any normalization should occur in separate derived fields after confirming the relevant GDOT definitions.

### Priority 5: Preserve Source and Validation Information

Future working datasets should retain:

- Original Station ID.
- Original workbook.
- Original row identifier.
- Reporting year.
- Original values.
- Missingness indicators.
- Duplicate-record indicators.
- Reconciliation status.
- Data-quality classification.

This would make subsequent analysis more transparent and reproducible.

---

## 8. Assessment Limitations

This review establishes structural and basic value-quality findings, but several questions remain open.

1. **Duplicate station interpretation:** The underlying reasons for the duplicate records have not been confirmed.
2. **Geographic continuity:** Current coordinates do not establish historical location stability.
3. **Truck percentage reconciliation:** A full record-level reconciliation of historical truck percentages against annualized truck AADT values remains outstanding.
4. **Rounding applicability:** The supplied rounding rules have not been confirmed as mandatory for these particular exports.
5. **Unusual-value validation:** The observed numeric ranges were examined, but station-specific traffic plausibility has not been established.
6. **Missingness mechanisms:** Missing values have been counted, but their causes have not been individually determined.

These limitations should remain visible in any subsequent analytical report.

---

## 9. Final Assessment

**The GDOT workbooks are sufficiently structured and consistent to support further analysis, but they are not yet fully reconciled analytical datasets.**

The most important findings are:

- Historical AADT coverage is relatively consistent across 2015–2025.
- Truck percentage coverage is substantially less complete and varies considerably by year.
- Twelve duplicated Station IDs require investigation before constructing a definitive station-level dataset.
- Shared 2025 AADT, functional classification, and coordinate values agree in the initial cross-workbook comparison.
- Rounding discrepancies are widespread but cannot be classified as confirmed errors without establishing the applicable export convention.
- Missing values and unusual numeric values must be treated separately from confirmed data errors.

**Recommended Stage 3 readiness decision: Conditional.**

The datasets can proceed to controlled preparation and exploratory analysis, provided duplicate records are retained, missingness is explicitly tracked, and unresolved reporting conventions are not treated as established facts.

---

## 10. Review and Interpretation Notes

The following qualifications were identified during the portfolio review of this structured-stage output. They clarify interpretation without changing Copilot's reported findings.

- **2025 truck percentage denominators:** The historical workbook reports 1,824 missing values using 3,209 historical rows (56.84%). The annualized 2025 population reports 1,600 missing values using 2,985 records (approximately 53.6%). Both populations contain 1,385 populated 2025 truck percentage values. These percentages describe different record populations and should not be treated as contradictory.
- **Shared-field reconciliation:** The duplicate-ID comparison checked whether at least one historical record contained the corresponding value. This does not prove that all compared attributes occur together on the same historical row or resolve duplicate-record identity.
- **2017 truck percentage coverage:** The unusually high missingness is an observed condition. General GDOT documentation about classification availability does not establish its specific cause.
- **Zero truck measurements:** Zero values should remain distinct from missing values. Their presence alone does not establish a data defect.
- **AADT rounding:** The observed differences from the supplied increments remain unresolved reporting-convention questions. Original source values should be preserved.

**Portfolio interpretation:** This is an AI-generated structured assessment supported by source-data inspection. Its findings are subject to independent verification in subsequent project stages. The work represents a simulated portfolio assignment, not an official GDOT assessment or engagement.