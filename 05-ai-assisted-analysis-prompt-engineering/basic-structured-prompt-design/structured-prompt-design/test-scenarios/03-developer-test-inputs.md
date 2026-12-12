# Software Developer — Test Inputs

## Scenario

The Software Developer is reviewing work for the Project Delivery Dashboard after the initial business requirements have been documented.

## Test Input A — Technical Task Decomposition

**Target Platform:** Azure DevOps (repeat testing with Jira)

**Product:** Project Delivery Dashboard

**Source Work Item:** Display Overdue Milestones

**Description:**

Provide dashboard users with a way to identify project milestones whose planned completion dates have passed.

**Acceptance Criteria:**

- The dashboard identifies milestones with planned completion dates earlier than the applicable current date.
- Milestones that are not overdue are not identified as overdue.
- Users can distinguish overdue milestones from other milestone information.

**Technical Context:**

The dashboard is expected to use information maintained in the existing project management environment.

The source system, data access method, architecture, and implementation technology have not been selected.

**Constraints:**
- Preserve the approved work item and acceptance criteria.
- Do not assume a programming language, framework, database, or integration method.
- Identify technical questions and dependencies that require further investigation.

**Requested Analysis:**

Decompose the work item into logical development tasks with clear descriptions, expected outcomes, dependencies, and completion expectations.

## Test Input B — Technical Investigation and Defect Analysis

**Target Platform:** Jira (repeat testing with Azure DevOps)

**Product:** Project Delivery Dashboard

**Issue Title:** Incorrect Overdue Milestone Classification

**Issue Description:**

A project manager reported that a milestone appeared as overdue on the dashboard even though its planned completion date was in the future.

**Expected Behavior:**

Milestones with future planned completion dates should not be classified as overdue.

**Actual Behavior:**

The reported milestone was displayed as overdue.

**Reproduction Information:**

- Open the Project Delivery Dashboard.
- Locate the affected project.
- Review the milestone identified in the report.
- Compare its displayed status with its planned completion date.

**Environment:** Not yet confirmed.

**Evidence:** No logs, screenshots, or diagnostic results have been provided.

**Recent Changes:** Unknown.

**Impact:**

The report raises a concern about the accuracy of milestone status information presented to project managers. The broader impact has not been established.

**Additional Context:**

The issue has not yet been independently reproduced or technically investigated.

Identify possible causes as hypotheses only. Recommend diagnostic activities and information needed to investigate the issue without claiming a confirmed root cause. 