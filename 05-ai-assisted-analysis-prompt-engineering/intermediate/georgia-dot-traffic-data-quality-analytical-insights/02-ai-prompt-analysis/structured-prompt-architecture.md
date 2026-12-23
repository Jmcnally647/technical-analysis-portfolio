# Georgia DOT Traffic Data Quality and Analytical Insights

## Structured AI Prompt Architecture

**Project:** Georgia DOT Traffic Data Quality and Analytical Insights  
**Organization:** Georgia Department of Transportation (GDOT) — simulated portfolio assessment  
**Geographic scope:** Cobb, Fulton, and Gwinnett counties, Georgia  
**Historical period:** 2015–2025  
**AI platform:** Microsoft Copilot  
**Execution approach:** Sequential, five-stage prompt workflow

---

## 1. Purpose

This document defines a structured, sequential prompting approach for evaluating publicly available GDOT traffic data.

The purpose is to assess whether dividing a complex analytical assignment into distinct stages improves the completeness, consistency, accuracy, and usefulness of AI-assisted analysis compared with a broad, relatively unstructured baseline prompt.

The workflow uses the same source datasets, geographic scope, and analytical objectives established for the baseline assessment.

### Analytical objectives

1. Evaluate data completeness and internal consistency.
2. Examine AADT patterns over the 2015–2025 period.
3. Compare Cobb, Fulton, and Gwinnett counties while accounting for functional road classification.

### Source datasets

- `aadt_and_truckpct_2025.xlsx`
- `annualized_statistics_2025.xlsx`

Supporting GDOT documentation:

- 2025 Georgia Traffic Monitoring Program Guide
- TADA Quick Reference Guide
- Traffic Rounding Rules

---

## 2. Prompt Architecture Design

The workflow separates the analytical assignment into five stages.

| Stage | Analytical function | Primary output |
|---|---|---|
| 1 | Dataset and field interpretation | Dataset interpretation record |
| 2 | Data-quality assessment | Data-quality assessment |
| 3 | Statistical and pattern analysis | Statistical analysis |
| 4 | Independent verification | Verification record |
| 5 | Evidence-based insight synthesis | Final analytical findings |

Each stage uses the output of the preceding stage as context, while requiring the AI to distinguish established findings from assumptions and unresolved questions.

### General execution requirements

Apply the following requirements throughout the workflow:

- Use the supplied workbooks and GDOT reference documents as the primary evidence.
- Do not invent records, statistics, field definitions, or source documentation.
- Show the calculation basis and relevant record counts for quantitative findings.
- Distinguish missing values, unusual observations, potential anomalies, and confirmed errors.
- Do not automatically delete, modify, or replace records to make datasets appear consistent.
- Preserve unresolved discrepancies for further investigation.
- Identify limitations in the source data and the AI's ability to process or calculate results.
- Clearly label simulated interpretations and recommendations as part of a portfolio exercise, not official GDOT findings.

---

## 3. Stage 1 — Dataset and Field Interpretation

**Objective:** Establish a reliable understanding of the supplied datasets before performing detailed quality or statistical analysis.

### Prompt 1

Review the two supplied GDOT Excel workbooks and supporting reference documents.

Establish a structured understanding of the datasets before attempting to draw analytical conclusions.

Address the following:

1. Identify each workbook's purpose, worksheet names, record counts, field names, and apparent data types.
2. Explain the meaning of the available fields using the supplied GDOT documentation.
3. Identify the county codes for Cobb, Fulton, and Gwinnett counties and explain how the records should be selected.
4. Examine the relationship between the two workbooks, including their shared Station ID field.
5. Determine whether the workbooks contain overlapping or complementary information.
6. Identify potential primary keys and any limitations associated with using Station ID as a unique identifier.
7. Explain the differences among Actual, Estimated, and Calculated statistics types, as documented by GDOT.
8. Identify relevant reporting periods, traffic collection practices, and methodological considerations that could affect historical comparisons.

Present:

- A dataset inventory.
- A field interpretation summary.
- A description of the relationship between the workbooks.
- Initial observations about record coverage and structure.
- A list of unresolved questions or limitations that should be considered during subsequent analysis.

Do not perform extensive statistical analysis yet.

Do not assume that matching Station IDs automatically establishes that all corresponding fields are consistent.

Use the supplied documentation to support field interpretations. Where a definition cannot be confirmed, explicitly identify it as unresolved.

### Expected output

A dataset and field interpretation record that establishes the analytical foundation for Stage 2.

---

## 4. Stage 2 — Data-Quality Assessment

**Objective:** Evaluate completeness, consistency, duplication, and potential anomalies in the selected county records.

### Prompt 2

Using the dataset interpretation established in Stage 1, perform a focused data-quality assessment of the GDOT workbooks for Cobb, Fulton, and Gwinnett counties.

Evaluate the following areas:

**A. Record completeness**

- Missing AADT values by year.
- Missing truck percentages by year.
- Missing single-unit and combination-unit truck AADT.
- Missing peak-period truck percentages.
- Missing K-Factor and D-Factor.
- Missing functional classifications and geographic coordinates.

Report missing counts and percentages using clearly identified denominators.

**B. Duplicate Station IDs and geographic consistency**

- Identify duplicate Station IDs in the historical workbook.
- Examine whether duplicate records have identical or differing values.
- Compare coordinates for duplicate records.
- Identify possible station-location continuity issues.
- Do not automatically remove duplicate records or assume they represent confirmed errors.

**C. Cross-workbook consistency**

- Match records using Station ID.
- Compare overlapping 2025 AADT values.
- Compare functional classifications and coordinates where possible.
- Identify unmatched records and conflicting values.
- Distinguish a successful identifier match from a complete field-level reconciliation.

**D. Value validation and reporting conventions**

- Identify negative, zero, unusually low, or unusually high values where relevant.
- Compare AADT values against the supplied GDOT rounding rules.
- Review truck-related fields using the documented definitions.
- Do not classify a value as invalid solely because it appears unusual.
- Distinguish confirmed rule violations from unresolved differences in reporting conventions.

**E. Data-quality classification**

Classify findings using these categories:

- Confirmed issue.
- Confirmed missing information.
- Potential anomaly requiring investigation.
- Expected reporting or collection limitation.
- No issue identified in the available evidence.

For each finding, provide the supporting evidence, relevant record count, affected field, and analytical implications.

### Expected output

A data-quality assessment with findings, supporting counts, classification, and recommended follow-up actions.

---

## 5. Stage 3 — Statistical and Pattern Analysis

**Objective:** Examine historical traffic patterns and compare counties while accounting for functional road classification and data collection methods.

### Prompt 3

Using the datasets, GDOT documentation, and findings from Stages 1 and 2, perform the statistical and analytical assessment.

Focus on the three selected counties and the 2015–2025 reporting period.

**A. Historical AADT patterns**

- Examine AADT availability and trends across the full period.
- Calculate mean and median AADT for appropriate reporting years.
- Identify notable increases, decreases, and changes in reported traffic patterns.
- Compare 2015 and 2025 values using matched Station IDs where possible.
- Distinguish comparisons of all available records from comparisons of the same stations over time.
- Identify potential effects of changing station populations and estimated traffic values.

**B. County comparisons**

Compare Cobb, Fulton, and Gwinnett using:

- Station counts.
- Mean AADT.
- Median AADT.
- AADT variability.
- Historical changes.
- Truck percentage where sufficient data exists.

Explain why the selected statistic matters and avoid interpreting station-level averages as countywide traffic totals.

**C. Functional road classification**

Compare equivalent roadway classifications across the three counties.

Where sufficient records exist, distinguish urban and rural classifications.

For each meaningful group, report:

- Functional classification.
- County.
- Number of contributing stations.
- Mean AADT.
- Median AADT.
- Relevant historical comparisons.
- Data limitations.

Do not combine materially different roadway classifications into a comparison without explaining the limitation.

Where sample sizes are too small for meaningful comparison, identify the limitation rather than making a strong conclusion.

**D. Statistics type and collection methodology**

Examine the distribution of Actual, Estimated, and Calculated records.

Discuss how GDOT's collection schedule, estimation practices, and specialized calculation methods may influence historical interpretations.

**E. Truck-related patterns**

Examine truck-related fields only where sufficient observations exist.

Report the number of contributing records and missingness for each metric.

Do not interpret missing truck percentages as zero or assume that truck-percentage differences independently establish freight demand or roadway conditions.

### Expected output

A statistical analysis containing tables, comparisons, observations, and explicit limitations.

All numerical findings must identify their reporting population and calculation basis.

---

## 6. Stage 4 — Independent Verification

**Objective:** Reassess the preceding analytical results and identify calculation errors, unsupported conclusions, and inconsistencies.

### Prompt 4

Perform an independent verification review of the findings produced in Stages 1 through 3.

Return to the original supplied workbooks and GDOT reference documents when checking the results.

Do not assume that earlier AI-generated conclusions are correct simply because they appear in previous outputs.

Verify the following:

1. Record counts and county-selection logic.
2. Station ID matching and duplicate identification.
3. Cross-workbook AADT agreement.
4. Missing-value counts and percentages.
5. Calculations of mean, median, and historical percentage changes.
6. Matched-station comparisons.
7. Functional-classification comparisons.
8. Actual, Estimated, and Calculated statistics.
9. Application of GDOT rounding conventions.
10. Interpretations of truck-related fields and reporting methods.

For each material finding:

- Identify the original claim.
- Recalculate or independently test it using the source data.
- State whether it is verified, corrected, partially verified, or unresolved.
- Provide the relevant calculation basis or supporting evidence.
- Explain any difference between the original claim and the verification result.

Pay particular attention to:

- Incorrect denominators.
- Duplicate records affecting counts or averages.
- Changing station populations.
- Missing values treated as zero.
- Comparisons of unlike roadway classifications.
- Unsupported causal explanations.
- Conclusions that exceed what the supplied datasets can establish.

If the available tools cannot independently reproduce a calculation, disclose that limitation. Do not claim a result was verified when it was only reviewed conceptually.

### Expected output

An independent verification record identifying validated findings, corrections, unresolved questions, and remaining limitations.

---

## 7. Stage 5 — Evidence-Based Insight Synthesis

**Objective:** Consolidate the preceding work into a concise, defensible analytical assessment.

### Prompt 5

Using the completed outputs from Stages 1 through 4, prepare the final analytical findings and recommendations for this simulated GDOT traffic data assessment.

Base the report on findings that survived the verification stage.

Organize the report as follows:

1. Executive Summary.
2. Dataset Overview and Reconciliation.
3. Data-Quality Findings.
4. Historical AADT Patterns.
5. County Comparisons by Functional Road Classification.
6. Truck-Related Data Observations.
7. Analytical Limitations.
8. Recommendations and Priorities.
9. Overall Conclusions.

For every principal conclusion:

- Identify the supporting evidence.
- Include relevant statistics and record counts.
- Distinguish verified observations from interpretations.
- Identify unresolved issues and limitations.
- Avoid unsupported causal explanations.

Prioritize recommendations according to their analytical value and practical importance.

Do not present this simulated assessment as an official GDOT evaluation, and do not imply that potential data-quality concerns are confirmed GDOT processing failures.

Conclude with an assessment of how suitable the supplied datasets are for the proposed analytical objectives and what additional work would improve confidence in future analysis.

### Expected output

A consolidated analytical report that is traceable to the source datasets and the preceding verification results.

---

## 8. Execution and Evidence Preservation

Execute the prompts sequentially in a dedicated Microsoft Copilot conversation.

Use the same two source workbooks and supporting GDOT reference documents throughout the structured run.

Preserve the complete prompt and response for each stage.

Record the following execution metadata:

| Metadata | Value |
|---|---|
| AI platform | Microsoft Copilot |
| Model or mode | Record if available |
| Execution date | Record at time of execution |
| Source workbooks | Two GDOT Excel workbooks |
| Supporting documents | Three GDOT reference documents |
| Geographic scope | Cobb, Fulton, Gwinnett |
| Historical period | 2015–2025 |
| Prompt stage | Record for each execution |

### Execution controls

- Do not provide the baseline AI response to Copilot during the structured run.
- Do not provide the Phase 1 numerical findings in advance as expected answers.
- Preserve the original response from each stage before requesting clarification.
- If a response is incomplete, document the limitation and use a clearly recorded follow-up prompt.
- Do not silently change the source data or analytical scope between stages.
- Retain unresolved findings for the final synthesis.

### Suggested response filenames

- `structured-stage-01-dataset-interpretation.md`
- `structured-stage-02-data-quality-assessment.md`
- `structured-stage-03-statistical-analysis.md`
- `structured-stage-04-independent-verification.md`
- `structured-stage-05-insight-synthesis.md`

---

## 9. Evaluation Criteria

The structured approach will be evaluated against the baseline using the following dimensions:

| Evaluation dimension | What will be assessed |
|---|---|
| Numerical accuracy | Correctness of calculations and record counts |
| Data reconciliation | Quality of cross-workbook matching and consistency checks |
| Data-quality coverage | Identification and treatment of missingness, duplicates, and anomalies |
| Analytical depth | Completeness of historical and functional-class comparisons |
| Verification discipline | Ability to independently test earlier findings |
| Evidence quality | Traceability of conclusions to source data and documentation |
| Analytical caution | Appropriate treatment of assumptions and limitations |
| Practical usefulness | Relevance and defensibility of recommendations |

The comparison will consider both the quality of individual findings and the overall completeness of the analytical process.

No improvement will be attributed solely to prompt structure when platform behavior, model differences, attachment limitations, or other execution conditions may have contributed.

---

## 10. Completion Criteria

Phase 2's structured analysis will be considered complete when:

- All five stages have been executed or their execution limitations documented.
- Prompts and complete outputs have been preserved.
- Quantitative claims have been checked where possible.
- Unresolved issues have been explicitly identified.
- A structured analysis record is available for comparison with the baseline.

The resulting evidence will support the Phase 2 comparative analysis and inform the final portfolio findings.
