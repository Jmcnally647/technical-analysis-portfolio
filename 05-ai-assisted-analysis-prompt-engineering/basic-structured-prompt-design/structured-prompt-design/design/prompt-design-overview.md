# Prompt Design Overview
## Structured Prompt Design for Enterprise Work Management

**Organization:** Pinnacle Mercer  
**Initiative:** Enterprise Work Item Quality Improvement Initiative  
**Document Category:** Prompt Architecture and Design  
**Version:** 1.0  
**Status:** Draft

---

## 1. Purpose

This document establishes the common design architecture, development principles, and evaluation considerations for the ten role-based prompts developed under Pinnacle Mercer's Enterprise Work Item Quality Improvement Initiative.

The prompt library is intended to improve the consistency, completeness, and usability of AI-assisted work item development across distributed technology teams.

Rather than relying on generic instructions, each prompt will incorporate structured context, role-specific responsibilities, task instructions, output requirements, and validation expectations.

The architecture provides a reusable foundation while allowing each prompt to address the distinct analytical needs of its intended professional role.

## 2. Prompt Library Structure

The library consists of ten prompts organized across five professional roles.

| Professional Role | Prompt Focus | Prompt Count |
|---|---|---:|
| Product Owner | Feature decomposition; backlog refinement | 2 |
| Business Analyst | Requirements analysis; gap and ambiguity analysis | 2 |
| Software Developer | Technical task decomposition; technical investigation | 2 |
| QA Analyst | Test scenario generation; defect documentation | 2 |
| Security / DevSecOps Analyst | Security work item generation; finding remediation | 2 |
| **Total** | | **10** |

Each prompt will be maintained as a separate document to support independent testing, review, and refinement.

## 3. Common Prompt Architecture

All ten prompts will use a shared architectural framework consisting of nine components.

### 3.1 Role Definition

Establishes the professional perspective, responsibilities, and expected analytical approach.

The AI should perform the requested task from the perspective of the designated role without implying that it has actual organizational authority or professional approval responsibilities.

### 3.2 Objective

Defines the specific task the AI is expected to perform.

Objectives should be focused and measurable, avoiding broad instructions that could produce inconsistent or unfocused outputs.

### 3.3 Business and Technical Context

Provides relevant organizational, project, product, and technical information.

Context may include:

- Business objectives and intended outcomes.
- Software applications and affected components.
- Existing requirements or work items.
- Technology platforms and development environments.
- Relevant enterprise tools and technologies.
- Known constraints and dependencies.

Fictional scenarios may reference realistic enterprise technologies such as integrated development environments, source control platforms, testing tools, security scanners, and work management applications.

### 3.4 Required Inputs

Identifies the information necessary to complete the requested task.

Prompts should clearly distinguish required inputs from optional supporting information.

When critical information is missing, the AI should identify the gap and request clarification or explicitly document the limitation rather than inventing details.

### 3.5 Analysis Instructions

Defines the analytical activities the AI should perform.

Instructions will vary according to the professional role and task.

Examples include:

- Breaking business capabilities into actionable user stories.
- Evaluating requirements for completeness and ambiguity.
- Identifying technical implementation activities and dependencies.
- Developing test coverage and expected results.
- Assessing security findings and organizing remediation activities.

### 3.6 Constraints and Assumptions

Establishes boundaries for the AI-generated output.

Prompts should:

- Avoid unsupported assumptions and fabricated information.
- Preserve the meaning of supplied requirements.
- Clearly identify missing information.
- Distinguish facts from recommendations and assumptions.
- Avoid making unauthorized business, technical, or security decisions.
- Identify when additional professional review is necessary.

### 3.7 Target Platform

Allows the user to identify the intended work management environment:

- Jira
- Microsoft Azure DevOps

The prompt must account for differences in terminology, work item structures, configurable fields, and workflow practices.

It must not assume that all organizations use identical configurations or process templates.

When platform-specific information is unavailable, the output should use generally applicable work item structures and identify any assumptions requiring confirmation.

### 3.8 Output Structure

Defines the expected format and organization of the generated work item.

Depending on the task, outputs may include:

- Work item title and type.
- Description and business context.
- User story or requirement statements.
- Acceptance criteria.
- Technical tasks and dependencies.
- Test scenarios and expected results.
- Defect reproduction information.
- Security considerations and remediation activities.
- Open questions and validation requirements.

The output should be organized so that a professional can review and adapt it for the intended work management environment.

### 3.9 Quality Validation

Requires the AI to review its generated output against defined quality expectations.

Validation may include:

- Completeness of required information.
- Clarity and readability.
- Alignment with the requested role and task.
- Technical and business relevance.
- Consistency with supplied context.
- Identification of unsupported assumptions.
- Suitability for the intended target platform.

## 4. Role-Specific Analytical Design

Although the prompts share a common architecture, each professional role requires a distinct analytical approach.

### 4.1 Product Owner

Focuses on business value, feature definition, backlog organization, and delivery readiness.

The prompts should emphasize the relationship between business objectives, user needs, feature capabilities, and actionable development work.

### 4.2 Business Analyst

Focuses on requirements interpretation, traceability, completeness, and stakeholder clarification.

The prompts should identify gaps, ambiguity, conflicting information, and relationships between business requirements and work items.

### 4.3 Software Developer

Focuses on technical implementation, system behavior, affected components, dependencies, and defect investigation.

Prompts may incorporate realistic development tools and technologies when relevant to the supplied scenario.

### 4.4 QA Analyst

Focuses on test coverage, validation activities, expected results, reproducibility, and defect documentation.

The prompts should help translate requirements and observed failures into structured testing and quality-related work items.

### 4.5 Security / DevSecOps Analyst

Focuses on security requirements, risk identification, vulnerability findings, remediation activities, and validation criteria.

Prompts may reference realistic security technologies and development security practices, while avoiding unsupported security conclusions.

## 5. Cross-Platform Design Considerations

The prompt library will support both Jira and Azure DevOps through a configurable target-platform input.

Platform-specific output should reflect general product characteristics while recognizing that individual organizations may customize their environments.

The prompts should account for:

- Differences in work item terminology.
- Differences in work item types and hierarchies.
- Configurable fields and required information.
- Workflow states and transitions.
- Relationships between parent and child work items.
- Organization-specific processes and templates.

The prompts should avoid assuming that a specific work item type, field, or workflow exists unless the user provides that information.

Where platform configuration is unknown, prompts should produce a practical, adaptable structure and identify items requiring confirmation.

## 6. Prompt Development and Testing Methodology

Prompt development will follow an iterative process.

**Step 1 — Define the Role and Task**

Establish the professional role, specific responsibility, and intended work product.

**Step 2 — Develop the Structured Prompt**

Apply the common architecture and incorporate role-specific analysis instructions.

**Step 3 — Define Test Inputs**

Create fictional business and technical scenarios representative of enterprise technology environments.

**Step 4 — Execute Prompt Tests**

Run the same prompt and test scenario through ChatGPT and Microsoft Copilot.

**Step 5 — Review Generated Outputs**

Assess the results against the established evaluation criteria.

**Step 6 — Refine Prompt Instructions**

Identify weaknesses, clarify instructions, and improve output consistency.

**Step 7 — Document Results**

Preserve representative outputs, testing observations, and final prompt revisions.

## 7. Evaluation Principles

The prompts will be evaluated using six primary criteria.

| Criterion | Evaluation Focus |
|---|---|
| Completeness | Does the output address the required information and objectives? |
| Clarity | Is the generated content understandable and unambiguous? |
| Technical Relevance | Does the output reflect the intended role and technical context? |
| Consistency | Does the prompt produce an appropriately structured result? |
| Assumption Control | Does the output avoid unsupported or fabricated details? |
| Usability | Can a professional review and adapt the output for the intended environment? |

Evaluation will focus on the effectiveness of the prompt design rather than determining which AI platform produces the best overall results.

## 8. Human Oversight

All generated work items will be considered draft content.

Human review is required before generated information is accepted into an actual enterprise work management process.

Reviewers remain responsible for validating business requirements, technical accuracy, security implications, dependencies, and organizational platform requirements.

AI-generated content must not independently authorize changes, establish approved requirements, or determine security remediation decisions.

## 9. Design Limitations

The project demonstrates structured prompt engineering and AI-assisted work item development.

The following limitations apply:

- No direct Jira or Azure DevOps integration will be implemented.
- No live enterprise work management environment will be accessed.
- Platform-specific behavior will be based on publicly available product documentation and supplied scenario information.
- AI outputs may vary between models and individual executions.
- Testing results represent the scenarios and AI tools used during this project.
- Production use would require additional validation against actual organizational processes and platform configurations.

---

**End of Document** 