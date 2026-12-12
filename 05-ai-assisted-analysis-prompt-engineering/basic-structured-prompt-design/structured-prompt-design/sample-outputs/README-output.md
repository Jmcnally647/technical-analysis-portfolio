# Sample Outputs

## 1. Purpose

This folder contains representative outputs generated using the structured prompt library in this project.

The outputs demonstrate how the prompts can be applied to realistic enterprise work management scenarios using the fictional Pinnacle Mercer organization and its Project Delivery Dashboard initiative.

They provide practical examples of the types of work products that can be generated for different enterprise roles.

## 2. Organization

Output files are organized by prompt number, target work management platform, and AI tool.

Each prompt supports two target platforms:

- Jira
- Azure DevOps

The filename identifies the prompt, the target platform, and the AI tool used to generate the output.

Use the following naming convention:

`prompt-[number]-[short-description]-[target-platform]-[ai-tool].md`

Examples:

- `prompt-01-feature-decomposition-jira-copilot.md`
- `prompt-01-feature-decomposition-azure-devops-copilot.md`

This naming convention makes it easy to identify which prompt was used, which work management platform the output targets, and which AI tool generated it.

The prompts are designed to adapt to the selected target platform without assuming that Jira and Azure DevOps use identical work item types, hierarchies, fields, or workflows.

## 3. Relationship to the Prompt Library

Each sample output corresponds to a prompt in the project's `prompt-library` folder and its associated test input in `test-scenarios`.

The outputs illustrate how the prompts translate supplied business and technical information into structured work products, such as:

- Feature breakdowns and user stories.
- Requirements and acceptance criteria.
- Technical tasks and investigation plans.
- Test scenarios and defect documentation.
- Security requirements and remediation plans.

## 4. Generating Additional Outputs

The sample outputs are examples, not mandatory deliverables.

To generate additional outputs:

1. Select the appropriate prompt from `prompt-library`.
2. Identify the corresponding test input in `test-scenarios`.
3. Follow the instructions in `test-scenarios/sample-inputs.md`.
4. Run the prompt using a supported AI platform.
5. Save the generated output in this folder using the established naming convention.

The prompts can also be adapted for other enterprise environments by replacing the fictional scenario and test information with appropriate, authorized inputs.

## 5. Important Considerations

- Sample outputs are AI-generated drafts and require human review.
- Generated recommendations should not be treated as approved business or technical decisions.
- Outputs may vary across AI platforms, model versions, and individual executions.
- The fictional scenarios and sample data do not represent actual company, customer, or project information.
- Sample outputs demonstrate prompt usage; they do not establish direct integration with Jira or Azure DevOps.

## 6. Project Use

This folder supports the reusable nature of the prompt library by providing examples of its application.

Users can review the outputs, run the prompts independently, and adapt the approach to their own enterprise work management processes. 