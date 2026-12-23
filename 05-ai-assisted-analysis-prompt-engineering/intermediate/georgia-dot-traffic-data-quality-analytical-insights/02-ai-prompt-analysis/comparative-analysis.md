# Comparative Analysis — Baseline vs. Structured AI Prompting

## GDOT Traffic Data Assessment

**Cobb, Fulton, and Gwinnett Counties | 2015–2025**

**Portfolio Section:** AI-Assisted Analysis & Prompt Engineering  
**Project Level:** Intermediate  
**Evaluation Focus:** Comparative effectiveness of broad versus structured AI prompting  
**AI Platform:** Microsoft Copilot

---

# 1. Executive Summary

This evaluation compares two AI-assisted analytical approaches applied to the same publicly available Georgia Department of Transportation (GDOT) traffic datasets as part of a simulated portfolio assessment.

The objective was to determine whether a structured, sequential prompt architecture could improve analytical completeness, verification, evidence quality, and practical usefulness compared with a single broad analytical prompt.

Both approaches used Microsoft Copilot and the same underlying traffic datasets and supporting reference materials. The primary variable was the prompting methodology rather than the AI platform.

The baseline approach used one broad prompt to request an overall assessment of the supplied traffic data.

The structured approach divided the analytical work into five sequential stages:

1. Dataset interpretation.
2. Data-quality assessment.
3. Statistical and pattern analysis.
4. Independent verification.
5. Evidence-based insight synthesis.

The baseline produced a useful initial assessment and identified several meaningful traffic patterns and data limitations.

The structured approach expanded that foundation through more deliberate examination of duplicate identifiers, missing information, roadway classifications, reporting conventions, and cross-workbook relationships. It also introduced a dedicated verification stage before final recommendations were produced.

## Principal Findings

- **Analytical completeness improved:** The structured workflow addressed several important questions that the baseline identified only partially or recommended for further investigation.
- **Analytical depth improved:** The staged approach produced more detailed comparisons, including functional-class analysis and truck-related reconciliation.
- **Numerical verification improved:** A dedicated stage reproduced key calculations and documented methodological qualifications.
- **Evidence traceability improved:** Findings were organized into discrete deliverables with supporting calculations and explicit limitations.
- **Practical usefulness improved:** The final recommendations were more closely connected to reviewed findings.
- **Efficiency trade-offs remain:** The structured workflow required more prompt design, execution, review, and documentation effort.

## Overall Assessment

**The structured five-stage approach produced a more complete, transparent, and defensible analytical result than the baseline broad-prompt approach.**

The results support using structured prompting for analytical assignments involving multiple datasets, interconnected questions, data-quality concerns, and recommendations that require independent verification.

The baseline approach remains useful for initial exploration and situations where a rapid overview is sufficient.

---

<details>
<summary><strong>2. Experiment Background and Objectives</strong></summary>

## 2.1 Project Context

The simulated assessment examined publicly available GDOT traffic information for Cobb, Fulton, and Gwinnett counties.

The source materials included:

- Historical AADT and truck-percentage workbook covering 2015–2025.
- Annualized traffic statistics workbook for 2025.
- 2025 Georgia Traffic Monitoring Program documentation.
- GDOT Traffic Rounding Rules.
- TrafficCountsApp Quick Reference documentation.

The analytical scope included dataset structure, record completeness, station identification, historical traffic patterns, functional road classifications, truck-related measurements, and documented GDOT traffic-monitoring practices.

The assignment was designed to demonstrate how AI-assisted analytical methods could support technology and data research, evaluation, and evidence-based recommendations.

This was a simulated portfolio assignment using publicly available traffic data, not an actual GDOT engagement or official evaluation.

## 2.2 Experiment Objective

The primary objective was to evaluate whether structured prompt architecture could improve the quality and reliability of AI-assisted analytical work.

The evaluation considered:

- Accuracy of reported findings.
- Completeness of the analytical assessment.
- Depth of investigation.
- Numerical verification.
- Evidence quality and traceability.
- Practical usefulness of recommendations.
- Relative execution and documentation effort.

## 2.3 Comparison Design

The two approaches used the same AI platform and underlying source materials.

| Experiment element | Baseline approach | Structured approach |
|---|---|---|
| AI platform | Microsoft Copilot | Microsoft Copilot |
| Source datasets | Same GDOT workbooks | Same GDOT workbooks |
| Reference materials | Same supplied documentation | Same supplied documentation |
| Prompt methodology | One broad analytical prompt | Five sequential analytical prompts |
| Analytical organization | Consolidated response | Defined stages and deliverables |
| Independent verification | No dedicated verification stage | Dedicated Stage 4 |
| Final synthesis | Included in initial response | Dedicated Stage 5 |

The experiment was intended to examine the effect of prompt design and workflow organization.

It was not designed as a controlled benchmark of different AI models or platforms.

### Baseline Execution Clarification

The baseline was one analytical execution using a single consolidated prompt and the complete set of source materials. The two Excel workbooks were attached initially, followed by the supporting PDF reference documents.

The supplemental message accompanying the additional uploads clarified that the complete source set was available and authorized execution of the original prompt.

This attachment sequence did not constitute a second baseline experiment or a separate analytical run. Both approaches were evaluated using the same underlying datasets and supporting reference materials.

</details>

---

<details>
<summary><strong>3. Baseline Prompt Approach</strong></summary>

## 3.1 Method

The baseline approach used a single broad prompt requesting an overall assessment of the two traffic workbooks.

The request covered:

- Dataset completeness and internal consistency.
- Traffic patterns across the selected counties.
- Relationships between the two workbooks.
- Potential data-quality concerns.
- Analytical findings and recommendations.

Copilot generated a consolidated assessment in one response.

The original prompt and resulting Copilot analysis are retained as separate project deliverables:

- `baseline-prompt.md`
- `baseline-analysis-output.md`

## 3.2 Baseline Strengths

The initial response demonstrated several useful analytical capabilities.

It correctly identified important county-level differences and calculated descriptive statistics.

It also recognized:

- Missing truck-related information.
- Differences between means and medians.
- The importance of changing station populations.
- Limitations of interpreting Annual Average Daily Traffic (AADT) as congestion.
- Potential effects of the 2020 reporting pattern.
- The need for additional investigation before drawing causal conclusions.

The baseline therefore provided a useful exploratory assessment and established a reasonable starting point.

## 3.3 Baseline Limitations

The broad prompt did not consistently drive the analysis into deeper investigation of every issue.

Several important opportunities remained incomplete.

| Analytical area | Baseline result | Identified limitation |
|---|---|---|
| Duplicate Station IDs | Recognized identifier concerns | Did not investigate the 12 selected-county duplicates in comparable depth |
| Functional classification | Recommended classification-based analysis | Did not complete the requested county comparisons by roadway class |
| Rounding conventions | Documentation was available | Did not test the published increments against actual AADT values |
| Truck-related fields | Identified missingness | Did not fully reconcile the two workbooks' truck measurements |
| Cross-workbook consistency | Identified the relationship | Did not provide the same depth of field-level qualification |
| Independent verification | Produced numerical findings | No dedicated verification stage to reproduce calculations and challenge prior conclusions |

The baseline also contained a preliminary qualitative scorecard. It was explicitly identified as subjective rather than a benchmarked performance evaluation.

## 3.4 Baseline Assessment

The baseline was effective as an initial discovery and exploratory-analysis tool.

However, its consolidated structure made it harder to distinguish preliminary observations from fully investigated findings.

Several important questions were identified without being resolved through additional calculations or systematic verification.

**Assessment:** Useful for rapid orientation and preliminary analysis, but less suitable as the sole analytical workflow for a complex, evidence-dependent assessment.

</details>

---

<details>
<summary><strong>4. Structured Five-Stage Approach</strong></summary>

## 4.1 Method

The structured approach divided the assessment into five sequential stages.

Each stage had a defined analytical purpose and produced a separate documented output.

| Stage | Focus | Primary purpose |
|---|---|---|
| 1 | Dataset Interpretation | Establish dataset structure, field meaning, source relationships, and analytical scope |
| 2 | Data Quality Assessment | Examine completeness, duplicates, consistency, and potential anomalies |
| 3 | Statistical and Pattern Analysis | Evaluate historical AADT, county differences, functional classes, and truck-related patterns |
| 4 | Independent Verification | Reproduce calculations, examine prior findings, and document qualifications |
| 5 | Evidence-Based Insight Synthesis | Consolidate findings, establish recommendations, and assess dataset suitability |

The stages were executed sequentially within one Copilot conversation.

The same source materials were used throughout the structured workflow.

## 4.2 Stage 1 — Dataset Interpretation

The first stage established the analytical foundation.

It identified:

- The structure and contents of both workbooks.
- The relationship between historical and annualized records.
- The selected county identifiers.
- Relevant field definitions.
- GDOT reporting periods and collection practices.
- Initial coverage and structural limitations.

A key finding was that all 2,985 Station IDs in the 2025 annualized dataset matched records in the historical workbook. The historical inventory contained 212 additional distinct Station IDs that did not appear in the annualized dataset.

This stage also established the distinction between the historical time-series workbook and the more detailed 2025 annualized workbook.

**Contribution:** Reduced ambiguity about the source materials before deeper analysis began.

## 4.3 Stage 2 — Data Quality Assessment

The second stage examined missing information, duplicate identifiers, cross-workbook consistency, and numerical characteristics.

Important findings included:

- Twelve duplicated Station IDs across the selected counties.
- 212 historical-only distinct Station IDs.
- Significant missingness in truck-related fields.
- A particularly large historical truck-percentage coverage gap in 2017.
- Potential differences between published rounding rules and stored AADT values.

The stage also established denominator conventions and distinguished missing values from zero measurements.

**Contribution:** Converted preliminary data-quality observations into a more detailed assessment with explicit counts, percentages, and unresolved questions.

## 4.4 Stage 3 — Statistical and Pattern Analysis

The third stage examined historical AADT and traffic characteristics.

It included:

- Annual county-level mean and median comparisons.
- Matched 2015-versus-2025 station comparisons.
- County comparisons by functional classification.
- Actual, Estimated, and Calculated statistics distributions.
- Historical truck-percentage patterns.
- Annualized truck AADT observations.

The analysis demonstrated that overall county rankings can differ from rankings within individual roadway classifications.

It also showed why changing station populations and differences between means and medians matter when interpreting traffic data.

**Contribution:** Expanded the analysis beyond general trends into more targeted comparisons with documented populations and limitations.

## 4.5 Stage 4 — Independent Verification

The fourth stage was a significant distinction between the two approaches.

Copilot used a separate calculation process to reproduce principal numerical findings from the earlier stages and examine the methodology used to generate them.

Verification covered:

- County record counts.
- Duplicate Station IDs.
- Cross-workbook matching.
- Missing-value counts and percentages.
- Annual means and medians.
- Matched-station comparisons.
- Functional-class statistics.
- Statistics-type distributions.
- AADT rounding screening.
- Truck-related field reconciliation.

One particularly useful result was the comparison of historical 2025 truck percentages with values derived from annualized truck AADT.

For 1,373 eligible records:

- No records differed by more than 0.1 percentage points.
- Median absolute difference was 0.025 percentage points.
- No records had combined truck AADT greater than total AADT.

The stage also preserved important qualifications. For example, the rounding screening was numerically reproduced, but the applicability of the supplied rounding rules to the specific exports remained unresolved.

**Contribution:** Added an explicit verification process and improved confidence in the calculations while preserving uncertainty where evidence was insufficient.

## 4.6 Stage 5 — Evidence-Based Insight Synthesis

The fifth stage consolidated the preceding work into a final analytical report.

It addressed:

- Dataset suitability.
- Principal findings.
- Historical traffic patterns.
- County and functional-class comparisons.
- Truck-related observations.
- Analytical limitations.
- Prioritized recommendations.
- Overall conclusions.

The final report distinguished confirmed missing information, potential anomalies, and unresolved reporting-convention questions.

It also avoided treating Estimated or Calculated values as automatic evidence of poor data quality.

**Contribution:** Converted the preceding analytical work into a coherent set of findings and practical recommendations.

</details>

---

<details>
<summary><strong>5. Comparative Evaluation Matrix</strong></summary>

The following assessment uses qualitative judgments based on the documented outputs.

It is not a statistically validated benchmark or a measured AI performance score.

| Evaluation dimension | Baseline approach | Structured approach | Comparative assessment |
|---|---|---|---|
| Accuracy and verification | Useful numerical findings; limited independent checking | Dedicated numerical verification and methodological review | Structured approach stronger in verification |
| Completeness | Identified major patterns and some limitations | Expanded field-level, geographic, and methodological investigations | Structured approach stronger |
| Analytical depth | Primarily descriptive with selected comparisons | Historical, matched-station, functional-class, and truck-related analysis | Structured approach stronger |
| Verification | No dedicated verification stage | Independent verification stage with supplemental calculations | Structured approach stronger |
| Evidence quality | Findings and caveats included, but less systematic | Separate evidence, assumptions, qualifications, and limitations | Structured approach stronger |
| Practical usefulness | Useful initial overview and recommendations | Prioritized recommendations tied to specific findings | Structured approach stronger |
| Efficiency | Simpler prompt and lower execution overhead | More prompt design, sequential execution, and review | Baseline simpler |

## 5.1 Accuracy and Verification

The structured workflow provided stronger evidence of numerical reliability because it included a dedicated verification stage.

Stage 4 reproduced principal calculations through a separate calculation process and documented methodological qualifications.

However, reproducing calculations does not independently establish the accuracy of the underlying source measurements, field definitions, or every analytical interpretation.

**Assessment:** The structured approach demonstrated stronger numerical verification and greater traceability, but source-data accuracy and unresolved methodological questions remained subject to qualification.

## 5.2 Completeness

The structured approach investigated several areas that remained incomplete in the baseline response.

Examples include duplicate identifier investigation, functional-class comparisons, rounding-rule screening, and truck-related field reconciliation.

**Assessment:** Structured prompting produced broader analytical coverage.

## 5.3 Analytical Depth

The structured workflow separated data discovery, data quality, statistical analysis, verification, and synthesis.

This organization supported more detailed investigation without requiring every analytical objective to be handled in a single response.

**Assessment:** Structured prompting produced more detailed and better-organized analysis.

## 5.4 Verification

The baseline did not include a separate stage devoted to challenging and reproducing its own findings.

The structured workflow explicitly reserved a stage for independent verification.

**Assessment:** This was one of the clearest advantages of the structured approach.

## 5.5 Evidence Quality

The structured deliverables documented source relationships, calculation populations, missingness denominators, assumptions, and unresolved questions.

Supplemental calculations and a verification script also provided additional supporting evidence.

**Assessment:** Structured prompting improved traceability and the ability to review how findings were established.

## 5.6 Practical Usefulness

The baseline provided useful initial findings.

The structured final report connected the analytical results to prioritized actions, such as resolving duplicate identifiers, improving historical comparison populations, and investigating truck-data coverage.

**Assessment:** The structured approach produced a more actionable final deliverable.

## 5.7 Efficiency

The baseline required one broad prompt and a review of its response.

The structured workflow required prompt architecture, five sequential executions, output review, verification, and additional documentation.

No controlled execution-time measurements were collected, so exact time or productivity improvements cannot be established.

**Assessment:** The baseline was simpler and more efficient to execute for a quick exploratory overview. The structured approach required greater effort but delivered more analytical coverage and documentation.

</details>

---

<details>
<summary><strong>6. Detailed Comparative Findings</strong></summary>

The following examples demonstrate where the structured workflow added meaningful analytical value.

## 6.1 Duplicate Station Identification

**Baseline:** Recognized concerns involving station identifiers but did not investigate the selected-county duplicate records in comparable detail.

**Structured:** Identified 12 duplicated Station IDs and examined their differing coordinates and traffic values.

The coordinate differences ranged from approximately 10.9 meters to 992.4 meters.

**Improvement:** The structured workflow established a more concrete investigation requirement and provided evidence supporting the decision to retain duplicate records rather than automatically remove them.

**Remaining limitation:** The underlying reason for each duplicate remains unresolved.

## 6.2 Functional-Class Comparisons

**Baseline:** Recommended comparisons by functional classification but did not complete the analysis.

**Structured:** Produced county-level comparisons for multiple urban roadway classifications.

For example, Fulton had the highest overall mean AADT in 2025, while Gwinnett had the highest mean among the sampled urban principal arterials classified as Other.

**Improvement:** The structured workflow demonstrated why countywide averages alone can obscure differences in roadway composition.

**Remaining limitation:** The comparison is a 2025 snapshot and does not establish historical classification continuity.

## 6.3 AADT Rounding Conventions

**Baseline:** Did not apply the supplied rounding increments to the actual data values.

**Structured:** Tested the supplied increments against populated AADT values and identified 1,990 nonconforming 2025 values.

**Improvement:** The structured workflow converted a documentation reference into a specific, reproducible data-quality screening result.

**Remaining limitation:** The applicability of those rounding rules to the supplied exports remains unresolved. No confirmed GDOT processing error was established.

## 6.4 Truck-Related Reconciliation

**Baseline:** Identified missing truck-related information and recommended further investigation.

**Structured:** Compared historical truck percentages with values derived from annualized truck AADT for 1,373 eligible records.

No tested records differed by more than 0.1 percentage points.

**Improvement:** The structured workflow provided a quantified cross-workbook consistency finding.

**Remaining limitation:** The reconciliation applies only to eligible records with the necessary populated fields and does not resolve broader missingness.

## 6.5 Independent Verification

**Baseline:** Produced an initial assessment without a dedicated independent verification stage.

**Structured:** Reproduced principal calculations and documented methodological qualifications before final synthesis.

**Improvement:** The structured approach made verification an explicit part of the analytical process rather than treating the initial AI response as the final result.

**Remaining limitation:** AI-generated analysis and verification still required human review and should not be treated as substitutes for independent source-data inspection.

</details>

---

<details>
<summary><strong>7. Trade-Offs and Limitations</strong></summary>

## 7.1 Additional Workflow Effort

The structured approach required more preparation and execution.

The prompt architecture had to be designed, outputs had to be reviewed sequentially, and the resulting documentation had to be consolidated.

This additional effort is justified when the analytical assignment requires deeper investigation, but may be unnecessary for simple exploratory questions.

## 7.2 Context Accumulation

The structured workflow used one continuous Copilot conversation.

This allowed later stages to build on earlier work, but it also created a potential dependency on previously generated findings.

The dedicated verification stage helped address this risk by reproducing calculations and examining earlier claims.

A sequential workflow should not assume that accumulated conversational context is inherently correct.

## 7.3 AI-Generated Interpretation

Both approaches relied on AI-generated analysis.

Even when numerical calculations were reproduced, interpretation remained subject to limitations involving source definitions, reporting conventions, station continuity, and missing information.

Human review was necessary to distinguish verified findings from plausible but unconfirmed explanations.

## 7.4 Limited Experimental Controls

The experiment compared two prompting methodologies using the same AI platform and source materials.

It did not control or benchmark:

- Different AI models.
- Different AI platforms.
- Model-specific settings or reasoning modes.
- Exact execution time.
- Prompt-token consumption.
- Independent analyst scoring.
- Multiple repeated runs to assess output consistency.

Consequently, the findings support a qualitative comparison of the two workflows rather than a universal claim about AI performance.

## 7.5 Efficiency Was Not Quantitatively Measured

The baseline was simpler to execute, while the structured approach involved more stages and documentation.

However, no formal time-and-motion study was conducted.

The experiment therefore cannot establish an exact productivity gain, percentage reduction in errors, or return on effort.

</details>

---

<details>
<summary><strong>8. Lessons Learned</strong></summary>

The experiment produced several practical lessons for AI-assisted analytical work.

## 8.1 Separate Discovery from Interpretation

Understanding the source data before requesting broad conclusions helps reduce ambiguity.

The dataset interpretation stage established the structure, fields, and reporting conventions needed for later analysis.

## 8.2 Make Data Quality a Dedicated Analytical Activity

Missing information, duplicate identifiers, inconsistent relationships, and reporting conventions should be examined explicitly.

They should not be treated as incidental observations within a general analytical summary.

## 8.3 Define Analytical Populations and Denominators

Every statistic should identify the records included in its calculation.

Distinguishing historical rows, unique Station IDs, matched stations, and eligible truck records prevented several misleading comparisons.

## 8.4 Build Verification into the Workflow

Independent verification should be an intentional stage.

Calculations should be reproduced, assumptions challenged, and unresolved discrepancies retained rather than silently corrected.

## 8.5 Preserve Uncertainty

An observed discrepancy does not automatically establish a data-processing error.

The assessment distinguished:

- Confirmed missing information.
- Potential anomalies requiring investigation.
- Unresolved reporting-convention differences.
- Reproduced numerical relationships.
- Analytical limitations.

This distinction improved the credibility of the final report.

## 8.6 Use AI as an Analytical Assistant, Not an Authority

AI supported data interpretation, calculations, comparisons, and documentation.

However, the final conclusions depended on source inspection, independent checking, methodological judgment, and human review.

## 8.7 Match Prompt Complexity to Analytical Risk

A broad prompt remains useful for initial discovery.

A structured workflow is more appropriate when the assignment involves multiple sources, complex relationships, material data-quality concerns, or recommendations that must be defensible.

</details>

---

<details>
<summary><strong>9. Final Assessment and Recommendations</strong></summary>

## 9.1 Overall Comparative Assessment

The experiment demonstrated a meaningful qualitative difference between the two approaches.

The baseline broad prompt provided a useful initial assessment, but it did not consistently pursue every important analytical question through detailed examination and verification.

The structured five-stage workflow produced a more complete analytical record.

Its principal advantage was not simply generating more information. It established a repeatable process in which each stage had a defined purpose and contributed evidence to the final assessment.

The inclusion of independent verification was particularly valuable because it helped distinguish reproduced numerical findings from unresolved methodological questions.

**Final assessment: The structured five-stage approach was more effective for this assignment than the baseline broad-prompt approach.**

## 9.2 Recommended Use Cases

| Situation | Recommended approach | Rationale |
|---|---|---|
| Initial exploration of unfamiliar data | Broad prompt | Rapid orientation and identification of likely analytical questions |
| Simple, well-defined analytical question | Focused prompt | Avoids unnecessary workflow overhead |
| Multiple datasets with overlapping fields | Structured workflow | Supports deliberate reconciliation and relationship analysis |
| Significant data-quality concerns | Structured workflow | Provides dedicated assessment and verification |
| Historical or comparative analysis | Structured workflow | Encourages explicit populations, assumptions, and limitations |
| Evidence-based recommendations | Structured workflow | Provides a traceable path from source data to conclusions |
| High-impact analytical decisions | Structured workflow with additional human review | Provides stronger documentation and validation discipline |

## 9.3 Recommendations for Future AI-Assisted Analysis

1. Begin with a broad discovery prompt when the data and problem are unfamiliar.
2. Establish dataset structure, source definitions, and analytical scope before requesting complex conclusions.
3. Divide complex analytical work into focused stages.
4. Define expected outputs and evidence requirements for each stage.
5. Use consistent source materials and scope when comparing alternative prompt approaches.
6. Include independent verification before producing final recommendations.
7. Preserve original data and document unresolved discrepancies.
8. Require human review of numerical claims, interpretations, and conclusions.
9. Select workflow complexity according to analytical risk and business value.

## 9.4 Final Conclusion

The comparison supports a practical conclusion:

**Broad prompting is useful for exploration. Structured prompting is more effective when analytical completeness, verification, traceability, and defensible recommendations matter.**

The five-stage approach transformed a broad request for traffic analysis into a repeatable analytical workflow.

It provided clearer separation between data discovery, quality assessment, statistical analysis, verification, and final synthesis.

Most importantly, it demonstrated that effective AI-assisted analysis requires more than generating an answer. It requires a deliberate process for establishing what the source data supports, independently checking the results, and communicating what remains uncertain.

</details>

---

<details>
<summary><strong>10. Portfolio Context and Disclosure</strong></summary>

This project is a simulated portfolio assignment using publicly available GDOT traffic data and simulated analytical work.

The two prompting approaches were executed using Microsoft Copilot and the same underlying source materials. The comparison evaluates prompt architecture and workflow methodology, not the relative performance of different AI platforms or models.

The numerical findings were reviewed and reproduced through documented verification activities where applicable. The assessment distinguishes reproduced calculations from source-data accuracy, analytical interpretations, and unresolved questions.

This work does not represent an official GDOT assessment, an actual client engagement, or an endorsement by GDOT.

The project demonstrates applied capabilities in:

- AI-assisted analytical workflow design.
- Prompt architecture and structured execution.
- Data discovery and requirements interpretation.
- Data-quality assessment.
- Statistical and comparative analysis.
- Independent verification.
- Evidence-based recommendations.
- Analytical documentation and governance.

</details>