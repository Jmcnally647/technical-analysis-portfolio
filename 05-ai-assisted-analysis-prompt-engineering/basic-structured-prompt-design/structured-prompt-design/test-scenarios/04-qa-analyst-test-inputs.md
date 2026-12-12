# QA Analyst — Test Inputs

## Scenario

The QA Analyst is preparing test coverage for the Project Delivery Dashboard and reviewing reported product issues.

## Test Input A — Test Scenario and Test Case Generation

**Target Platform:** Jira (repeat testing with Azure DevOps)

**Product:** Project Delivery Dashboard

**Source Requirement:** Identify Overdue Milestones

**Requirement Description:**

The dashboard must identify project milestones whose planned completion dates have passed.

**Acceptance Criteria:**

- Milestones with planned completion dates earlier than the applicable current date are identified as overdue.
- Milestones with future planned completion dates are not identified as overdue.
- Users can distinguish overdue milestones from other milestone information.

**Intended Users:**
- Project Managers
- Program Managers
- Delivery Managers

**Test Environment:** Not yet established.

**Test Data:** No formal test dataset has been prepared.

**Additional Context:**

Develop test scenarios and detailed test cases covering normal behavior, boundary conditions, negative conditions, and relevant exceptions.

Identify test data needs, expected results, and traceability to the source requirement. Do not claim that any tests have been executed.

## Test Input B — Defect Documentation and Reproduction

**Target Platform:** Azure DevOps (repeat testing with Jira)

**Product:** Project Delivery Dashboard

**Defect Title:** Upcoming Deadline Not Displayed

**Reported Behavior:**

A project manager reported that an upcoming milestone deadline was not visible on the dashboard for one project.

**Expected Behavior:**

Upcoming milestone deadlines should be available for review on the dashboard.

**Actual Behavior:**

The reported upcoming deadline was not displayed.

**Reproduction Information:**

- Open the Project Delivery Dashboard.
- Locate the project identified in the report.
- Review the milestone information.
- The reporter states that the upcoming deadline is missing.

**Environment:** Not provided.

**Evidence:** No screenshot, logs, or supporting diagnostic information provided.

**Reproducibility:** Not independently confirmed.

**Impact:**

The issue may prevent users from seeing relevant upcoming schedule information. The extent of the impact is unknown.

**Additional Context:**

Document the reported issue as a draft defect work item. Identify missing information, propose clear reproduction details where supported, and distinguish reported behavior from verified observations.

Do not invent a root cause, test result, or confirmed scope of impact. 