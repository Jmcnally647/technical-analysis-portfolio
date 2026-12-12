# Structured Prompt Design for Enterprise Work Management

## 1. Project Overview

This project demonstrates structured prompt engineering for enterprise work management through a reusable prompt library and an accompanying evaluation framework.

The project focuses on using AI-assisted analysis to improve the quality, consistency, and organization of work items across common enterprise delivery roles. It includes ten role-based prompts designed to support activities such as feature decomposition, requirements analysis, technical task development, quality assurance, and security analysis.

The project serves two primary purposes:

- **Prompt Library:** Provides reusable, structured prompts that can be applied across different AI tools and adapted to different enterprise work management platforms.
- **Evaluation Tool:** Provides a repeatable framework for evaluating and comparing AI-generated outputs based on the prompt used, AI tool, and target work management platform.

The goal is to demonstrate how structured prompt design and evaluation can support more consistent enterprise analysis while maintaining human oversight and review.

## 2. Fictional Enterprise Environment

The project uses a fictional organization, **Pinnacle Mercer**, to establish a realistic enterprise consulting environment.

Pinnacle Mercer is a global professional services and technology consulting organization providing services in areas such as:

- Technology advisory and enterprise transformation
- Cybersecurity and risk advisory
- Digital solutions and software engineering
- Technology strategy and delivery

The fictional organization is designed to reflect the scale, service offerings, and operating environment of a top-tier global consulting firm. Its structure and business context provide a realistic setting for exploring enterprise delivery processes, cross-functional collaboration, and technology-related work management.

The project centers on an internal initiative called the **Enterprise Work Item Quality Improvement Initiative**, supporting development of an internal **Project Delivery Dashboard**.

The dashboard is intended to help authorized project, program, and delivery managers monitor project status, review progress, identify overdue milestones, track upcoming deadlines, and recognize projects requiring management attention.

Five enterprise roles participate in the initiative:

- Product Owner
- Business Analyst
- Developer
- QA Analyst
- Security Analyst / DevSecOps

These roles provide the basis for the prompt library and its supporting test scenarios.

## 3. Prompt Library

The prompt library contains ten structured prompts organized around common enterprise delivery responsibilities.

Each prompt follows a shared design architecture that establishes the role, objective, business and technical context, required inputs, analysis instructions, constraints, target platform, output structure, and quality validation expectations.

<details>
<summary>View the 10-prompt inventory</summary>

| Prompt | Role | Primary Purpose |
|---|---|---|
| 01 | Product Owner | Feature decomposition and user story generation |
| 02 | Product Owner | Backlog refinement and prioritization |
| 03 | Business Analyst | Requirements analysis and work item creation |
| 04 | Business Analyst | Requirements gap and ambiguity analysis |
| 05 | Developer | Technical task decomposition |
| 06 | Developer | Technical investigation and defect analysis |
| 07 | QA Analyst | Test scenario and test case generation |
| 08 | QA Analyst | Defect documentation and reproduction |
| 09 | Security Analyst / DevSecOps | Security requirements and work item generation |
| 10 | Security Analyst / DevSecOps | Security finding analysis and remediation planning |

</details>

The prompts are designed to be reusable across AI tools, including:

- ChatGPT
- Microsoft Copilot
- Claude
- Grok
- Other compatible AI assistants

The prompts do not depend on a specific AI provider or require direct integration with a work management platform.

## 4. Target Work Management Platforms

Each prompt supports two target work management platforms:

- **Jira**
- **Azure DevOps (ADO)**

The target platform is an important part of the prompt design because Jira and Azure DevOps may differ in their work item types, hierarchies, terminology, fields, and workflows.

Prompts instruct the AI tool to adapt its output to the selected platform without assuming that the two environments use identical configurations.

Each prompt is evaluated separately for both target platforms. This makes it possible to examine whether the same prompt and source information produce appropriate, useful outputs for different work management environments.

The project does not require direct access to Jira or Azure DevOps. Evaluation focuses on the quality and suitability of generated outputs rather than actual platform execution or integration.

## 5. Test Scenarios and Sample Outputs

The test scenarios provide consistent fictional business and product context for evaluating the prompts.

A shared enterprise and product context file establishes the organization, initiative, dashboard objectives, participating roles, and project constraints. Role-specific test input files provide the information needed to execute each prompt.

The `sample-outputs/` directory stores generated outputs for review and comparison.

Output files use the following naming convention:

`prompt-[number]-[short-description]-[target-platform]-[ai-tool].md`

Examples:

- `prompt-01-feature-decomposition-jira-copilot.md`
- `prompt-01-feature-decomposition-azure-devops-copilot.md`

This naming convention identifies the prompt, target platform, and AI tool used to generate each output.

## 6. Evaluation Framework

The project includes an Excel-based evaluation workbook designed to support repeatable prompt testing and output assessment.

The workbook provides four worksheets:

| Worksheet | Purpose |
|---|---|
| Test Inventory | Tracks prompts, test scenarios, target platforms, and testing status |
| Evaluation Matrix | Scores generated outputs against defined evaluation criteria |
| Findings & Observations | Records strengths, weaknesses, unsupported assumptions, and issues |
| Refinement Log | Documents prompt changes and the rationale for refinements |

Generated outputs are evaluated using six criteria:

1. Accuracy
2. Completeness
3. Clarity
4. Relevance
5. Platform Alignment
6. Instruction Adherence

The evaluation framework can be used to compare outputs generated by different AI tools and assess how well each tool adapts to Jira and Azure DevOps.

The workbook is intentionally provided as a reusable evaluation tool rather than a precompleted test record. Reviewers can populate it as they execute tests and assess generated outputs.

Additional guidance is provided in `evaluation/prompt-testing-evaluation-user-guide.docx`.

## 7. Validation and Human Oversight

AI-generated outputs are treated as analytical drafts and require human review before being accepted or used in an operational environment.

The prompts include constraints intended to reduce unsupported assumptions, fabricated information, and inappropriate conclusions.

Examples include:

- Distinguishing supplied facts from assumptions and recommendations.
- Identifying missing information rather than inventing requirements or technical details.
- Preserving traceability to source requirements and findings.
- Avoiding unsupported compliance, security, or testing claims.
- Requiring human review of recommendations and generated work items.

The `evaluation/prompt-validation.md` document establishes the validation methodology, evaluation standards, and space for recording results after testing.

## 8. AI Output Variability Disclaimer

AI-generated results may vary even when the same prompt, instructions, and test inputs are used consistently.

Differences in AI models, model versions, system configurations, generation settings, and interpretation of instructions can influence the structure, accuracy, completeness, and relevance of generated outputs.

As a result:

- Identical prompts are not guaranteed to produce identical results.
- Different AI tools may interpret the same instructions differently.
- Repeated executions using the same AI tool may produce variations.
- Evaluation results should be interpreted as observations of specific outputs, not universal measures of an AI tool's performance.

The evaluation framework is intended to support comparative analysis and identify patterns in output quality. It does not establish that results will be identical or consistently reproducible across AI tools or future executions.

## 9. Project Structure

The project uses a structured directory layout that separates requirements, prompt design, test inputs, generated outputs, and evaluation materials.

The organization is intended to make the project easy to navigate, support repeatable testing, and allow additional prompts, test scenarios, and evaluation results to be added over time.

### Directory and Artifact Map

<details>
<summary>View complete project directory structure</summary>

```text
structured-prompt-design/
│
├── requirements/
│   └── project-requirements.md
│
├── design/
│   └── prompt-design-overview.md
│
├── prompt-library/
│   ├── 01-feature-decomposition-user-story-generation.md
│   ├── 02-backlog-refinement-prioritization.md
│   ├── 03-requirements-analysis-work-item-creation.md
│   ├── 04-requirements-gap-ambiguity-analysis.md
│   ├── 05-technical-task-decomposition.md
│   ├── 06-technical-investigation-defect-analysis.md
│   ├── 07-test-scenario-test-case-generation.md
│   ├── 08-defect-documentation-reproduction.md
│   ├── 09-security-requirements-work-item-generation.md
│   └── 10-security-finding-remediation-planning.md
│
├── test-scenarios/
│   ├── sample-inputs.md
│   ├── 00-enterprise-and-product-context.md
│   ├── 01-product-owner-test-inputs.md
│   ├── 02-business-analyst-test-inputs.md
│   ├── 03-developer-test-inputs.md
│   ├── 04-qa-analyst-test-inputs.md
│   └── 05-security-analyst-test-inputs.md
│
├── sample-outputs/
│   └── README-output.md
│
├── evaluation/
│   ├── prompt-testing-evaluation.xlsx
│   ├── prompt-testing-evaluation-user-guide.docx
│   └── prompt-validation.md
│
└── README.md
```

</details>

### Artifact Descriptions

<details>
<summary>View directory and artifact descriptions</summary>

**`requirements/` — Project Definition**

Contains the project requirements, objectives, scope, assumptions, and expected deliverables.

- `project-requirements.md` — Defines the business problem, project objectives, functional expectations, constraints, and success criteria.

**`design/` — Prompt Architecture**

Documents the shared design approach used to develop the prompt library.

- `prompt-design-overview.md` — Describes the nine-part prompt architecture, role-based design considerations, output expectations, and quality validation approach.

**`prompt-library/` — Reusable Prompt Collection**

Contains the ten structured prompts organized around five enterprise delivery roles.

Each prompt addresses a distinct analytical activity and is designed to adapt its output to either Jira or Azure DevOps.

**`test-scenarios/` — Shared Context and Test Inputs**

Contains the fictional business context and role-specific inputs used to execute the prompts.

- `sample-inputs.md` — Explains how to select, combine, and provide the appropriate prompt and test input files.
- `00-enterprise-and-product-context.md` — Establishes the shared fictional organization, product initiative, team roles, and project constraints.
- `01-product-owner-test-inputs.md` — Supplies test information for Product Owner prompts 01 and 02.
- `02-business-analyst-test-inputs.md` — Supplies test information for Business Analyst prompts 03 and 04.
- `03-developer-test-inputs.md` — Supplies test information for Developer prompts 05 and 06.
- `04-qa-analyst-test-inputs.md` — Supplies test information for QA prompts 07 and 08.
- `05-security-analyst-test-inputs.md` — Supplies test information for Security Analyst / DevSecOps prompts 09 and 10.

**`sample-outputs/` — Generated Results**

Provides the location for saving AI-generated outputs from prompt execution.

- `README-output.md` — Explains output organization, naming conventions, and how generated results relate to the prompt library.

Generated output files are organized by prompt number, target platform, and AI tool.

**`evaluation/` — Testing and Evaluation Materials**

Contains the tools and documentation used to assess generated outputs and record validation findings.

- `prompt-testing-evaluation.xlsx` — Reusable evaluation workbook containing the Test Inventory, Evaluation Matrix, Findings & Observations, and Refinement Log worksheets.
- `prompt-testing-evaluation-user-guide.docx` — Provides instructions for executing tests, documenting results, scoring outputs, and using the evaluation workbook.
- `prompt-validation.md` — Defines the validation methodology, evaluation standards, limitations, and space for recording testing results and conclusions.

**`README.md` — Project Entry Point**

Provides the project overview, fictional enterprise context, prompt library description, target platform considerations, evaluation approach, limitations, and skills demonstrated.

</details>

### How the Artifacts Work Together

The project follows a straightforward workflow:

1. **Define:** Review the project requirements and prompt design overview.
2. **Prepare:** Select a prompt and its corresponding role-specific test input, along with the shared enterprise context.
3. **Execute:** Run the prompt using an AI tool, specifying either Jira or Azure DevOps as the target platform.
4. **Save:** Store the generated output in `sample-outputs/` using the established naming convention.
5. **Evaluate:** Use the evaluation workbook to assess the generated output and record observations.
6. **Validate:** Document overall findings and conclusions in `prompt-validation.md`.

This organization keeps the prompt library reusable while providing a consistent approach for generating, comparing, and evaluating AI-assisted enterprise work products.

## 10. Scope, Limitations, and Skills Demonstrated

This is a basic-level portfolio project focused on structured prompt engineering, enterprise analysis, and evaluation methodology.

**Project scope includes:**

- Reusable, role-based prompt design.
- AI-assisted generation of enterprise work management artifacts.
- Jira and Azure DevOps target-platform considerations.
- Consistent fictional test scenarios.
- A reusable evaluation workbook and validation methodology.
- Human review and quality assessment.

**Project limitations:**

- No direct Jira or Azure DevOps integration.
- No automated work item creation or modification.
- No custom AI agents, APIs, or workflow orchestration.
- No automated prompt execution or scoring.
- No production deployment or validation within an operational enterprise environment.

The examples are fictional and intended for demonstration and educational purposes.

**Skills demonstrated:**

- Structured prompt engineering and prompt architecture
- Enterprise systems and business analysis
- Requirements analysis and work item development
- AI-assisted technical analysis
- Cross-platform work management considerations
- Quality evaluation and validation methodology
- Technical documentation and process design
- Human oversight of AI-generated outputs

The project emphasizes the ability to translate business and technical context into structured analytical instructions, evaluate generated results, and develop repeatable methods for improving output quality. 