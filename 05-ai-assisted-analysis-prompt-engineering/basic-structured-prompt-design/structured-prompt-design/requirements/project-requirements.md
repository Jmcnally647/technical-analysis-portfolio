# Project Requirements
## Structured Prompt Design for Enterprise Work Management

**Project:** Enterprise Work Item Quality Improvement Initiative  
**Organization:** Pinnacle Mercer  
**Project Category:** AI-Assisted Analysis & Prompt Engineering  
**Project Level:** Basic  
**Document Status:** Draft  
**Version:** 1.0

---

## 1. Project Overview

Pinnacle Mercer is a global professional services and technology consulting organization supporting enterprise and government clients through technology advisory, digital transformation, cybersecurity, risk management, and software delivery services.

Its geographically distributed technology teams use Jira and Microsoft Azure DevOps (ADO) to manage software development activities, requirements, defects, testing, and technical work.

An internal review identified inconsistencies in how work items are documented and maintained across teams. Issues include incomplete requirements, inconsistent user story descriptions, ambiguous acceptance criteria, insufficient technical task detail, limited test documentation, and inconsistent consideration of security requirements.

The Enterprise Work Item Quality Improvement Initiative will address these challenges through the design and evaluation of a reusable, role-based prompt library.

The initiative will use structured prompt engineering to help technology professionals produce more consistent, complete, and actionable work items through AI-assisted analysis.

## 2. Business Problem

Inconsistent work item quality creates challenges throughout the software delivery lifecycle.

Identified concerns include:

- User stories that lack sufficient business context or clearly defined outcomes.
- Requirements containing ambiguity, missing details, or conflicting expectations.
- Technical tasks that do not adequately describe implementation activities or dependencies.
- QA work items that lack sufficient test coverage, reproduction steps, or expected results.
- Security considerations that are not consistently translated into actionable development and remediation activities.
- Differences in work item terminology, structure, and configuration across Jira and Azure DevOps environments.

These inconsistencies can contribute to rework, communication gaps, incomplete validation, delayed delivery, and reduced visibility into technical and business requirements.

## 3. Project Objectives

The project will:

1. Develop a reusable collection of structured AI prompts aligned with five technology roles.
2. Create two distinct prompts for each role, addressing different responsibilities and work activities.
3. Design prompts that can accommodate both Jira and Azure DevOps work management environments.
4. Incorporate platform-aware output instructions without assuming identical configurations across organizations.
5. Evaluate prompt effectiveness using consistent fictional business and technical scenarios.
6. Compare outputs generated through ChatGPT and Microsoft Copilot.
7. Refine prompts based on completeness, clarity, technical relevance, consistency, and usability.
8. Establish human review and validation as required steps before AI-generated content is used in an actual work management environment.

## 4. Scope

### 4.1 In Scope

The project includes:

- Research into general Jira and Azure DevOps work management concepts and terminology using publicly available product documentation and technical resources.
- Development of a common structured prompt design framework.
- Creation of ten role-specific prompts.
- Support for Jira and Azure DevOps as selectable target platforms.
- Development of fictional test scenarios and sample input data.
- Testing prompts using ChatGPT and Microsoft Copilot.
- Documentation of representative AI-generated outputs.
- Evaluation and refinement of prompt performance.
- Documentation of assumptions, limitations, and recommended human validation practices.

### 4.2 Out of Scope

The following activities are excluded from this Basic-level project:

- Direct integration with Jira or Azure DevOps.
- Accessing or modifying live work management environments.
- API development or platform automation.
- Custom AI agents, autonomous workflows, or orchestration.
- Automated work item creation, modification, or submission.
- Software development or custom application implementation.
- Production deployment or organizational adoption.
- Formal certification or compliance assessment of AI-generated content.
- Testing against proprietary enterprise configurations or customer environments.

## 5. Intended Users and Role Definitions

The prompt library will support five professional roles commonly involved in technology delivery.

Each role will have two separate prompts designed around distinct responsibilities.

| Role | Prompt | Primary Function |
|---|---|---|
| Product Owner | 01 – Feature Decomposition and User Story Generation | Convert features into actionable user stories. |
| Product Owner | 02 – Backlog Refinement and Prioritization | Assess backlog quality, dependencies, and readiness. |
| Business Analyst | 03 – Requirements Analysis and Work Item Creation | Translate requirements into structured work items. |
| Business Analyst | 04 – Requirements Gap and Ambiguity Analysis | Identify missing, unclear, or conflicting requirements. |
| Software Developer | 05 – Technical Task Decomposition | Break approved work into technical implementation tasks. |
| Software Developer | 06 – Technical Investigation and Defect Analysis | Structure technical investigations and defect analysis. |
| QA Analyst | 07 – Test Scenario and Test Case Generation | Develop test scenarios and expected results. |
| QA Analyst | 08 – Defect Documentation and Reproduction | Produce actionable defect documentation. |
| Security / DevSecOps Analyst | 09 – Security Requirements and Work Item Generation | Translate security considerations into actionable work. |
| Security / DevSecOps Analyst | 10 – Security Finding Analysis and Remediation Planning | Structure security findings and remediation activities. |

## 6. Prompt Design Requirements

Each prompt must incorporate a consistent underlying design architecture while retaining instructions specific to its intended role and task.

The standard architecture will include:

1. **Role Definition:** Establish the professional perspective and responsibilities.
2. **Objective:** Clearly define the requested task and expected result.
3. **Business and Technical Context:** Establish the relevant organizational, product, and delivery context.
4. **Required Inputs:** Identify the information necessary to perform the task.
5. **Analysis Instructions:** Define the analytical activities and expected reasoning approach.
6. **Constraints and Assumptions:** Establish boundaries and prevent unsupported conclusions.
7. **Target Platform:** Identify Jira or Azure DevOps as the intended destination.
8. **Output Structure:** Define the expected work item content and organization.
9. **Quality Validation:** Check completeness, clarity, consistency, and usability.

Prompts must:

- Be reusable across multiple fictional business and technical scenarios.
- Support both Jira and Azure DevOps without requiring separate prompt versions.
- Account for differences in platform terminology and configurable work item structures.
- Avoid assuming that a specific work item type, field, hierarchy, or workflow exists in every environment.
- Identify missing information rather than inventing requirements or technical details.
- Produce structured outputs suitable for human review and potential manual entry into a target platform.
- Clearly distinguish supplied information, assumptions, recommendations, and unresolved questions.

## 7. Platform Considerations

The project will consider the general work management capabilities and terminology of:

- **Jira:** Atlassian's work management and issue tracking platform, including configurable projects, issue types, workflows, and boards.
- **Azure DevOps:** Microsoft's application lifecycle and development management platform, including projects, teams, work items, process configurations, and boards.

Publicly available product documentation and technical descriptions will inform platform-specific prompt instructions.

The project will not claim direct testing or integration with either platform. Actual platform configurations vary by organization and must be confirmed before using generated content in a live environment.

## 8. AI Tools and Evaluation Approach

The project will use:

- **ChatGPT:** Prompt development, testing, analysis, and refinement.
- **Microsoft Copilot:** Independent prompt testing and output comparison.

Both tools will receive consistent fictional scenarios to support a meaningful evaluation.

Prompt performance will be assessed using the following criteria:

| Evaluation Criterion | Description |
|---|---|
| Completeness | Does the output address the required information and task objectives? |
| Clarity | Is the generated content understandable and unambiguous? |
| Technical Relevance | Does the output reflect the intended role and technical context? |
| Consistency | Does the prompt produce a predictable and appropriately structured result? |
| Assumption Control | Does it avoid inventing details or presenting unsupported conclusions as facts? |
| Usability | Could a professional reasonably review and adapt the output for the intended work management environment? |

The evaluation will focus on prompt design effectiveness and output quality rather than ranking AI products.

## 9. Human Review and Validation

AI-generated content will be treated as a draft requiring human review.

A qualified professional must validate generated work items before they are accepted or entered into an actual work management environment.

Review should consider:

- Accuracy of business and technical information.
- Completeness of requirements and acceptance criteria.
- Appropriate work item classification and structure.
- Technical feasibility and dependencies.
- Security and quality considerations.
- Organizational workflow and platform configuration.
- Unsupported assumptions or fabricated details.

AI-generated recommendations must not be treated as approved requirements, implementation decisions, or security determinations without appropriate human authorization.

## 10. Deliverables

The project will produce the following artifacts:

| ID | Deliverable | Description |
|---|---|---|
| D-01 | Project Requirements | Defines the business problem, objectives, scope, and project requirements. |
| D-02 | Prompt Design Overview | Documents the common prompt architecture and design principles. |
| D-03 | Role-Based Prompt Library | Contains ten reusable prompts organized across five professional roles. |
| D-04 | Sample Inputs and Test Scenarios | Provides fictional scenarios and inputs used for prompt testing. |
| D-05 | Sample AI Outputs | Preserves representative outputs generated during testing. |
| D-06 | Prompt Validation and Evaluation | Documents test results, observations, prompt refinements, and evaluation findings. |
| D-07 | Project README | Summarizes the initiative, approach, deliverables, tools, assumptions, and skills demonstrated. |

## 11. Assumptions and Limitations

- All organizational information, scenarios, requirements, and test data will be fictional.
- No Pinnacle Mercer production systems or proprietary information will be used.
- Jira and Azure DevOps platform characteristics will be researched through publicly available resources.
- No direct access to either platform is required for this project.
- AI tools may produce different outputs in response to identical prompts.
- Results may vary depending on model versions, settings, and available context.
- The project demonstrates structured prompt design and evaluation, not production-ready enterprise automation.
- Generated content will require professional review before practical use.

## 12. Success Criteria

The project will be considered successful when:

1. Ten distinct prompts have been developed across the five identified professional roles.
2. Each prompt addresses a specific responsibility and produces a clearly defined output.
3. All ten prompts support both Jira and Azure DevOps as configurable target environments.
4. The common prompt architecture is documented and consistently applied.
5. Fictional scenarios have been used to test the prompts in ChatGPT and Microsoft Copilot.
6. Representative outputs have been captured and evaluated.
7. Findings have been documented and incorporated into prompt refinements.
8. All project deliverables are organized and documented in the portfolio repository.

---

**End of Document** 