# CornerMarket Grocers
# Executive Recommendation — Enterprise Test Management Platform

**Project:** Enterprise Test Management Platform Trade Study  
**Section:** 05 — Executive Recommendation  
**Recommendation:** Tricentis qTest  
**Status:** Preferred solution — pending commercial and technical validation

## Executive Summary

CornerMarket Grocers should select **Tricentis qTest as its preferred enterprise test-management platform**, subject to final vendor pricing, licensing confirmation, security review, and representative technical validation.

Three strategies were evaluated:

1. **Atlassian Expansion:** Jira Standard Cloud with SmartBear Zephyr Standard.
2. **Dedicated Platform:** Tricentis qTest.
3. **Dedicated Platform with Custom Reporting:** TestRail Enterprise.

qTest achieved the highest preliminary weighted contribution:

| Strategy | Preliminary Contribution |
|---|---:|
| **Tricentis qTest** | **63%** |
| Atlassian / Zephyr | 60% |
| TestRail Enterprise | 57% |

These results represent 85% of the evaluation weight. The remaining 15%, Total Cost of Ownership (TCO), remains pending because comparable vendor quotes have not been established.

qTest is recommended because of its dedicated test-management capabilities, proposed distributed automation architecture, reporting potential, and overall alignment with CornerMarket's enterprise testing objectives.

The recommendation prioritizes long-term capability, tester productivity, and operational sustainability rather than simply selecting the lowest estimated cost.

**Decision requested:** Approve qTest as the preferred solution for the next stage of commercial, security, and technical validation.

---

<details>
<summary><strong>1. Business Need and Desired Outcomes</strong></summary>

CornerMarket is a fictional multi-region grocery retailer with approximately 400–500 stores, customer-facing digital channels, store technology, supply-chain systems, and enterprise applications.

Four product teams support the environment:

- POS and Store Applications
- E-commerce and Mobile
- Inventory and Supply Chain
- Enterprise Applications and Data

The trade study identified these primary challenges:

| Business Challenge | Priority |
|---|---|
| Fragmented test management | High |
| Inconsistent enterprise reporting | High |
| Limited requirements-to-test traceability | High |
| Regression maintenance and duplication | High |
| Cross-system testing complexity | Critical |
| Limited AI-assisted testing practices | Medium |
| Inconsistent enterprise testing governance | High |

The selected platform should improve enterprise coordination, traceability, reporting, and execution while retaining useful existing automation and CI/CD investments.

</details>

<details>
<summary><strong>2. Recommended Solution and Decision Rationale</strong></summary>

### Preferred platform: Tricentis qTest

The proposed solution uses qTest as the central test-management platform while retaining CornerMarket's existing technology ecosystem.

| Component | Proposed Role |
|---|---|
| qTest Manager | Central test management |
| qTest Insights | QA reporting and visibility |
| qTest Launch / Automation Hosts | Proposed distributed execution and orchestration |
| Jira Standard Cloud | Existing requirements and defect workflows |
| Bitbucket Pipelines | Existing CI/CD |
| Existing automation frameworks | Continued test development and execution |
| Google Cloud / BigQuery | Enterprise reporting and analytics |

Required module entitlements and integration capabilities must be confirmed with Tricentis.

### Why qTest?

- Dedicated test-management capabilities.
- Requirements, test-case, execution, and defect traceability.
- Potential for centralized QA reporting.
- Documented distributed automation execution approach.
- Better alignment with a multi-team enterprise testing environment.
- Opportunity to retain existing automation frameworks.

### Supplemental qTest-versus-QMetry findings

The separate qTest-versus-QMetry comparison favored qTest based on the available comparative evidence and a hypothetical two-week tester evaluation.

The simulated tester feedback is illustrative only; it is not actual CornerMarket user research or collected pilot data.

Usability matters because a platform's capabilities deliver limited value if testers find the workflows inefficient or difficult to adopt.

</details>

<details>
<summary><strong>3. Weighted Evaluation Results</strong></summary>

The approved evaluation criteria and weights were:

| Criterion | Weight |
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

| Criterion | Zephyr | qTest | TestRail |
|---|---:|---:|---:|
| Usability and QA adoption | 4 | 4 | 3 |
| Test management and traceability | 4 | 4 | 4 |
| Reporting and enterprise visibility | 4 | 4 | 4 |
| Integration and architecture fit | 3 | 3 | 3 |
| Automation and execution | 3 | 4 | 3 |
| Governance, security, and compliance | 3 | 3 | 3 |
| TCO | Pending | Pending | Pending |
| Scalability and operational sustainability | 3 | 4 | 3 |
| **Weighted contribution** | **60%** | **63%** | **57%** |

The preliminary results are based on documented capabilities and scenario-specific analytical judgments, not completed product pilots.

qTest's advantage is primarily in automation and execution, and scalability. The TCO criterion remains unscored until comparable commercial information is available.

</details>

<details>
<summary><strong>4. Financial Assessment and TCO</strong></summary>

The three-year base-case internal labor estimates are:

| Strategy | Implementation Labor | Maintenance Labor | Total |
|---|---:|---:|---:|
| Zephyr | $13,200 | $24,960 | **$38,160** |
| qTest | $19,800 | $30,720 | **$50,520** |
| TestRail | $18,600 | $36,480 | **$55,080** |

These estimates use an illustrative internal labor rate of $75/hour.

TestRail has a preliminary subscription and reporting allowance of $54,720 over three years, producing a partial subtotal of $109,800 when combined with internal labor.

Zephyr and qTest require comparable vendor quotes. qTest's required module entitlements and named-versus-concurrent licensing must also be confirmed.

The scenario assumes that CornerMarket already has an operational Google Cloud and BigQuery reporting foundation. Only incremental consumption and vendor-specific integration costs should be attributed to each alternative.

**Financial conclusion:** Zephyr currently has the lowest estimated internal labor burden, but the available information does not establish the lowest overall TCO. qTest remains the preferred option based on its preliminary enterprise capability profile, subject to commercial validation.

</details>

<details>
<summary><strong>5. Implementation Strategy</strong></summary>

A phased rollout is recommended.

| Phase | Focus | Key Activities |
|---|---|---|
| 1. Vendor and architecture validation | Confirm suitability | Pricing, licensing, security, architecture, integrations |
| 2. Representative pilot | Prove feasibility | Test workflows, automation, Jira, CI/CD, reporting, tester feedback |
| 3. Enterprise rollout | Expand adoption | Onboard four teams, establish shared practices and governance |
| 4. Optimization | Improve sustainability | Review adoption, automation, reporting, maintenance, and future capabilities |

### Pilot exit criteria

The pilot should demonstrate:

- Requirements-to-test traceability.
- Manual and automated execution.
- Defect association and reporting.
- Representative CI/CD and automation integration.
- Hybrid execution feasibility.
- Useful QA reporting.
- Acceptable tester experience.

A successful pilot should precede production procurement and broad rollout.

</details>

<details>
<summary><strong>6. Governance, Security, and Operational Controls</strong></summary>

The recommended platform must operate within CornerMarket's enterprise security and governance framework.

| Area | Recommended Control |
|---|---|
| Identity and access | Enterprise identity integration and least privilege |
| Role management | Separate tester, administrator, and leadership permissions |
| Auditability | Confirm audit logging and retention capabilities |
| Data protection | Review sensitive test data and integration payloads |
| Integration security | Approved authentication and managed secrets |
| Automation execution | Restrict execution permissions and validate host security |
| Reporting | Apply appropriate access controls |
| Change management | Document platform and integration changes |
| AI-assisted testing | Human oversight and approved data handling |

Published product capabilities do not constitute security approval. CornerMarket must validate its actual security and compliance requirements before deployment.

</details>

<details>
<summary><strong>7. Risks and Mitigation</strong></summary>

| Risk | Mitigation |
|---|---|
| qTest licensing exceeds estimates | Obtain itemized 15- and 20-user quotes |
| Required modules are not included | Confirm Manager, Insights, Launch, and Automation Hosts |
| Integration effort is underestimated | Conduct representative pilot testing |
| Distributed execution adds infrastructure costs | Validate hosts, network, and support requirements |
| QA adoption is lower than expected | Involve testers in pilot and training |
| Reporting does not meet enterprise needs | Validate BigQuery integration and dashboards |
| API changes affect integrations | Document dependencies and establish monitoring |
| Security requirements are not satisfied | Complete security review before production |

**Decision gate:** If qTest fails a material security, technical, operational, or commercial requirement, CornerMarket should revisit the alternatives.

Zephyr remains a viable lower-labor alternative. TestRail remains viable if its commercial terms and custom reporting requirements demonstrate sufficient value.

</details>

<details>
<summary><strong>8. Success Measures</strong></summary>

The platform should be evaluated against measurable operational outcomes.

| Measure | Intended Outcome |
|---|---|
| QA adoption | Consistent usage across four teams |
| Requirements traceability | Improved coverage and testing visibility |
| Regression test reuse | Reduced duplication and maintenance |
| Automation visibility | Consistent execution reporting |
| Cross-system coverage | Better validation of critical workflows |
| Release readiness | Improved leadership decision support |
| Defect trends | Better visibility into recurring quality issues |
| Reporting reliability | Accurate and timely enterprise metrics |
| Maintenance effort | Sustainable operations |
| Tester satisfaction | Positive user experience |

Baselines should be established during the pilot. Improvement targets should follow measurement of current performance rather than unsupported assumptions.

</details>

<details>
<summary><strong>9. Assumptions and Limitations</strong></summary>

This recommendation is based on a fictional enterprise scenario developed for a technical-analysis portfolio project.

- CornerMarket, its organization, teams, and architecture are fictional.
- Vendor capabilities are based on available product information and comparative research.
- Weighted scores are analytical judgments, not product certification results.
- The qTest-versus-QMetry tester evaluation is simulated, not collected user feedback.
- Implementation and maintenance hours are illustrative planning estimates.
- Subscription prices and cloud consumption require confirmation.
- No actual CornerMarket proof of concept, procurement, security assessment, or production deployment has occurred.
- Environment-specific integration compatibility remains unverified.

These limitations define the confidence and appropriate use of the recommendation. They do not invalidate the comparative analysis.

</details>

---

## 10. Final Executive Decision

**Select Tricentis qTest as CornerMarket's preferred enterprise test-management platform and authorize the next stage of commercial, security, and technical validation.**

qTest provides the strongest preliminary overall fit for CornerMarket's enterprise testing objectives. Its dedicated test-management capabilities, proposed distributed automation architecture, and reporting potential support the long-term direction of the organization.

Before production procurement, CornerMarket should:

1. Confirm complete licensing and three-year commercial costs.
2. Validate required module and automation execution entitlements.
3. Complete security and architecture reviews.
4. Demonstrate representative Jira, CI/CD, automation, and reporting integrations.
5. Confirm that the platform meets QA usability and enterprise reporting expectations.

If these conditions are satisfied, qTest should proceed as the enterprise test-management platform.

**The objective is not simply to purchase a test-management product. It is to establish a more consistent, measurable, and sustainable enterprise testing capability.**