# CornerMarket Grocers
## Enterprise Test Management Platform Trade Study

**Portfolio Project:** Project 07  
**Category:** Technology Research & Evaluation  
**Level:** Intermediate  
**Status:** Completed — Preliminary Recommendation  
**Preferred Solution:** Tricentis qTest

---

## Project Overview

This project evaluates enterprise test-management platform strategies for **CornerMarket Grocers**, a fictional multi-region grocery retailer with approximately 400–500 stores and four technology product teams.

The organization faces challenges associated with fragmented test management, inconsistent reporting, limited requirements traceability, regression maintenance, and increasingly complex cross-system testing.

The objective was to evaluate practical technology options and develop a defensible recommendation that balances tester usability, enterprise capabilities, integration requirements, operational sustainability, and total cost of ownership (TCO).

The study uses a structured technology trade-study approach, combining business and technical requirements, comparative vendor research, weighted decision analysis, and three-year cost modeling.

## Business Scenario

CornerMarket supports four primary technology product teams:

1. POS and Store Applications
2. E-commerce and Mobile
3. Inventory and Supply Chain
4. Enterprise Applications and Data

Its technology environment includes:

- Jira and Confluence for enterprise collaboration and work management.
- Bitbucket and Bitbucket Pipelines for source control and CI/CD.
- Google Cloud and BigQuery for cloud infrastructure and enterprise analytics.
- PostgreSQL and existing on-premises operational systems.
- Multiple automation frameworks, including JUnit, Playwright, pytest, REST Assured, JMeter, and Grafana k6.

The scenario assumes an existing Google Cloud and BigQuery reporting foundation. The proposed solutions are evaluated for their ability to integrate with and extend that environment.

## Strategies Evaluated

Three enterprise test-management strategies were compared:

| Strategy | Platform | General Approach |
|---|---|---|
| 1. Atlassian Expansion | Jira + SmartBear Zephyr | Extend the existing Atlassian ecosystem with dedicated test management. |
| 2. Dedicated Platform | Tricentis qTest | Introduce a dedicated enterprise test-management platform. |
| 3. Dedicated Platform + Custom Reporting | TestRail Enterprise | Use a dedicated test-management product with a custom Google Cloud reporting integration. |

A supplemental qTest-versus-QMetry comparison was also conducted to examine the dedicated-platform alternatives in greater detail.

## Evaluation Methodology

The study uses eight weighted evaluation criteria approved for the business scenario.

| Evaluation Criterion | Weight |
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

Each strategy is scored on a five-point scale. Weighted contributions are calculated against the full evaluation weight.

Evidence confidence is considered separately from the numerical score. Documented vendor capabilities are not treated as proof of compatibility with the fictional target environment.

## Preliminary Findings

The preliminary weighted contributions are:

| Strategy | Weighted Contribution |
|---|---:|
| **Tricentis qTest** | **63%** |
| Atlassian / Zephyr | 60% |
| TestRail Enterprise | 57% |

These results represent 85% of the evaluation weight. The remaining 15%, TCO, is pending comparable vendor pricing and licensing confirmation.

Tricentis qTest received the strongest preliminary result, primarily because of its dedicated test-management capabilities, proposed distributed automation execution approach, and enterprise scalability potential.

Zephyr presents a viable alternative with a lower estimated internal labor burden. TestRail offers flexibility through custom reporting but introduces additional development and maintenance responsibilities.

## Executive Recommendation

**Tricentis qTest is the preferred solution**, subject to commercial, security, and technical validation.

The recommendation prioritizes long-term capability, tester productivity, and operational sustainability rather than selecting an alternative solely on estimated cost.

Before production procurement, the organization should confirm licensing and module entitlements, complete security and architecture reviews, and conduct representative integration and usability testing.

The recommendation is preliminary. No actual vendor proof of concept, CornerMarket deployment, or production implementation has occurred.

## Project Deliverables

The project is organized into five sections.

### 01 — Enterprise Scenario

Business context, organizational structure, existing technology environment, and scenario assumptions.

### 02 — Business & Technical Requirements

Business challenges, stakeholder needs, technical requirements, priorities, and evaluation considerations.

### 03 — Technology Research & Evaluation

Vendor research, comparative analysis, strategy descriptions, and the supplemental qTest-versus-QMetry trade study.

### 04 — Weighted Decision Matrix

The weighted scoring model, comparative decision matrix, supporting scorecard, and three-year total cost of ownership analysis.

### 05 — Executive Recommendation

Consolidated findings, preferred solution, implementation approach, risks, success measures, and final decision rationale.

## Key Analytical Considerations

Several principles guided the evaluation:

- **Usability matters:** Tester adoption and workflow efficiency are important contributors to platform value.
- **Integration must be demonstrated:** Published API documentation and vendor claims do not establish compatibility with the target architecture.
- **Reporting is an enterprise requirement:** QA metrics should support broader software-quality and operational decision-making.
- **TCO extends beyond licensing:** Implementation, integration, maintenance, and internal labor must be considered.
- **Long-term sustainability matters:** A lower initial cost does not necessarily represent the best enterprise investment.
- **Evidence confidence matters:** Assumptions, documented capabilities, external research, and environment-validated results must remain distinguishable.

## Assumptions and Limitations

This is a fictional portfolio case study developed to demonstrate technical analysis and technology evaluation methods.

- CornerMarket Grocers and its business environment are fictional.
- No actual customer data or production operational metrics were used.
- Vendor capabilities are based on available product information and comparative research.
- Weighted scores represent analytical judgments, not completed product testing.
- The qTest-versus-QMetry tester evaluation is simulated and does not represent collected user feedback.
- Implementation, maintenance, and cloud-consumption figures are illustrative planning estimates.
- Vendor pricing, licensing, and required module entitlements require confirmation.
- No actual proof of concept, procurement, security approval, or production deployment has occurred.

These limitations are reflected in the recommendation and evidence-confidence assessments.

## Skills Demonstrated

This project demonstrates applied capabilities in:

- Senior technical analysis and technology evaluation.
- Business and technical requirements analysis.
- Enterprise architecture and integration assessment.
- Vendor research and comparative trade studies.
- Weighted decision modeling and evidence evaluation.
- Three-year total cost of ownership analysis.
- Enterprise testing strategy and governance.
- Executive decision support and technical documentation.
- AI-assisted research and analytical workflow development.

---

**Project Outcome:** A structured enterprise technology trade study with a documented preliminary recommendation, supporting financial analysis, and explicit validation requirements for a future implementation decision.

