# Technology Research & Evaluation Report
## CornerMarket Grocers — Enterprise Test Management Platform Trade Study

**Project:** Project 07 — Enterprise Technology Research & Evaluation  
**Evaluation Level:** Intermediate  
**Document Status:** Draft for Review  
**Organization:** CornerMarket Grocers (consumer-facing brand: The Corner Market)

---

## 1. Purpose and Evaluation Objectives

This report evaluates three enterprise strategies for improving test management, automation coordination, traceability, and reporting across CornerMarket Grocers' four product teams.

The organization currently uses Jira for defect tracking, Confluence for documentation, Bitbucket for source control, and Bitbucket Pipelines for CI/CD and automated test execution. Testing practices and reporting capabilities vary by team. There is no dedicated enterprise test management platform.

The objective is to establish a centralized testing-management capability while preserving existing development frameworks, supporting the hybrid technology environment, and improving enterprise-wide visibility into software quality.

The evaluation considers:

- Usability and QA personnel adoption.
- Enterprise reporting and management oversight.
- Integration with existing tools and architecture.
- Requirements-to-test traceability.
- Automation and distributed execution capabilities.
- Governance, security, and auditability.
- Implementation complexity and total cost of ownership (TCO).

The evaluation does not assume that a test management platform will replace existing automation frameworks, CI/CD pipelines, databases, or analytics infrastructure.

## 2. Existing Technology Environment

CornerMarket's current technology environment provides a foundation for integrating an enterprise test management platform.

| Technology | Existing purpose |
|---|---|
| Jira | Work management, requirements-related work items, and defect tracking |
| Confluence | Documentation and knowledge management |
| Bitbucket | Source control and repository management |
| Bitbucket Pipelines | CI/CD and automated test execution |
| JUnit 5 | Java unit testing |
| REST Assured | Java API testing |
| Playwright | TypeScript browser and UI automation |
| pytest | Python testing |
| Apache JMeter | Load and performance testing |
| Grafana k6 | Scripted load and performance testing |
| Google Cloud | Primary public cloud environment |
| PostgreSQL | Relational application data |
| BigQuery | Proposed enterprise analytics and reporting foundation |
| Python | Data processing, integration, and analytics |

The enterprise maintains a hybrid environment that includes Google Cloud services, on-premises infrastructure, and store-level operational systems.

The selected platform must accommodate distributed product teams and testing activities that span cloud-hosted and on-premises systems.

Existing testing frameworks and CI/CD tools are retained as part of the target environment.

## 3. Evaluated Enterprise Strategies

Three distinct strategies were selected for evaluation.

### Strategy 1 — Expand the Existing Atlassian Ecosystem

**Proposed solution:** Jira + SmartBear Zephyr

This strategy extends CornerMarket's existing Atlassian environment by introducing SmartBear Zephyr as the enterprise test management capability.

Zephyr provides test case management, test planning, execution tracking, traceability, and reporting within the Jira environment.

Potential advantages include:

- Close alignment with existing Jira workflows.
- Reduced need to introduce a separate test-management system of record.
- Requirements, defects, and test cases can be associated within the existing work-management ecosystem.
- Cross-project reporting and visibility.
- Reduced organizational disruption for teams already familiar with Jira.

Potential limitations include:

- Additional Zephyr licensing and possible Jira subscription-tier implications.
- Product capabilities vary by Zephyr edition.
- Enterprise reporting requirements must be validated against the selected edition.
- The organization remains closely coupled to the Atlassian ecosystem.
- Integration with existing automation frameworks and Bitbucket Pipelines must be validated rather than assumed.

**Important product distinction:** Zephyr is selected for this strategy because it addresses test management. Bamboo is not included as an alternative because CornerMarket already uses Bitbucket Pipelines for CI/CD and automated test execution. Introducing Bamboo would create unnecessary overlap.

**Evaluation consideration:** Confirm the appropriate Zephyr edition, Jira compatibility, cross-project reporting capabilities, and total incremental licensing cost.

### Strategy 2 — Implement a Dedicated Enterprise Test Management Platform

**Primary candidate:** Tricentis qTest  
**Comparison candidate:** QMetry Test Management

This strategy introduces a standalone enterprise test management platform integrated with Jira, Bitbucket Pipelines, and existing testing frameworks.

Both products provide centralized test management, test case organization, execution tracking, traceability, reporting, and integration capabilities.

#### 2.1 Tricentis qTest

qTest provides centralized test management and additional capabilities for coordinating automated test execution.

Relevant capabilities include:

- Centralized test case and test execution management.
- Requirements and defect traceability through Jira integration.
- Test automation result integration.
- Automation scheduling and distributed execution through qTest Launch and Automation Hosts.
- Cross-project reporting through qTest Insights.
- Custom dashboards and reporting.
- Portfolio-level visibility into test progress, quality, coverage, and defects.

qTest Insights includes predefined analysis dashboards, portfolio reports, custom reporting, and viewer/editor access controls.

qTest Launch provides centralized scheduling and distribution of automated test jobs across registered automation hosts and agents.

These capabilities are relevant to CornerMarket's distributed product teams and hybrid infrastructure.

**Integration considerations:**

- Jira integration supports requirements and defect synchronization.
- qTest provides APIs, SDKs, and automation integration options.
- Existing JUnit-based test results and other automation frameworks require integration validation.
- Bitbucket Pipelines should be evaluated for API-based or custom result submission rather than assumed to have a native integration.
- Playwright, pytest, JMeter, and k6 result ingestion must be demonstrated or validated through supported formats, adapters, or custom integration.

**Potential limitations:**

- Commercial licensing and feature entitlements require vendor confirmation.
- qTest Launch and associated automation capabilities may depend on the purchased package.
- Advanced reporting customization and portfolio configuration require administrative effort.
- Integration with existing pipelines and non-native frameworks may require engineering work.
- Product usability and performance should be validated with representative CornerMarket workflows.

#### 2.2 QMetry Test Management

QMetry provides a standalone test management platform with capabilities for test case management, execution, traceability, governance, integrations, and reporting.

Relevant capabilities include:

- Centralized test case and test suite management.
- Requirements and defect traceability.
- Test execution tracking.
- Jira and Azure DevOps integrations.
- Automation Agent capabilities.
- REST APIs and integration support.
- Audit and change history.
- Reporting and dashboard capabilities.
- Test asset versioning and cross-project sharing.

QMetry offers a broad set of APIs and enterprise integration capabilities. Its Cloud documentation identifies API support for requirements, test cases, test suites, reports, issues, and automation.

**Integration considerations:**

- Jira integration supports requirements and defect workflows.
- QMetry provides REST APIs for external integrations.
- Automation Agent capabilities are available through its applicable Enterprise package.
- Advanced reporting features, including custom dashboards and advanced query reporting, have Enterprise+ package dependencies.
- Bitbucket Pipelines and CornerMarket's existing frameworks require integration validation.
- Custom reporting integration with BigQuery may be feasible through the APIs but requires validation of API capacity and data access.

**Potential limitations:**

- Advanced reporting and analytics may require additional package entitlements.
- Cloud API usage is subject to documented request limits.
- Automation execution capabilities and licensing must be confirmed.
- The usability and learning curve should be evaluated with actual QA personnel.
- The smaller available review sample makes general user-satisfaction comparisons less conclusive.

#### 2.3 qTest and QMetry — Usability and Adoption Considerations

Usability is a material enterprise selection criterion because the platform will be used regularly by QA personnel across four product teams.

A platform that provides extensive capabilities but introduces unnecessary friction can reduce productivity, adoption, and consistency.

Available G2 review data provides directional evidence:

| Review measure | qTest | QMetry |
|---|---:|---:|
| Overall rating | 4.3/5 | 3.9/5 |
| Review count | 104 | 38 |
| Ease of use | 8.6/10 | 7.4/10 |
| Ease of setup | 8.3/10 | 8.4/10 |
| Quality of support | 8.6/10 | 8.5/10 |
| Meets requirements | 8.6/10 | 8.3/10 |

Source: G2 product review and comparison data.

These figures should be treated as directional indicators, not controlled performance measurements. Review populations differ in size and organizational composition, and neither product has been tested by CornerMarket personnel.

The available evidence suggests a usability advantage for qTest, while QMetry remains a credible enterprise alternative with strong governance and integration capabilities.

**Proposed validation approach:**

Conduct a simulated two-week evaluation with representative QA personnel from all four product teams.

The evaluation should examine:

- Test case creation and organization.
- Requirements and defect traceability.
- Daily test execution workflows.
- Test evidence and defect association.
- Automation result integration.
- Cross-team reporting.
- Learning curve and ease of navigation.
- User satisfaction and workflow efficiency.

The pilot should evaluate both platforms using equivalent scenarios and documented acceptance criteria.

The objective is to determine whether the usability advantage indicated by review evidence is reflected in practical CornerMarket workflows.

### Strategy 3 — Cost-Conscious Dedicated Platform with Custom Enterprise Reporting

**Proposed solution:** TestRail Enterprise + custom Google Cloud reporting integration

This strategy introduces TestRail Enterprise as the dedicated test management platform while using CornerMarket's existing Google Cloud environment to build a customized executive reporting architecture.

TestRail provides centralized test case management, test plans, execution tracking, defect and requirements integrations, reporting, and REST API access.

Enterprise capabilities include:

- Single sign-on and multi-factor authentication.
- Audit logging.
- Test case versioning and review/approval workflows.
- Cross-project reporting.
- Advanced role and administrative controls.
- Increased API limits and storage allocation.
- Priority support.

TestRail's native reporting supports test management and cross-project visibility. However, CornerMarket's desired executive reporting suite may require additional data aggregation, KPI standardization, and custom visualizations.

#### 3.1 Proposed Custom Reporting Architecture

CornerMarket already uses Python and Google Cloud, making a custom reporting integration a feasible extension of its existing technology environment.

The proposed architecture is:

**TestRail Enterprise → REST API → Python Integration Service → Google BigQuery → Google Data Studio Pro**

Supporting components:

| Component | Responsibility |
|---|---|
| TestRail REST API | Retrieve test cases, runs, results, milestones, and related information |
| Python | Extract, validate, transform, and standardize reporting data |
| Google Cloud Run | Execute Python integration workloads |
| Cloud Scheduler | Schedule recurring data extraction and processing |
| BigQuery | Store consolidated reporting datasets and historical trends |
| Data Studio Pro | Deliver interactive enterprise dashboards |
| Secret Manager | Protect API credentials and integration secrets |
| Cloud Logging / Monitoring | Monitor integration execution and failures |

This architecture leverages existing organizational technology rather than introducing another major reporting platform.

#### 3.2 Executive Reporting Capabilities

The proposed reporting solution should provide leadership with consistent enterprise-wide visibility into testing and release quality.

Potential executive KPIs include:

- Release readiness and testing completion.
- Test execution progress.
- Test pass/failure trends.
- Requirements-to-test coverage.
- Defect severity and aging.
- Regression testing coverage.
- Cross-team quality trends.
- Automation coverage and execution results.
- Production defect leakage.
- Cross-system testing status.

Reporting definitions, data ownership, and validation rules must be standardized across product teams.

The architecture should distinguish between test-management records and actual automation execution results. TestRail will not replace JUnit, Playwright, pytest, JMeter, k6, or Bitbucket Pipelines.

#### 3.3 Data Studio Pro Licensing

Google Data Studio Pro is selected as the proposed executive reporting and dashboard environment.

The current published rate is $9 per user, per Google Cloud project, per month.

CornerMarket's proposed allocation is ten seats for executive leadership and their immediate reports.

| Licensing detail | Proposed allocation |
|---|---:|
| Data Studio Pro seats | 10 |
| Monthly rate per seat | $9 |
| Monthly subscription | $90 |
| Annual subscription | $1,080 |

This is a separate reporting subscription cost and should be included in the TestRail strategy's TCO.

BigQuery storage, query processing, Cloud Run execution, scheduling, logging, and other cloud consumption costs remain separate.

The Pro tier is included in the proposed baseline rather than assuming the no-cost self-service tier is sufficient for enterprise governance and administration.

#### 3.4 Potential Advantages

- Uses existing Google Cloud and Python capabilities.
- Provides flexibility in executive KPI definitions and dashboard design.
- Leverages BigQuery as the centralized analytics foundation.
- Provides a defined ten-seat executive reporting audience.
- Avoids introducing a separate commercial enterprise BI platform.
- Allows the organization to tailor reporting to its operational and leadership requirements.

#### 3.5 Potential Limitations

- Requires custom integration development and testing.
- Requires ongoing maintenance and operational ownership.
- Reporting accuracy depends on standardized source data and KPI definitions.
- API limitations and data extraction frequency must be considered.
- Custom dashboards do not replace native test-management governance.
- Additional engineering effort may offset some of the licensing savings.

The strategy's cost advantage must therefore be evaluated using total cost of ownership rather than platform subscription price alone.

## 4. Comparative Capability Assessment

The following comparison summarizes the principal differences among the three strategies.

| Evaluation area | Atlassian + Zephyr | Dedicated qTest / QMetry | TestRail + Custom GCP |
|---|---|---|---|
| Centralized test management | Yes | Yes | Yes |
| Jira integration | Native ecosystem alignment | Supported integration | Supported integration |
| Requirements traceability | Yes | Yes | Yes, through integrations |
| Cross-project reporting | Edition dependent | Built-in capabilities; package dependent | Custom reporting plus native reports |
| Executive dashboard customization | Jira/Zephyr capabilities | qTest Insights / QMetry reporting | Custom Data Studio Pro dashboards |
| Automation integration | Requires validation | APIs, agents, and supported integrations | API and custom integration |
| Distributed execution | Existing pipelines remain; validate Zephyr capabilities | qTest Launch / QMetry Automation Agent capabilities | Existing pipelines and frameworks remain |
| Hybrid environment support | Integration dependent | Integration and execution configuration dependent | Custom architecture and integration |
| Governance and audit | Edition dependent | Strong enterprise capabilities | TestRail Enterprise capabilities plus GCP controls |
| Custom development effort | Low to moderate | Moderate | Moderate to high |
| Additional reporting investment | Zephyr/Jira licensing and configuration | Package and configuration dependent | Data Studio Pro plus custom engineering |
| Vendor pricing transparency | Requires edition and seat validation | Requires vendor quote | Requires vendor quote and cloud estimates |

This table is a qualitative research comparison, not the final weighted decision matrix.

## 5. Integration and Architecture Considerations

All three strategies must integrate with the existing CornerMarket environment without requiring wholesale replacement of established development and testing technologies.

### 5.1 Existing Framework Preservation

The selected platform must support continued use of:

- JUnit 5.
- REST Assured.
- Playwright.
- pytest.
- Apache JMeter.
- Grafana k6.

The platform should collect, associate, and report test results where supported.

It should not be assumed that every framework has a native connector or that the test management platform executes the tests itself.

Integration methods may include:

- Standardized result formats.
- Supported automation agents.
- API-based result submission.
- CI/CD integration.
- Custom adapters or transformation services.

The final integration design should identify native connectors separately from custom-developed integration.

### 5.2 Bitbucket Pipelines

Bitbucket Pipelines remains CornerMarket's established CI/CD platform.

The selected solution should receive test execution results without requiring migration to another CI/CD product.

Any integration involving Bitbucket Pipelines should be validated through supported APIs, standard result formats, or custom integration.

### 5.3 Hybrid Infrastructure

Testing must account for applications and services distributed across Google Cloud, on-premises systems, and store-level infrastructure.

The platform should support the organization's execution model, including distributed agents or hosts where necessary.

Cross-system testing must validate complete business workflows rather than only individual application components.

### 5.4 Enterprise Analytics

The organization should maintain a consistent reporting data model regardless of the selected test management platform.

BigQuery remains the proposed enterprise analytics foundation.

The extent of custom integration will vary depending on the selected platform's native reporting and export capabilities.

## 6. Cost and Total Cost of Ownership Considerations

A fair comparison must include more than initial licensing.

The following categories will be used in the final cost evaluation:

| Cost category | Zephyr strategy | qTest / QMetry strategy | TestRail strategy |
|---|---|---|---|
| Platform licensing | Zephyr edition and Jira implications | Vendor licensing and package entitlements | TestRail Enterprise |
| Reporting licensing | Existing Jira/Zephyr reporting or applicable add-ons | Native reporting and applicable package costs | Data Studio Pro — $1,080/year |
| Integration development | Configuration and connector work | Framework and pipeline integration | Custom Python/GCP reporting integration |
| Cloud operations | Existing environment; incremental costs as needed | Existing environment; incremental costs as needed | Cloud Run, Scheduler, BigQuery, logging |
| Administration | Jira/Zephyr administration | Dedicated platform administration | TestRail and reporting administration |
| Ongoing maintenance | App and integration maintenance | Integration and platform maintenance | Custom code, API, dashboard, and data maintenance |
| Training and adoption | Jira/Zephyr workflow training | Platform onboarding and training | TestRail and reporting workflow training |

Vendor pricing for the evaluated enterprise packages must be confirmed before the final financial comparison.

Previously published or historical pricing should not be treated as a current enterprise quote.

The TestRail reporting architecture should be estimated using initial development effort, recurring cloud consumption, and ongoing engineering support.

The qTest and QMetry strategies should be evaluated using the exact package entitlements required for reporting, automation, execution, and governance.

The Zephyr strategy must account for its selected edition and any required Jira plan adjustments.

## 7. Key Risks and Validation Requirements

| Risk | Impact | Required validation |
|---|---|---|
| Licensing and package assumptions | Unexpected cost or unavailable capabilities | Obtain vendor quotes and feature-entitlement confirmation |
| Framework integration gaps | Manual work or incomplete reporting | Demonstrate result ingestion for representative frameworks |
| Bitbucket Pipelines integration | Additional engineering effort | Validate API and pipeline integration |
| Reporting limitations | Insufficient executive visibility | Demonstrate required KPIs and cross-project reporting |
| User adoption | Reduced productivity and inconsistent use | Conduct representative usability evaluation |
| Custom integration maintenance | Increased TCO | Estimate development, support, and operational ownership |
| API constraints | Delayed or incomplete data synchronization | Validate request limits, batching, and refresh requirements |
| Inconsistent KPI definitions | Misleading enterprise reporting | Establish enterprise reporting standards and data ownership |
| Hybrid execution complexity | Incomplete testing coverage | Validate distributed execution across cloud and on-premises environments |

## 8. Preliminary Research Findings

The research identifies three viable strategies with different architectural and operational trade-offs.

**Atlassian + Zephyr** offers the closest alignment with CornerMarket's current work-management environment. It may minimize the need for a separate test-management system, but the selected edition and enterprise reporting capabilities require validation.

**Dedicated qTest / QMetry** provides a more distinct enterprise test-management capability. qTest has a particularly relevant advantage in documented cross-project reporting and distributed automation scheduling. QMetry offers strong governance, APIs, and enterprise integration capabilities, although advanced reporting and API limits require careful package and architecture validation.

**TestRail Enterprise + Custom Google Cloud Reporting** offers a flexible approach that leverages existing Python and Google Cloud capabilities. Its reporting architecture can be tailored to executive requirements, but the custom engineering and maintenance effort must be reflected in TCO.

### Preliminary Candidate Position

Tricentis qTest is the leading candidate within the dedicated-platform strategy based on the current research into usability, adoption indicators, native reporting, and distributed execution capabilities.

This is a preliminary research position, not a final procurement decision.

The final selection must consider the weighted decision criteria, verified vendor capabilities, integration testing, commercial proposals, and user evaluation results.

## 9. Conclusion and Next Steps

The technology research establishes three credible enterprise strategies for CornerMarket Grocers.

The next phase will translate the research findings into a weighted decision matrix using business priorities, technical requirements, and enterprise operating considerations.

The decision matrix will evaluate the relative importance of usability, reporting, integration, governance, automation, scalability, and TCO.

The final executive recommendation will identify the preferred strategy, supporting rationale, implementation considerations, risks, and proposed next steps.

---

## Research Sources

The following vendor documentation and research sources informed this evaluation. Product capabilities and pricing should be reconfirmed during procurement.

### SmartBear Zephyr
- [SmartBear Zephyr Product Overview](https://smartbear.com/product/zephyr/)
- [Zephyr Product Comparison](https://support.smartbear.com/zephyr/docs/cloud/zephyr-squad-to-zephyr-upgrade-guide/product-comparison/)

### Tricentis qTest
- [qTest 2026.8 Documentation](https://docs.tricentis.com/qtest-latest/index.htm)
- [qTest Insights and Reporting](https://docs.tricentis.com/qtest-2026.8/content/insights/insights.htm)
- [qTest Prebuilt Reports](https://docs.tricentis.com/qtest-2026.8/content/insights/prebuilt_reports.htm)
- [qTest Automation Scheduling](https://docs.tricentis.com/qtest-2026.8/content/launch/overview/test_automation_scheduling_quick_start_guide.htm)
- [qTest Jira Integration](https://docs.tricentis.com/qtest-2026.8/content/integrations/jira/get_started/getting_started_with_jira_integration.htm)

### QMetry Test Management
- [QMetry Test Management Overview](https://support.smartbear.com/qmetry-test-management-cloud/docs/en/qmetry-test-management-overview.html)
- [QMetry Test Management Apps and Package Capabilities](https://support.smartbear.com/qmetry-test-management/docs/cloud/qmetry-test-management-apps/)
- [QMetry Open API Documentation](https://support.smartbear.com/qmetry-test-management/docs/cloud/integration/open-api-v8-x-x/)

### TestRail
- [TestRail Pricing and Plan Comparison](https://www.testrail.com/pricing/)
- [TestRail Enterprise Features](https://support.testrail.com/hc/en-us/articles/40000509459604-Summary-of-Enterprise-Features)
- [TestRail API Efficiency and Rate Limits](https://support.testrail.com/hc/en-us/articles/55303738702100-Optimize-API-Efficiency-in-TestRail-and-Avoid-Rate-Limit-Errors)

### Google Cloud
- [Google Data Studio Pricing and Features](https://cloud.google.com/data-studio)
- [Google Cloud Run](https://cloud.google.com/run)
- [Google BigQuery](https://cloud.google.com/bigquery)

### Independent User Feedback
- [G2 Tricentis qTest Reviews](https://www.g2.com/products/tricentis-qtest/reviews)
- [G2 QMetry Test Management Reviews](https://www.g2.com/products/qmetry-test-management/reviews)

*G2 review data is used as directional user-sentiment evidence and is not a substitute for a controlled CornerMarket evaluation.* 