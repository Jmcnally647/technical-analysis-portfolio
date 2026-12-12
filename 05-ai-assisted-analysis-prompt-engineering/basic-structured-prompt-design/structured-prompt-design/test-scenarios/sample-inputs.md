# Sample Inputs — AI Prompt Test Execution Guide

## 1. Purpose

This guide explains how to run the ten prompts in the `prompt-library` folder using the fictional test data in `test-scenarios`.

Each test uses:
- One prompt file from `prompt-library`.
- The corresponding role-specific test input file from `test-scenarios`.
- The shared enterprise and product context file.

The goal is to test whether each prompt produces clear, complete, accurate, and usable work products when given consistent input.

## 2. File Reference Guide

All paths below are relative to:

`05-ai-assisted-analysis-prompt-engineering/basic/structured-prompt-design/`

### Prompt-to-Test-Input Reference

| Prompt | Prompt Library File | Test Input File | Specific Test Input |
|---|---|---|---|
| 01 — Feature Decomposition & User Story Generation | `prompt-library/01-feature-decomposition-user-story-generation.md` | `test-scenarios/01-product-owner-test-inputs.md` | Test Input A |
| 02 — Backlog Refinement & Prioritization | `prompt-library/02-backlog-refinement-prioritization.md` | `test-scenarios/01-product-owner-test-inputs.md` | Test Input B |
| 03 — Requirements Analysis & Work Item Creation | `prompt-library/03-requirements-analysis-work-item-creation.md` | `test-scenarios/02-business-analyst-test-inputs.md` | Test Input A |
| 04 — Requirements Gap & Ambiguity Analysis | `prompt-library/04-requirements-gap-ambiguity-analysis.md` | `test-scenarios/02-business-analyst-test-inputs.md` | Test Input B |
| 05 — Technical Task Decomposition | `prompt-library/05-technical-task-decomposition.md` | `test-scenarios/03-developer-test-inputs.md` | Test Input A |
| 06 — Technical Investigation & Defect Analysis | `prompt-library/06-technical-investigation-defect-analysis.md` | `test-scenarios/03-developer-test-inputs.md` | Test Input B |
| 07 — Test Scenario & Test Case Generation | `prompt-library/07-test-scenario-test-case-generation.md` | `test-scenarios/04-qa-analyst-test-inputs.md` | Test Input A |
| 08 — Defect Documentation & Reproduction | `prompt-library/08-defect-documentation-reproduction.md` | `test-scenarios/04-qa-analyst-test-inputs.md` | Test Input B |
| 09 — Security Requirements & Work Item Generation | `prompt-library/09-security-requirements-work-item-generation.md` | `test-scenarios/05-security-analyst-test-inputs.md` | Test Input A |
| 10 — Security Finding & Remediation Planning | `prompt-library/10-security-finding-remediation-planning.md` | `test-scenarios/05-security-analyst-test-inputs.md` | Test Input B |

### Shared Context File

Use this file with every prompt:

`test-scenarios/00-enterprise-and-product-context.md`

It provides the common fictional company, product initiative, team roles, operating environment, and project constraints. Including it helps ensure that all ten prompts are tested against the same business and technical context.

## 3. Preparing a Test

There are two ways to provide the prompt and test information to an AI platform. Use either method.

### Method A — Attach the Files

This method is recommended when the AI platform supports file attachments.

For each test:

1. Open a new conversation in ChatGPT or Microsoft Copilot.
2. Attach the shared context file:
   - `00-enterprise-and-product-context.md`
3. Attach the applicable prompt file from the `prompt-library` folder.
4. Attach the applicable role-specific test input file from the `test-scenarios` folder.
5. In your instructions, identify the specific Test Input (A or B) to use.
6. Ask the AI platform to execute the attached prompt using that test input.
7. Review the generated output and save it in the `sample-outputs` folder.

**Important:** The role-specific input files contain two separate test inputs. Explicitly identify which one to use so the AI platform does not combine them.

### Method B — Copy and Paste the File Contents

Use this method if the AI platform does not support Markdown attachments or if you prefer to provide the information directly.

For each test:

1. Open a new conversation in ChatGPT or Microsoft Copilot.
2. Open the applicable prompt file in `prompt-library`.
3. Copy the complete prompt and paste it into the conversation.
4. Open `00-enterprise-and-product-context.md` in `test-scenarios` and copy its contents into the conversation.
5. Open the applicable role-specific test input file.
6. Copy only the specified Test Input (A or B) from that file and paste it into the conversation.
7. Ask the AI platform to execute the prompt using the supplied context and test input.
8. Review the generated output and save it in the `sample-outputs` folder.

Do not copy the entire role-specific input file when using this method. Copy only the test input identified in the reference table.

## 4. Example — Running Prompt 01

The following example demonstrates exactly how to run the first test.

**Objective:** Generate a feature breakdown and user stories from a Product Owner's feature description.

**Files to locate:**

| Purpose | Exact File |
|---|---|
| Prompt | `prompt-library/01-feature-decomposition-user-story-generation.md` |
| Shared context | `test-scenarios/00-enterprise-and-product-context.md` |
| Test data | `test-scenarios/01-product-owner-test-inputs.md` |
| Specific test data | Test Input A — Feature: Project Delivery Status Visibility |

**If attaching files:**

1. Start a new ChatGPT or Copilot conversation.
2. Attach all three files listed above.
3. Provide the following instruction:

> Use the complete prompt in `01-feature-decomposition-user-story-generation.md` to analyze Test Input A — Feature: Project Delivery Status Visibility — from `01-product-owner-test-inputs.md`.
>
> Apply the company and product context from `00-enterprise-and-product-context.md`.
>
> Generate the complete output defined in the prompt, including the feature analysis, proposed feature breakdown, user stories, acceptance criteria, dependencies, open questions, and quality review.
>
> Preserve the prompt's constraints. Do not invent missing business decisions, technical architecture, data sources, or access requirements. Clearly identify assumptions and unresolved questions.

**If copying and pasting:**

1. Open `01-feature-decomposition-user-story-generation.md` and copy the complete prompt.
2. Open `00-enterprise-and-product-context.md` and copy its complete contents.
3. Open `01-product-owner-test-inputs.md` and copy only Test Input A.
4. Start a new conversation and paste all three items.
5. Use the same execution instruction above.

**Save the generated output as:**

- ChatGPT: `sample-outputs/prompt-01-feature-decomposition-chatgpt.md`
- Copilot: `sample-outputs/prompt-01-feature-decomposition-copilot.md`

Use this same process for the remaining prompts, following the exact file mappings in Section 2.

## 5. Testing Across AI Platforms

Run each prompt separately in ChatGPT and Microsoft Copilot.

For consistent testing:

- Use the same prompt file and test input for both platforms.
- Include the same shared context.
- Start a new conversation for each test.
- Do not modify the prompt between the two platform tests.
- Record the AI platform, model/version (when available), and test date.
- Save the complete generated outputs in `sample-outputs`.

The purpose is to evaluate how effectively the prompts guide AI-generated work products, not to declare one AI platform superior.

## 6. Saving and Evaluating Outputs

Save generated Markdown outputs in:

`sample-outputs/`

Use the Prompt 01 filenames above as the naming convention for the remaining tests. Include the prompt number, a short description, and the AI platform in each filename.

After saving an output:

1. Open `evaluation/prompt-testing-evaluation.xlsx`.
2. Record the test status in the Test Inventory worksheet.
3. Evaluate the output using the criteria in the Evaluation Matrix worksheet.
4. Document notable strengths, weaknesses, unsupported assumptions, or other observations in Findings & Observations.
5. Record any prompt changes and the reason for the change in the Refinement Log.

Keep the original test outputs. If a prompt is revised and retested, preserve the earlier output so the results can be compared.

## 7. Testing Guidelines

- Use only the fictional Pinnacle Mercer scenario and supplied test data.
- Do not introduce real employer, customer, or project information.
- Do not treat AI-generated recommendations as approved business or technical decisions.
- Do not allow the AI platform to invent missing requirements, architecture, evidence, controls, or stakeholder approvals.
- Treat generated work products as drafts requiring human review.
- Do not claim that Jira or Azure DevOps integrations or workflows were tested. This project evaluates prompt-generated work products, not direct platform integration.

## 8. Expected Result

At the completion of testing, the project should contain representative outputs for all ten prompts in both ChatGPT and Microsoft Copilot, along with documented evaluation results.

The evaluation should establish whether the prompts consistently produce structured, relevant, complete, and usable outputs while respecting the supplied context and constraints. 