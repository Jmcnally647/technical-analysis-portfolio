# Georgia DOT Traffic Data Quality and Analytical Insights

**Project 10 | Intermediate | AI-Assisted Analysis & Prompt Engineering**

## Project Overview

This project examines how structured artificial intelligence (AI)-assisted analysis can improve the quality, completeness, traceability, and usefulness of public transportation data assessments.

Using publicly available Georgia Department of Transportation (GDOT) traffic data, the analysis evaluates traffic monitoring records for **Cobb, Fulton, and Gwinnett counties**. It examines data quality, cross-workbook consistency, traffic patterns, functional road classifications, and analytical limitations.

A central component of the project compares two approaches to AI-assisted analysis:

- **Baseline approach:** A single broad prompt asking an AI assistant to perform an integrated traffic-data assessment.
- **Structured approach:** A five-stage analytical workflow that separates dataset interpretation, data-quality assessment, statistical analysis, independent verification, and evidence-based synthesis.

Both approaches used the same AI platform and source materials. Their outputs were reviewed and compared to evaluate differences in analytical coverage, evidence quality, transparency, and practical usefulness.

The project demonstrates how AI can support technical analysis while preserving human responsibility for validation, interpretation, and conclusions.

## Project Objectives

- Examine public traffic datasets and supporting GDOT documentation.
- Identify data-quality exceptions, missing values, duplicate identifiers, and potential inconsistencies.
- Reconcile related traffic workbooks and verify selected fields independently.
- Analyze county-level traffic distributions and historical patterns.
- Compare a broad baseline prompt with a structured, multi-stage prompt architecture.
- Evaluate the usefulness and limitations of AI-generated analytical results.
- Develop practical recommendations grounded in documented evidence.

## Key Findings

The structured analysis identified several findings requiring attention or additional context:

| Area | Finding |
|---|---|
| Historical inventory | 3,209 records representing 3,197 unique Station IDs, including 12 duplicate identifiers. |
| Annualized inventory | 2,985 records; all corresponding Station IDs were present in the historical inventory. |
| Cross-workbook reconciliation | All 2,985 matched records agreed on 2025 Annual Average Daily Traffic (AADT), functional classification, latitude, and longitude. |
| Historical-only identifiers | 212 unique historical Station IDs did not appear in the annualized inventory. |
| Missing data | Missing traffic and truck-percentage fields varied substantially by measure and year; missing values were not automatically treated as errors. |
| Duplicate records | The 12 duplicate identifiers had differing attributes and coordinates, making automatic deletion or consolidation inappropriate. |
| Rounding review | A screening exercise identified numerous values that did not conform to the supplied rounding rules; applicability to the exported dataset requires clarification. |
| Traffic patterns | County-level traffic distributions varied, and the 2020 mean AADT was lower than the 2019 mean in all three counties. |
| Independent verification | Selected truck-volume and percentage relationships were checked separately, providing additional confidence in the tested calculations. |

These findings describe the analyzed source materials and the scope of the validation performed. They should not be interpreted as official GDOT findings or confirmation of underlying traffic-measurement accuracy.

## Baseline and Structured Analysis

The project evaluates two distinct approaches to AI-assisted analysis.

<details>
<summary><strong>Baseline approach — single-prompt analysis</strong></summary>

The baseline used one broad prompt to request an integrated assessment of the traffic datasets and supporting documentation.

It provided an initial overview of:

- Dataset composition and county coverage.
- Duplicate identifiers and missing values.
- Historical traffic patterns.
- Functional road classifications.
- Potential relationships between the two workbooks.
- Data limitations and recommended follow-up.

The baseline was useful for rapid discovery and identifying areas for further investigation. However, some observations required additional validation, and its output did not provide the same level of field-level reconciliation and independently reproduced evidence as the structured workflow.

**Artifacts:**
- `02-ai-prompt-analysis/baseline-prompt.md`
- `02-ai-prompt-analysis/baseline-analysis-output.md`

</details>

<details>
<summary><strong>Structured approach — five-stage analytical workflow</strong></summary>

The structured approach divided the assessment into five sequential stages:

1. **Dataset interpretation:** Establish dataset structure, scope, fields, and analytical context.
2. **Data-quality assessment:** Examine completeness, duplicates, missingness, and potential inconsistencies.
3. **Statistical and pattern analysis:** Evaluate county-level distributions, historical patterns, and functional-class differences.
4. **Independent verification:** Reproduce selected calculations and test relationships using separate validation methods.
5. **Evidence-based insight synthesis:** Consolidate verified findings, distinguish unresolved issues, and develop practical recommendations.

This approach improved traceability between source data, analytical steps, validation evidence, and final conclusions.

**Artifacts:**
- `02-ai-prompt-analysis/structured-prompt-architecture.md`
- `02-ai-prompt-analysis/structured-stage-01-dataset-interpretation.md`
- `02-ai-prompt-analysis/structured-stage-02-data-quality-assessment.md`
- `02-ai-prompt-analysis/structured-stage-03-statistical-and-pattern-analysis.md`
- `02-ai-prompt-analysis/structured-stage-04-independent-verification.md`
- `02-ai-prompt-analysis/structured-stage-05-evidence-based-insight-synthesis.md`

</details>

<details>
<summary><strong>Comparative evaluation</strong></summary>

The comparative review examined the outputs from both approaches across analytical coverage, data-quality identification, evidence, verification, transparency, and practical usefulness.

The structured workflow produced more complete and traceable analytical results in this assessment. It also required more deliberate prompting, staged execution, and human review.

The comparison is qualitative. It was not a controlled benchmark, repeated experiment, or statistical evaluation of model performance. The findings support conclusions about the observed outputs—not a universal claim that one prompting approach will always outperform another.

**Artifact:** `02-ai-prompt-analysis/comparative-analysis.md`

</details>

## Final Findings and Recommendations

The final assessment consolidates the validated findings, unresolved questions, analytical risks, and recommended follow-up activities.

The principal recommendations include:

1. Investigate duplicate Station IDs and determine the appropriate treatment using authoritative source records.
2. Clarify the applicability of GDOT rounding rules to the exported datasets.
3. Improve documentation of missing truck-volume and truck-percentage fields.
4. Clarify the relationship, coverage, and intended use of the historical and annualized workbooks.
5. Establish repeatable data-quality and cross-workbook validation checks.
6. Strengthen reporting context by distinguishing measured, calculated, and estimated traffic values and documenting analytical limitations.

Recommendations are proposed analytical and data-governance improvements. They are not assigned GDOT remediation actions or official organizational responsibilities.

**Primary deliverable:** `03-validation-and-findings/final-findings-and-recommendations.md`

## Project Structure

```text
georgia-dot-traffic-data-quality-analytical-insights/
│
├── 01-data-discovery/
│   └── data-discovery-and-analytical-planning.md
│
├── 02-ai-prompt-analysis/
│   ├── baseline-prompt.md
│   ├── baseline-analysis-output.md
│   ├── comparative-analysis.md
│   ├── structured-prompt-architecture.md
│   └── structured-stage-01 through stage-05 deliverables
│
├── 03-validation-and-findings/
│   └── final-findings-and-recommendations.md
│
├── supporting-data/
│   ├── source datasets and documentation
│   ├── stage-02-data-quality-inspection-results.txt
│   ├── stage-03-statistical-results.txt
│   ├── stage-04-independent-verification-results.txt
│   └── stage-04-independent-verification-calculation-script.py
│
└── README.md
```

## Tools and Analytical Methods

The project used:

- Microsoft Copilot for AI-assisted analysis.
- Microsoft Excel workbooks containing traffic-monitoring data.
- Python for independent calculation and verification.
- GDOT technical documentation and traffic-data guidance.
- Structured prompt design and staged analytical workflows.
- Manual review of AI-generated findings and supporting evidence.

The analysis emphasized data profiling, identifier reconciliation, missing-value assessment, statistical comparison, logical consistency checks, and independent calculation.

## Limitations and Responsible Use

Several considerations are important when interpreting the results:

- The traffic data is real public GDOT data; the assessment itself is an independent portfolio exercise.
- The project does not represent an official GDOT engagement, audit, endorsement, or remediation effort.
- The analysis is limited to the supplied datasets, documentation, selected counties, and analytical scope.
- A matched-station analysis does not necessarily represent complete countywide traffic growth.
- Annual Average Daily Traffic does not independently measure congestion, travel time, or roadway performance.
- Missing values do not necessarily indicate errors or zero traffic.
- Agreement between workbooks does not establish the accuracy of the original field measurements.
- The prompt comparison was qualitative and did not include repeated controlled trials or multiple AI platforms.
- AI-generated observations were reviewed, challenged, and selectively verified before inclusion in the final findings.

## Skills Demonstrated

- Senior-level technical and systems analysis.
- Data discovery and quality assessment.
- Analytical planning and requirements interpretation.
- AI-assisted analysis and prompt engineering.
- Structured workflow design.
- Statistical interpretation and comparative analysis.
- Independent verification and evidence evaluation.
- Technical documentation and findings synthesis.
- Risk identification and practical recommendations.
- Human oversight of AI-assisted analytical processes.

## Project Outcome

This project demonstrates a repeatable approach to using AI as an analytical support tool rather than an unquestioned source of conclusions.

The baseline approach provided an efficient starting point for discovery. The structured approach improved analytical depth, traceability, and verification. Together, the two approaches illustrate the value of combining AI-assisted productivity with independent technical judgment.

The broader lesson is that **the quality of AI-assisted analysis depends not only on the prompt, but also on the structure of the workflow, the quality of the evidence, and the rigor of human validation.**

---

*Portfolio project using publicly available Georgia Department of Transportation data. Independent analysis; not affiliated with or endorsed by GDOT.*