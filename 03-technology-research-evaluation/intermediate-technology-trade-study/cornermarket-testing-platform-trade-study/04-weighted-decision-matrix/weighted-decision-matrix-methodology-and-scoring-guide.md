# Weighted Decision Matrix: Methodology and Scoring Guide

**Project:** CornerMarket Grocers — Enterprise Test Management Platform Trade Study  
**Artifact:** Evaluation Methodology and Scoring Guide  
**Evaluation status:** Preliminary — TCO scoring pending  
**Evaluation horizon:** Three years

---

<details>
<summary><strong>1. Purpose and Scope</strong></summary>

## 1.1 Purpose

This document establishes the methodology used to evaluate and compare three enterprise test management strategies for CornerMarket Grocers.

The weighted decision matrix provides a structured, repeatable approach for assessing vendor capabilities against business, technical, operational, financial, and governance requirements.

The purpose is to support an evidence-based technology recommendation rather than select a platform based solely on feature availability, vendor claims, or initial licensing costs.

The evaluation considers:

- Quality assurance usability and adoption.
- Test management and requirements traceability.
- Reporting and enterprise visibility.
- Integration and architecture compatibility.
- Automation and execution capabilities.
- Governance, security, and compliance.
- Three-year total cost of ownership.
- Scalability and operational sustainability.

## 1.2 Evaluation Strategies

Three enterprise strategies are included:

1. **Atlassian expansion:** Jira Standard Cloud with SmartBear Zephyr Standard.
2. **Dedicated test management platform:** Tricentis qTest SaaS.
3. **Dedicated test management platform with custom enterprise reporting:** TestRail Enterprise integrated with a proposed Google Cloud reporting architecture.

The strategies are evaluated against the same criteria and weighting model.

The qTest-versus-QMetry comparison is maintained as a separate supplemental trade study and is not a fourth strategy in this matrix.

</details>

<details>
<summary><strong>2. Evaluation Methodology and Criteria</strong></summary>

## 2.1 Weighted Criteria

Eight evaluation criteria were approved to balance end-user productivity, enterprise capability, integration feasibility, cost, and long-term sustainability.

| Evaluation criterion | Weight |
|---|---:|
| Usability and QA adoption | 15% |
| Test management and traceability | 15% |
| Reporting and enterprise visibility | 15% |
| Integration and architecture fit | 15% |
| Automation and execution | 10% |
| Governance, security, and compliance | 10% |
| Total cost of ownership | 15% |
| Scalability and operational sustainability | 5% |
| **Total** | **100%** |

## 2.2 Weighting Rationale

The weighting model reflects the importance of both user productivity and enterprise-level oversight.

Usability receives significant weight because a platform's practical value depends on whether QA personnel can adopt and use it effectively. A technically capable platform that introduces unnecessary friction may reduce productivity and undermine adoption.

Test management, reporting, and integration each receive 15% because CornerMarket needs consistent enterprise-wide test visibility, traceability, and compatibility with its distributed technology environment.

Automation and governance receive 10% each. Both are important to enterprise quality operations, but their value depends partly on the effectiveness of the broader platform and integration strategy.

TCO receives 15% to ensure that licensing is considered alongside implementation, labor, maintenance, and long-term operating costs.

Scalability and operational sustainability receive 5%, reflecting their importance as longer-term considerations while avoiding excessive emphasis on projected growth at the expense of current operational needs.

## 2.3 Balanced Evaluation Philosophy

The matrix uses a balanced-value approach.

The lowest-cost option is not automatically preferred. Higher costs may be justified by measurable improvements in productivity, capability, integration efficiency, implementation effort, or long-term sustainability.

Similarly, documented vendor functionality does not automatically establish compatibility with CornerMarket's target environment.

The evaluation distinguishes between product capability and demonstrated suitability for the proposed enterprise architecture.

</details>

<details>
<summary><strong>3. Scoring Model and Calculations</strong></summary>

## 3.1 Rating Scale

Each vendor strategy is evaluated using a five-point rating scale.

| Score | Rating | Interpretation |
|---:|---|---|
| 5 | Excellent | Strong alignment; capability substantially exceeds requirements. |
| 4 | Strong | Good alignment; capability adequately supports requirements with limited gaps. |
| 3 | Adequate | Meets core requirements, but meaningful limitations or validation needs remain. |
| 2 | Weak | Significant gaps or constraints reduce suitability. |
| 1 | Poor | Does not adequately support the requirement. |

Scores represent relative suitability against CornerMarket's requirements, not a universal ranking of the products.

## 3.2 Weighted Contribution

Each criterion's contribution is calculated using:

**Weighted Contribution = (Vendor Score / 5) × Criterion Weight**

For example, a vendor receiving a score of 4 on a criterion weighted at 15% receives:

(4 / 5) × 15% = 12%

The total weighted score is the sum of the individual criterion contributions.

## 3.3 Preliminary Subtotal and Coverage

TCO remains pending until comparable vendor pricing and implementation and operating costs can be established.

The current preliminary subtotal therefore includes seven scored criteria representing 85% of the evaluation weight.

The preliminary subtotal is calculated without the TCO criterion.

**Important:** Preliminary weighted subtotals are expressed against the full 100% evaluation scale. They are not normalized to 85%.

Consequently, the current scores should not be interpreted as final vendor scores.

Once TCO is evaluated, the complete weighted score will incorporate all eight criteria.

## 3.4 Evidence Confidence

Evidence confidence is recorded separately from numerical scores.

A score describes the apparent suitability of a capability. Confidence describes the strength and completeness of the evidence supporting that assessment.

A relatively strong score with low confidence indicates that the documented capability appears promising but requires additional validation.

</details>

<details>
<summary><strong>4. Evidence Classification and Validation</strong></summary>

## 4.1 Evidence Maturity Levels

Three evidence maturity levels are used.

**Level 1 — Documented Capability**

Capability is supported by vendor documentation, published product specifications, technical documentation, API references, security documentation, or licensing information.

This level establishes that a capability is documented or represented as available.

It does not establish that the capability will function successfully within CornerMarket's architecture.

**Level 2 — Externally Demonstrated**

Capability is supported by independent reviews, published customer experiences, third-party testing, or documented implementation examples.

This level provides additional evidence of practical use but does not establish compatibility with CornerMarket's environment.

**Level 3 — Environment Validated**

Capability has been successfully tested in a representative target environment using actual authentication, permissions, integrations, data structures, execution workflows, and operational requirements.

This is the strongest evidence level for establishing CornerMarket-specific suitability.

No completed CornerMarket proof of concept is represented in this fictional scenario.

## 4.2 Integration Validation Requirements

Integration claims require particular scrutiny.

A documented API or integration connector is not sufficient evidence of successful implementation.

Representative validation should include:

- Authentication and authorization.
- Least-privilege access.
- Jira and Bitbucket integration.
- JUnit and other supported test-result formats.
- Playwright and pytest execution workflows.
- Apache JMeter and Grafana k6 reporting.
- Data mapping and consistency.
- Duplicate handling and retry behavior.
- Failure alerts and operational monitoring.
- Maintenance responsibilities and recurring effort.
- Compatibility with hybrid cloud and on-premises execution.

Custom integrations should receive full credit only after representative proof of function.

## 4.3 Evidence Limitations

Vendor documentation may describe capabilities that depend on licensing tiers, additional modules, configuration, or third-party integrations.

All such dependencies must be confirmed before procurement.

</details>

<details>
<summary><strong>5. Preliminary Vendor Scoring and Rationale</strong></summary>

## 5.1 Preliminary Results

The following results reflect the approved preliminary scores for the seven evaluated criteria.

| Criterion | Weight | Zephyr | qTest | TestRail |
|---|---:|---:|---:|---:|
| Usability and QA adoption | 15% | 4 | 4 | 3 |
| Test management and traceability | 15% | 4 | 4 | 4 |
| Reporting and enterprise visibility | 15% | 4 | 4 | 4 |
| Integration and architecture fit | 15% | 3 | 3 | 3 |
| Automation and execution | 10% | 3 | 4 | 3 |
| Governance, security, and compliance | 10% | 3 | 3 | 3 |
| Total cost of ownership | 15% | Pending | Pending | Pending |
| Scalability and operational sustainability | 5% | 3 | 4 | 3 |
| **Preliminary weighted subtotal** | **85% scored** | **60%** | **63%** | **57%** |

## 5.2 Usability and QA Adoption

- **Zephyr Standard — 4/5:** Existing Jira familiarity may reduce adoption friction. Additional hands-on usability validation remains necessary.
- **Tricentis qTest — 4/5:** Positive external usability feedback and a hypothetical CornerMarket tester evaluation support the preliminary assessment.
- **TestRail Enterprise — 3/5:** The available comparable usability evidence is less complete. This score reflects evidence limitations and is not proof of inferior usability.

The hypothetical two-week tester evaluation is simulated and must not be represented as an actual CornerMarket pilot or collected user research.

## 5.3 Test Management and Traceability

All three strategies receive 4/5.

Documented functionality appears adequate to support core test management and traceability requirements.

Higher ratings are not justified until representative workflows and requirements-to-test traceability are validated.

## 5.4 Reporting and Enterprise Visibility

All three strategies receive 4/5.

Each strategy has a plausible reporting path. However, the enterprise-wide Scenario B objective requires combining software quality information with operational and business performance data.

The proposed Google Cloud reporting architecture is a common enterprise objective, not a unique advantage of one vendor.

Native reporting capabilities, integration effort, data quality, and ongoing maintenance remain validation items.

## 5.5 Integration and Architecture Fit

All three strategies receive 3/5.

The available evidence establishes potential integration feasibility but does not establish successful operation in CornerMarket's proposed hybrid environment.

No vendor receives a higher score solely for publishing APIs or integration documentation.

## 5.6 Automation and Execution

- **Zephyr Standard — 3/5:** Core automation integration appears feasible, but distributed execution and framework compatibility require validation.
- **Tricentis qTest — 4/5:** Documented Launch and Automation Hosts capabilities provide a potential orchestration advantage.
- **TestRail Enterprise — 3/5:** Automation integration appears feasible, but orchestration and reporting workflows require additional implementation planning.

The qTest rating does not establish that every required framework is supported in the proposed configuration or that all capabilities are included in the quoted license.

## 5.7 Governance, Security, and Compliance

All three strategies receive 3/5.

Documented security and governance capabilities provide a preliminary basis for evaluation.

CornerMarket-specific identity, access, audit, data protection, and hybrid integration requirements remain unvalidated.

Minimum security and operational eligibility requirements must be satisfied independently of weighted scoring.

## 5.8 Scalability and Operational Sustainability

- **Zephyr Standard — 3/5**
- **Tricentis qTest — 4/5**
- **TestRail Enterprise — 3/5**

qTest's documented SaaS management and distributed execution architecture provide a potential advantage.

This rating represents architectural suitability, not a completed scale or operational sustainability test.

</details>

<details>
<summary><strong>6. Total Cost of Ownership Methodology</strong></summary>

## 6.1 Evaluation Period

TCO is evaluated across three years.

Two complementary views are required:

1. **Incremental TCO:** Costs directly attributable to each vendor strategy. This is the primary procurement comparison.
2. **Fully Loaded TCO:** Broader costs, including relevant shared infrastructure and enterprise services.

Shared costs must be allocated consistently and must not be attributed entirely to one vendor when they support all strategies.

## 6.2 Cost Categories

The evaluation includes:

- Licensing and subscriptions.
- Implementation and configuration.
- Integration development.
- Internal engineering and administration.
- Automation hosting and execution infrastructure.
- Enterprise reporting services.
- Maintenance and operational support.
- Training and productivity impacts.
- Growth from 15 to 20 QA testers.

## 6.3 Labor Sensitivity

Illustrative internal labor rates:

| Scenario | Planning rate |
|---|---:|
| Low | $50/hour |
| Base | $75/hour |
| High | $100/hour |

These are planning assumptions, not actual CornerMarket compensation data.

Labor estimates should be applied consistently to implementation, integration, and recurring maintenance activities.

## 6.4 Growth Assumptions

| Year | QA tester population |
|---|---:|
| Year 1 | 15 |
| Year 2 | 20 |
| Year 3 | 20 |

## 6.5 Vendor-Specific Cost Considerations

**Zephyr Standard**

The licensing estimate must reflect the applicable Jira Cloud user population, provisionally estimated at 100–250 users, rather than assuming that only the 15–20 QA testers determine licensing.

Zephyr is a separate Marketplace application and must not be assumed to be included with Jira Standard.

**Tricentis qTest**

Obtain comparable named-user and concurrent-user quotations for both 15 and 20 testers.

Confirm the availability and licensing of qTest Manager, Insights, Launch, and Automation Hosts as applicable.

**TestRail Enterprise**

Include the proposed custom Google Cloud reporting integration and its internal development and maintenance costs.

The proposed integration path is:

TestRail REST API → Python service → Cloud Run → Cloud Scheduler → BigQuery → Data Studio Pro.

Security, secrets management, logging, monitoring, and ongoing maintenance must be included where applicable.

## 6.6 TCO Scoring Status

TCO scores remain pending.

No vendor should receive a favorable cost score based on incomplete pricing, missing implementation estimates, or unverified license entitlements.

A missing quote is not a zero-cost offering.

</details>

<details>
<summary><strong>7. Assumptions and Limitations</strong></summary>

The evaluation is based on a fictional enterprise scenario and preliminary technology research.

The following limitations apply:

- No actual CornerMarket implementation or pilot has occurred.
- Simulated tester feedback is hypothetical.
- External reviews do not establish target-environment compatibility.
- Vendor licensing and pricing require current confirmation.
- Feature availability may depend on subscription tier or add-on licensing.
- Integration feasibility does not establish operational readiness.
- TCO remains incomplete until comparable vendor quotations and labor estimates are obtained.
- The proposed Google Cloud architecture remains a target-state design subject to technical validation.

All assumptions must be revisited if vendor quotations, requirements, architecture, or enterprise population estimates change materially.

</details>

<details>
<summary><strong>8. Interpreting the Preliminary Results</strong></summary>

The preliminary weighted results are:

| Vendor strategy | Preliminary subtotal |
|---|---:|
| Tricentis qTest | 63% |
| Atlassian + Zephyr Standard | 60% |
| TestRail Enterprise | 57% |

These results indicate that qTest currently has the highest preliminary weighted contribution.

However, the three-percentage-point difference between qTest and Zephyr should not be interpreted as a definitive procurement advantage.

The difference is influenced by the preliminary automation and scalability ratings. Both remain subject to validation.

TCO represents 15% of the evaluation and is not yet scored. Final rankings may change materially when comparable costs are incorporated.

The preliminary results should therefore be used to guide further validation, not to declare a final winner.

</details>

<details>
<summary><strong>9. Final Recommendation and Decision Requirements</strong></summary>

Before a final recommendation is issued, the evaluation team should:

1. Obtain comparable vendor quotations and confirm license entitlements.
2. Complete the three-year incremental and fully loaded TCO models.
3. Validate representative integrations in the target architecture.
4. Conduct hands-on usability evaluation with representative QA users.
5. Confirm governance, identity, access, audit, and data protection requirements.
6. Evaluate implementation effort and recurring operational responsibilities.
7. Update evidence confidence and scoring rationale.
8. Recalculate all weighted totals and document any score changes.
9. Review the final results against minimum security and operational eligibility requirements.
10. Document the final recommendation, trade-offs, assumptions, and residual risks.

The final recommendation should balance user adoption, enterprise capability, technical suitability, financial value, and long-term operational sustainability.

**The preferred solution should be the strategy that provides the strongest defensible enterprise value, not necessarily the lowest initial purchase price or highest preliminary score.**

</details>

---

**Document status:** Preliminary methodology established; final TCO scoring and recommendation pending.