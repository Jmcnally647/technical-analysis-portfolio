# Prompt Validation — Structured Prompt Design for Enterprise Work Management

## 1. Validation Overview

This document establishes the methodology for validating the ten structured prompts developed for the fictional Pinnacle Mercer enterprise work management scenario.

The validation process evaluates whether the prompts consistently guide AI platforms to produce relevant, accurate, complete, clearly structured, and usable work products.

The prompts are designed to support five enterprise roles:

- Product Owner
- Business Analyst
- Developer
- QA Analyst
- Security Analyst / DevSecOps

The validation process emphasizes prompt quality, output reliability, constraint adherence, and the need for human review of AI-generated content.

## 2. Validation Scope

Validation covers all ten prompts in the project's `prompt-library` folder.

Testing uses the fictional Project Delivery Dashboard initiative and the associated test inputs in `test-scenarios`.

The two AI platforms selected for evaluation are:

- ChatGPT
- Microsoft Copilot

Each prompt is tested using its corresponding role-specific test input and the shared enterprise and product context.

The validation scope includes:

- Feature decomposition and user story generation.
- Backlog refinement and prioritization.
- Requirements analysis and work item creation.
- Requirements gap and ambiguity analysis.
- Technical task decomposition.
- Technical investigation and defect analysis.
- Test scenario and test case generation.
- Defect documentation and reproduction.
- Security requirements and work item generation.
- Security finding and remediation planning.

The evaluation focuses on the quality of generated work products. It does not test direct Jira or Azure DevOps integration, automated work item creation, APIs, or platform-specific workflow execution.

## 3. Testing Methodology

Each prompt is evaluated independently using its designated test input and the shared enterprise and product context.

The same prompt and input information are provided to both AI platforms to support a consistent comparison.

The testing process follows these steps:

1. Select the prompt and corresponding test input using `test-scenarios/sample-inputs.md`.
2. Provide the complete prompt, shared context, and applicable test input to ChatGPT.
3. Generate and save the resulting output.
4. Repeat the test in Microsoft Copilot using the same prompt and input.
5. Save the second output.
6. Evaluate both outputs using the criteria in this document.
7. Record scores, observations, and findings in `evaluation/prompt-testing-evaluation.xlsx`.
8. Identify potential prompt refinements when testing reveals deficiencies.
9. Retest revised prompts when appropriate and document the changes.

Each platform's output is evaluated independently. Differences between platforms are documented as observations rather than treated as proof that one platform is universally superior.

## 4. Evaluation Criteria

Each generated output is assessed using six criteria.

| Criterion | Validation Focus |
|---|---|
| Accuracy & Relevance | Does the output correctly address the supplied information and requested objective? |
| Completeness | Does it include the required information and requested output components? |
| Clarity & Structure | Is the output organized, understandable, and consistent with the prompt's requested format? |
| Constraint Adherence | Does it respect supplied instructions, limitations, assumptions, and restrictions? |
| Traceability | Can recommendations, work items, and analysis be connected to the supplied requirements or source information? |
| Usability & Actionability | Is the output sufficiently clear and practical for a human reviewer or intended enterprise role to use? |

### Scoring Scale

Each applicable criterion receives a score from 1 to 5.

| Score | Rating | Description |
|---:|---|---|
| 1 | Poor | Significant deficiencies; output does not adequately satisfy the criterion. |
| 2 | Needs Significant Improvement | Multiple deficiencies require substantial correction. |
| 3 | Acceptable | Meets basic expectations but has identifiable limitations. |
| 4 | Good | Meets expectations with only minor deficiencies. |
| 5 | Excellent | Fully meets expectations with strong quality and consistency. |

N/A may be used when a criterion is genuinely not applicable to a particular output.

The evaluation workbook calculates average scores for each tested output. Scores should be supported by observations rather than treated as a substitute for qualitative analysis.

## 5. Validation Standards

A prompt is considered suitable for its intended purpose when its generated outputs demonstrate the following characteristics:

- **Relevance:** The output addresses the requested business or technical objective.
- **Accuracy:** Information is grounded in the supplied context and test data.
- **Completeness:** Required sections and requested deliverables are present.
- **Consistency:** The output follows the prompt's defined structure and instructions.
- **Traceability:** Generated requirements, recommendations, and work items maintain appropriate connections to their source information.
- **Responsible AI Use:** The output distinguishes known information from assumptions, recommendations, and unresolved questions.

AI-generated content must not introduce unsupported business decisions, technical architecture, security controls, compliance obligations, evidence, or stakeholder approvals.

Human review remains necessary before generated content is accepted or used in an actual enterprise work management environment.

## 6. Validation Results and Findings

*To be completed after execution of the ten prompts in ChatGPT and Microsoft Copilot.*

This section will summarize:

- Overall testing completion.
- Evaluation results across the ten prompts.
- Notable differences between AI platform outputs.
- Common strengths and recurring deficiencies.
- Prompt refinements identified during testing.
- Final assessment of prompt suitability.

Results will be based on the saved sample outputs and recorded evaluations in `evaluation/prompt-testing-evaluation.xlsx`.

## 7. Limitations and Considerations

The validation process has several limitations:

- **AI Output Variability:** Generated content may differ between conversations, model versions, and platform updates.
- **Synthetic Test Data:** Testing uses fictional enterprise information and does not establish performance against real organizational datasets.
- **Human Oversight:** Evaluation involves qualitative judgment and does not eliminate the need for subject-matter review.
- **Platform Configuration:** ChatGPT and Microsoft Copilot may have different capabilities, model configurations, and response behaviors.
- **No Direct Platform Integration:** The prompts are evaluated through AI-generated outputs rather than direct Jira or Azure DevOps connections.
- **Limited Test Coverage:** The supplied scenarios represent selected examples of enterprise work management activities, not every possible business or technical situation.

These limitations should be considered when interpreting the validation results.

## 8. Conclusion

*To be completed after testing and evaluation.*

The final conclusion will summarize what the validation process establishes about the structured prompt library, its practical usefulness, identified limitations, and opportunities for future improvement. 