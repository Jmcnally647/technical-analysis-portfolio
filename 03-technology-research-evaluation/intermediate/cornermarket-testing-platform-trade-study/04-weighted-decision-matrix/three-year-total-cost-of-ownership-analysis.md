# CornerMarket Grocers
# Three-Year Total Cost of Ownership (TCO) Analysis

**Project:** Enterprise Test Management Platform Trade Study  
**Section:** 04 — Weighted Decision Matrix  
**Status:** Preliminary planning analysis — vendor pricing and environment validation pending  
**Planning horizon:** Three years  
**Currency:** USD

---

## 1. Purpose and Decision Context

This document evaluates the estimated three-year Total Cost of Ownership (TCO) for three enterprise test-management strategies:

1. **Atlassian Expansion:** Jira Standard Cloud with SmartBear Zephyr Standard.
2. **Dedicated Test Management Platform:** Tricentis qTest SaaS with distributed automation execution.
3. **Dedicated Platform with Custom Reporting:** TestRail Enterprise with a CornerMarket-managed reporting integration into Google Cloud and BigQuery.

The analysis considers more than subscription pricing. It includes:

- One-time implementation labor.
- Recurring platform administration and maintenance.
- Vendor subscriptions and licensing.
- Reporting integration and subscription costs.
- Incremental cloud infrastructure consumption.
- Long-term operational sustainability.

The estimates are planning assumptions, not vendor implementation commitments or actual CornerMarket expenditures. Public pricing references, calculated estimates, and quote-required costs are identified separately.

**Decision principle:** A lower subscription price does not necessarily produce the lowest three-year TCO. Implementation effort, integration ownership, recurring maintenance, user productivity, and long-term sustainability all contribute to the financial decision.

The TCO criterion in the weighted decision matrix remains **pending** until comparable vendor quotes and key operating assumptions are validated.

---

## 2. Enterprise Scenario and Common-Cost Assumptions

The model assumes CornerMarket already operates:

- Jira Standard Cloud, with an estimated enterprise population of 100–250 users.
- Google Cloud and an operational BigQuery environment.
- An enterprise reporting foundation supporting multiple departments and business metrics.
- Existing CI/CD pipelines and automation frameworks that should be retained where practical.
- A hybrid cloud and on-premises technology environment.

The QA population is projected as follows:

| Year | QA testers |
|---|---:|
| Year 1 | 15 |
| Year 2 | 20 |
| Year 3 | 20 |

### Shared Infrastructure Treatment

The model does not charge any strategy for creating Jira, Google Cloud, BigQuery, or the common enterprise reporting foundation from scratch.

However, each strategy must still account for vendor-specific reporting integration, data extraction, mapping, validation, and any incremental infrastructure consumption.

The existing BigQuery environment is an explicit scenario assumption based on CornerMarket's broader enterprise architecture. Google Workspace licensing alone does not establish that BigQuery is deployed.

### Incremental Versus Fully Loaded TCO

Two cost views should be retained:

**Incremental TCO — Primary Procurement Comparison**

Includes:
- New vendor subscriptions and application licenses.
- Implementation and recurring internal labor.
- Vendor-specific integration work.
- Incremental cloud consumption.
- Additional execution infrastructure or licensing.

**Fully Loaded TCO — Secondary Operational View**

Includes incremental TCO plus a reasonable allocation of shared enterprise platform and infrastructure costs.

Existing Jira and Google Cloud foundation costs should not be charged entirely to one alternative. Any shared-cost allocation must be applied consistently across all three strategies.

---

## 3. Cost Model Conventions

### Labor Rate Sensitivity

The same illustrative internal labor rates are used throughout the analysis.

| Scenario | Illustrative Labor Rate |
|---|---:|
| Low | $50/hour |
| Base | $75/hour |
| High | $100/hour |

These are planning rates for sensitivity analysis, not CornerMarket payroll data or contractor quotes.

### Estimate Interpretation

- **Low:** Relatively straightforward implementation or low-maintenance operating conditions.
- **Base:** Expected effort for a reasonably managed enterprise deployment.
- **High:** Greater integration complexity, troubleshooting, support demand, or change activity.

Work-package estimates are bottom-up planning assumptions, not vendor-published service-hour commitments.

### Maintenance Growth Assumption

Year 1 uses the estimated annual maintenance hours. Years 2 and 3 include a 10% allowance for the increase from 15 to 20 QA testers.

For steady annual maintenance estimates:

`Three-year maintenance hours = Annual hours × 3.2`

This represents Year 1 plus two years at 110% of the annual baseline.

The 10% allowance is a planning assumption, not a claim that maintenance effort scales directly with seat count.

---

## 4. One-Time Implementation Labor

### 4.1 Zephyr Standard

Assumptions:

- Jira Standard Cloud is already deployed.
- Zephyr is a separate Marketplace application.
- The applicable Jira population is estimated at 100–250 users.
- Existing automation frameworks and CI/CD remain in place.
- The enterprise BigQuery and reporting foundation already exists.

| Work Package | Low Hours | Base Hours | High Hours |
|---|---:|---:|---:|
| Requirements and implementation planning | 12 | 16 | 24 |
| Zephyr provisioning and configuration | 12 | 20 | 28 |
| Identity, permissions, and security | 8 | 12 | 16 |
| Jira workflows and integration configuration | 8 | 12 | 20 |
| Automation and test-result integration | 16 | 24 | 40 |
| Enterprise reporting integration | 24 | 40 | 64 |
| Testing and integration validation | 16 | 24 | 32 |
| QA training and transition | 8 | 12 | 16 |
| Project coordination and documentation | 12 | 16 | 24 |
| **Total Hours** | **116** | **176** | **264** |

| Scenario | Hours | Rate | Implementation Labor |
|---|---:|---:|---:|
| Low | 116 | $50 | $5,800 |
| Base | 176 | $75 | **$13,200** |
| High | 264 | $100 | $26,400 |

The 40-hour base reporting estimate covers Zephyr-specific data extraction, mapping, integration, and validation into the existing reporting foundation. It does not include building BigQuery or the common reporting environment.

### 4.2 Tricentis qTest

Assumptions:

- qTest SaaS is introduced as a dedicated test-management platform.
- Jira remains in place for requirements and defect workflows.
- qTest Launch and Automation Hosts are included in the proposed architecture, subject to package and licensing confirmation.
- Existing automation frameworks are retained.
- Execution spans cloud and on-premises environments.
- The enterprise BigQuery and reporting foundation already exists.

| Work Package | Low Hours | Base Hours | High Hours |
|---|---:|---:|---:|
| Requirements and implementation planning | 16 | 24 | 32 |
| qTest provisioning and configuration | 24 | 40 | 56 |
| Identity, permissions, and security | 12 | 16 | 24 |
| Jira workflows and integration configuration | 16 | 24 | 40 |
| Automation and distributed execution integration | 32 | 48 | 72 |
| Enterprise reporting integration | 24 | 40 | 56 |
| Testing and integration validation | 24 | 32 | 48 |
| QA training and transition | 12 | 16 | 24 |
| Project coordination and documentation | 16 | 24 | 32 |
| **Total Hours** | **176** | **264** | **384** |

| Scenario | Hours | Rate | Implementation Labor |
|---|---:|---:|---:|
| Low | 176 | $50 | $8,800 |
| Base | 264 | $75 | **$19,800** |
| High | 384 | $100 | $38,400 |

The base qTest implementation estimate is 88 hours, or $6,600 at the base labor rate, higher than Zephyr.

This reflects the proposed dedicated platform and distributed execution architecture. It is not, by itself, a judgment about value.

The 40-hour base reporting estimate covers qTest-specific data integration into the existing reporting foundation.

### 4.3 TestRail Enterprise with Custom Reporting

Assumptions:

- TestRail Enterprise is deployed as a hosted service.
- Jira remains in place for requirements and defect workflows.
- Existing automation frameworks and CI/CD remain in place.
- CornerMarket owns a proposed Python reporting integration using Cloud Run, Cloud Scheduler, BigQuery, and the existing reporting layer.
- The enterprise BigQuery and reporting foundation already exists.

| Work Package | Low Hours | Base Hours | High Hours |
|---|---:|---:|---:|
| Requirements and implementation planning | 16 | 24 | 32 |
| TestRail provisioning and configuration | 16 | 24 | 32 |
| Identity, permissions, and security | 8 | 12 | 16 |
| Jira workflows and integration | 12 | 20 | 32 |
| Automation and test-result integration | 20 | 32 | 48 |
| Custom enterprise reporting integration | 40 | 64 | 96 |
| Testing and integration validation | 24 | 32 | 48 |
| QA training and transition | 12 | 16 | 24 |
| Project coordination and documentation | 16 | 24 | 32 |
| **Total Hours** | **164** | **248** | **360** |

| Scenario | Hours | Rate | Implementation Labor |
|---|---:|---:|---:|
| Low | 164 | $50 | $8,200 |
| Base | 248 | $75 | **$18,600** |
| High | 360 | $100 | $36,000 |

The 64-hour base reporting estimate reflects development and validation of the TestRail-specific reporting pipeline. It does not include building the existing BigQuery platform.

---

## 5. Recurring Annual Maintenance Labor

Maintenance is estimated separately from initial implementation. These estimates represent CornerMarket's internal effort after the solution is operational.

| Recurring Work Package | Zephyr Low/Base/High | qTest Low/Base/High | TestRail Low/Base/High |
|---|---:|---:|---:|
| Platform administration | 16 / 24 / 32 | 16 / 24 / 32 | 12 / 16 / 24 |
| Identity, access, and permissions | 4 / 8 / 12 | 4 / 8 / 12 | 4 / 8 / 12 |
| Workflow and configuration upkeep | 4 / 8 / 12 | 4 / 8 / 12 | 4 / 8 / 12 |
| Automation integration and execution support | 8 / 16 / 24 | 28 / 44 / 72 | 12 / 20 / 32 |
| BigQuery/reporting integration upkeep | 12 / 20 / 32 | 12 / 20 / 32 | 40 / 64 / 96 |
| Validation and troubleshooting | 8 / 12 / 16 | 8 / 12 / 20 | 8 / 12 / 16 |
| Documentation, governance, and user support | 8 / 16 / 24 | 8 / 12 / 16 | 16 / 24 / 36 |
| **Total Annual Hours** | **60 / 104 / 152** | **80 / 128 / 196** | **96 / 152 / 228** |

The TestRail documentation, governance, and user-support estimate is 16 / 24 / 36 hours. This reconciles to the annual TestRail totals shown above.

### Maintenance Interpretation

**Zephyr**

Lowest estimated maintenance burden due to its Jira-centered operating model. However, reporting integrations and automation-result connections still require upkeep.

**qTest**

Higher estimated automation and execution support because the proposed architecture includes distributed hosts and agents across hybrid environments.

**TestRail**

Highest estimated reporting maintenance because CornerMarket owns the custom integration service, data mapping, monitoring, error handling, and changes to reporting requirements.

Vendor-hosted platform maintenance is distinct from customer-owned integration maintenance. A hosted platform may reduce infrastructure operations while leaving CornerMarket responsible for its own reporting code.

### Three-Year Maintenance Labor Cost

Calculation:

`Annual hours × 3.2 × corresponding labor rate`

| Strategy | Low | Base | High |
|---|---:|---:|---:|
| Zephyr | $9,600 | **$24,960** | $48,640 |
| qTest | $12,800 | **$30,720** | $62,720 |
| TestRail | $15,360 | **$36,480** | $72,960 |

Base-case annual maintenance at 15 QA testers:

| Strategy | Annual Hours | Approximate Weekly Effort |
|---|---:|---:|
| Zephyr | 104 | 2 hours |
| qTest | 128 | 2.5 hours |
| TestRail | 152 | 3 hours |

These are average planning allocations; actual demand will vary.

---

## 6. Three-Year Internal Labor Cost

This combines one-time implementation labor with three years of recurring maintenance labor.

| Strategy | Low | Base | High |
|---|---:|---:|---:|
| Zephyr | $15,400 | **$38,160** | $75,040 |
| qTest | $21,600 | **$50,520** | $101,120 |
| TestRail | $23,560 | **$55,080** | $108,960 |

Base-case breakdown:

| Strategy | Implementation Labor | Three-Year Maintenance Labor | Total Internal Labor |
|---|---:|---:|---:|
| Zephyr | $13,200 | $24,960 | **$38,160** |
| qTest | $19,800 | $30,720 | **$50,520** |
| TestRail | $18,600 | $36,480 | **$55,080** |

The base-case labor difference between Zephyr and TestRail is $16,920 over three years.

This is a meaningful operational difference, but it does not establish the lowest overall TCO. Subscription prices, productivity, and actual integration effort remain material.

---

## 7. Vendor Licensing and Reporting Subscription Costs

### 7.1 TestRail Enterprise — Public-Price Planning Baseline

A public TestRail Enterprise price reference reviewed during this analysis lists $78 per user per month with annual billing. This must be confirmed with the vendor or reseller before procurement.

| Year | QA Seats | Monthly Rate/User | Annual Subscription |
|---|---:|---:|---:|
| Year 1 | 15 | $78 | $14,040 |
| Year 2 | 20 | $78 | $18,720 |
| Year 3 | 20 | $78 | $18,720 |
| **Three-Year Total** | | | **$51,480** |

This calculation assumes every QA tester requires a paid seat. Role-based licensing, minimum commitments, discounts, and renewal terms must be confirmed.

### 7.2 Looker Studio Pro Reporting Assumption

The current planning assumption is:

`10 seats × $9/user/project/month = $90/month`

Annual cost:

`$90 × 12 = $1,080`

Three-year planning allowance:

`$1,080 × 3 = $3,240`

This is a planning assumption, not a confirmed CornerMarket entitlement or vendor quote. Confirm whether an applicable enterprise subscription already exists or an incremental charge is required.

### 7.3 TestRail Known-Cost Subtotal

| Component | Three-Year Base Amount |
|---|---:|
| Implementation and maintenance labor | $55,080 |
| TestRail Enterprise subscription | $51,480 |
| Looker Studio Pro planning assumption | $3,240 |
| **Known Subtotal Before Incremental Cloud Consumption** | **$109,800** |

This is a partial planning subtotal. It excludes incremental cloud consumption, additional licensing or support charges, and commercial pricing adjustments.

### 7.4 qTest — Quote Required

A comparable direct quote has not been obtained.

A public AWS Marketplace listing surfaced package-specific prices for a 10-user qTest Enterprise AI offering:

- $22,900 annually for a named-user package.
- $38,200 annually for a concurrent-user package.

These listings are not equivalent to a direct quote for CornerMarket's proposed configuration and must not be scaled linearly to estimate 15- or 20-user pricing.

Request itemized quotes for:

- 15 and 20 named users.
- 15 and 20 concurrent users.
- qTest Manager, Insights, and Launch entitlements.
- Automation Hosts and additional execution/platform licensing.
- Support, renewal, and multi-year contract terms.

Do not assume concurrent licensing is cheaper or that all required modules are included.

### 7.5 Zephyr Standard — Quote Required

Zephyr Standard is a separate Marketplace application.

The required quote must reflect the applicable Jira Cloud population, estimated at 100–250 users, rather than only the 15–20 QA testers.

Confirm:

- Exact Jira user tier and applicable annual price.
- Standard edition features and required add-ons.
- Renewal pricing and annual increases.
- Support and service entitlements.
- Required integration features.

### 7.6 License Cost Comparison Status

| Strategy | Three-Year License/Reporting Amount | Status |
|---|---:|---|
| Zephyr | Pending quote | Jira population-based pricing required |
| qTest | Pending quote | Comparable named/concurrent and module quote required |
| TestRail | $54,720 planning baseline | Public-price reference plus reporting assumption; verify commercially |

A missing quote is not a zero-cost item. It remains an unresolved input.

---

## 8. Incremental Google Cloud Consumption Sensitivity

The enterprise Google Cloud and BigQuery foundation already exists. The cost model therefore considers only incremental consumption attributable to the testing and reporting workload.

Actual charges depend on billing arrangements, region, existing free-tier consumption, query design, data retention, logging volume, and BigQuery pricing model.

The following scenarios are illustrative sensitivity tests, **not forecasts** of CornerMarket's actual usage.

### 8.1 Illustrative Workload Scenarios

| Input | Low | Base | High |
|---|---:|---:|---:|
| Incremental BigQuery query processing/month | 0.5 TiB | 2 TiB | 5 TiB |
| Incremental logical storage | 10 GiB | 50 GiB | 100 GiB |
| Incremental Cloud Logging ingestion/month | 5 GiB | 20 GiB | 50 GiB |
| Cloud Run processing time/month | 10 hours | 30 hours | 60 hours |
| Cloud Run sensitivity configuration | 1 vCPU / 1 GiB | 1 vCPU / 1 GiB | 1 vCPU / 1 GiB |
| Cloud Scheduler jobs | 1 | 1 | 1 |

### 8.2 Illustrative BigQuery Query and Storage Calculation

For a conservative sensitivity calculation, assume the enterprise's applicable free query allowance has already been consumed by other workloads.

The illustrative calculation uses:
- $6.25/TiB for on-demand query processing.
- $0.01/GiB-month for logical storage.

These are planning reference rates and must be verified against current Google Cloud pricing, region, and storage model.

| Scenario | Query Processing | Storage | Monthly Subtotal |
|---|---:|---:|---:|
| Low | 0.5 × $6.25 = $3.13 | 10 × $0.01 = $0.10 | **$3.23** |
| Base | 2 × $6.25 = $12.50 | 50 × $0.01 = $0.50 | **$13.00** |
| High | 5 × $6.25 = $31.25 | 100 × $0.01 = $1.00 | **$32.25** |

This calculation does not deduct any remaining enterprise free-tier allowance. It assumes the stated storage is incremental billable logical storage.

### 8.3 Other Google Cloud Components

The illustrative Cloud Run durations, one Scheduler job, and logging volumes may fall within published free allowances, depending on region, billing account, and whether other enterprise workloads have consumed those allowances.

Secret Manager usage is also consumption-based.

Free allowances must not be treated as guaranteed available capacity if other enterprise workloads already consume them.

### 8.4 Three-Year BigQuery Sensitivity

Assuming constant monthly usage for 36 months:

| Scenario | Monthly Estimate | Three-Year Estimate |
|---|---:|---:|
| Low | $3.23 | **$116.28** |
| Base | $13.00 | **$468.00** |
| High | $32.25 | **$1,161.00** |

These figures cover only the illustrative BigQuery query-and-storage workload. They are not a complete cloud bill and exclude networking, additional services, and any non-free Cloud Run, Scheduler, Logging, or Secret Manager usage.

The cloud usage should be measured in a representative pilot or estimated from existing enterprise billing and workload data.

### 8.5 Attribution Across Strategies

All three strategies require vendor-specific data integration into the common enterprise reporting environment.

The BigQuery query-and-storage sensitivity is therefore a shared reporting workload allowance, not a TestRail-only charge.

TestRail's proposed Python/Cloud Run/Scheduler service may have service-specific compute and telemetry. Its more significant cost distinction in this model is the internal engineering and maintenance effort required to own the custom reporting pipeline.

---

## 9. Preliminary Three-Year TCO Comparison

### 9.1 Known and Pending Costs

| Cost Component | Zephyr | qTest | TestRail |
|---|---:|---:|---:|
| Base implementation labor | $13,200 | $19,800 | $18,600 |
| Three-year base maintenance labor | $24,960 | $30,720 | $36,480 |
| **Three-year internal labor** | **$38,160** | **$50,520** | **$55,080** |
| Three-year license | Quote required | Quote required | $51,480 planning baseline |
| Reporting subscription | Confirm incremental cost | Confirm incremental cost | $3,240 planning assumption |
| Shared BigQuery usage | Usage-dependent | Usage-dependent | Usage-dependent |
| Vendor-specific cloud consumption | Validate | Validate | Validate |
| **Current Status** | **Partial** | **Partial** | **Partial** |

### 9.2 TestRail Partial Monetary Subtotal

| Component | Three-Year Amount |
|---|---:|
| Internal labor | $55,080 |
| TestRail Enterprise subscription | $51,480 |
| Looker Studio Pro planning assumption | $3,240 |
| **Partial Subtotal** | **$109,800** |

If the base BigQuery sensitivity of $468 is fully incremental and attributable, the illustrative subtotal becomes $110,268.

This remains a sensitivity calculation, not a final quote-based TCO.

### 9.3 Why a Final Three-Way Ranking Is Not Yet Valid

Zephyr and qTest license costs are unresolved.

qTest module entitlements and named/concurrent options require clarification. Zephyr's Jira user tier must be quoted. TestRail's public price and reporting subscription assumptions require commercial confirmation.

A final ranking now would conflate known costs with missing information. The appropriate approach is to retain the known labor baseline and mark unresolved inputs as pending.

---

## 10. Financial and Operational Risks

| Risk | Affected Strategy | Potential Effect | Validation or Mitigation |
|---|---|---|---|
| Jira population-based app pricing | Zephyr | License may exceed QA-seat-based expectations | Obtain quote for 100–250 Jira users |
| Module and execution entitlements | qTest | Launch, Insights, or Automation Hosts may add cost | Obtain itemized quote and entitlement confirmation |
| Named versus concurrent licensing | qTest | Different commercial and operational trade-offs | Quote both for 15 and 20 users |
| Custom reporting ownership | TestRail | Ongoing engineering and maintenance effort | Validate ownership, monitoring, support, and change process |
| API limits or changes | All integrations | Pipeline failures or rework | Validate limits, pagination, retries, and version-change policy |
| Incremental cloud consumption | All | Actual charges may differ from sensitivity estimates | Use representative data and billing information |
| User growth | All | Additional seats and support effort | Confirm growth and renewal tiers |
| Implementation complexity | All | Labor estimates may be exceeded | Validate through representative pilot |
| Productivity and adoption | All | Lower adoption reduces realized value | Measure adoption and tester experience |

---

## 11. Implications for the Weighted Decision Matrix

The approved weighted decision matrix assigns 15% to Total Cost of Ownership.

The TCO criterion should remain **unscored** until comparable pricing and operating assumptions are available.

Current conclusions:

1. Zephyr has the lowest estimated internal labor burden in the base case.
2. qTest has higher labor estimates than Zephyr, primarily due to dedicated-platform and distributed-execution support.
3. TestRail has the highest estimated internal labor burden, primarily due to custom reporting ownership and maintenance.
4. TestRail has a public subscription-price reference, but its overall TCO is not established until commercial terms and cloud usage are validated.
5. Zephyr and qTest should not be penalized for quote-required pricing. Missing data is not evidence of higher or lower cost.
6. Productivity, automation orchestration, traceability, reporting quality, and operational sustainability must be considered alongside direct costs.

### Base-Case Three-Year Internal Labor Comparison

| Strategy | Three-Year Internal Labor |
|---|---:|
| Zephyr | $38,160 |
| qTest | $50,520 |
| TestRail | $55,080 |

These are labor estimates only and should not be entered as subscription-inclusive TCO.

### Recommended Scoring Approach

When quotes arrive, calculate:

`Three-year incremental TCO = implementation labor + recurring maintenance labor + three-year licenses + incremental reporting costs + incremental cloud/hosting costs + other required incremental costs`

The cost score should reflect both total cost and value delivered, consistent with the approved balanced-value approach.

A more expensive option may still be justified if it produces demonstrable productivity, capability, or sustainability benefits.

---

## 12. Vendor Quote and Validation Checklist

### Zephyr

- [ ] Obtain quote for applicable 100–250 Jira Cloud user tier.
- [ ] Confirm Standard edition features and required add-ons.
- [ ] Confirm annual renewal pricing and increases.
- [ ] Confirm support and integration entitlements.
- [ ] Validate representative automation-result and reporting integrations.

### qTest

- [ ] Obtain quotes for 15 and 20 named users.
- [ ] Obtain quotes for 15 and 20 concurrent users.
- [ ] Itemize Manager, Insights, Launch, and Automation Hosts.
- [ ] Confirm distributed execution and hybrid-environment licensing.
- [ ] Confirm support, renewal, and multi-year terms.
- [ ] Validate representative execution and reporting integrations.

### TestRail

- [ ] Confirm Enterprise pricing for 15 and 20 users.
- [ ] Confirm SSO, audit, approvals, versioning, and reporting entitlements.
- [ ] Confirm renewal pricing, minimum seats, and discounts.
- [ ] Validate API limits and integration requirements.
- [ ] Confirm whether Looker Studio Pro is incremental.

### Shared Technical and Financial Validation

- [ ] Confirm incremental BigQuery query volume and storage.
- [ ] Confirm whether free-tier allowances are already consumed.
- [ ] Confirm Cloud Run, Scheduler, Logging, and Secret Manager usage.
- [ ] Confirm networking and cross-region data transfer.
- [ ] Confirm internal maintenance ownership and available skills.
- [ ] Validate estimates through a representative pilot or implementation discovery.

---

## 13. Sources and Pricing References

Public pricing references to verify before procurement:

- [TestRail pricing](https://www.testrail.com/pricing/) — public Enterprise price reference used for planning; verify current commercial terms.
- [Tricentis qTest](https://www.tricentis.com/products/qtest) — product and commercial information; direct quote required.
- [Atlassian Marketplace](https://marketplace.atlassian.com/) — locate the current SmartBear Zephyr Standard listing and obtain pricing for the applicable Jira Cloud tier.
- [Google Cloud BigQuery pricing](https://cloud.google.com/bigquery/pricing)
- [Google Cloud Run pricing](https://cloud.google.com/run/pricing)
- [Google Cloud Scheduler pricing](https://cloud.google.com/scheduler/pricing)
- [Google Cloud Observability pricing](https://cloud.google.com/products/observability/pricing)
- [Google Cloud Secret Manager pricing](https://cloud.google.com/secret-manager/pricing)

Pricing may change and may vary by region, billing arrangement, edition, contract, and usage. Public pricing pages are not substitutes for vendor quotes.

---

## 14. Final Assessment

This analysis establishes a comparable internal labor baseline for all three strategies and a partial subscription baseline for TestRail.

It also provides a transparent method for considering incremental cloud consumption without charging any strategy for the existing enterprise reporting foundation.

**No final TCO winner should be declared yet.**

The decisive remaining inputs are:

- Zephyr commercial pricing.
- qTest commercial pricing and module entitlements.
- Confirmation of TestRail pricing and reporting entitlements.
- Representative estimates of incremental cloud usage.
- Validation of internal maintenance assumptions.

The TCO criterion remains pending in the weighted decision matrix until these inputs are validated.