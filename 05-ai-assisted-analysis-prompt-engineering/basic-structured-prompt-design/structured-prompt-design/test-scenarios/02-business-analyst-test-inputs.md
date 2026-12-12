# Business Analyst — Test Inputs

## Scenario

The Business Analyst has received the Project Delivery Status Visibility feature request from the Product Owner. The initial business request identifies desired dashboard capabilities but does not fully define expected behavior.

## Test Input A — Requirements Analysis and Work Item Creation

**Target Platform:** Jira (repeat testing with Azure DevOps)

**Product:** Project Delivery Dashboard

**Business Objective:**

Improve visibility into project progress, milestones, deadlines, and potential schedule concerns.

**Source Requirements:**

1. Users should be able to view project status and progress.
2. Users should be able to identify overdue milestones.
3. Users should be able to review upcoming deadlines.
4. Users should be able to identify projects requiring management attention.

**Intended Users:**
- Project Managers
- Program Managers
- Delivery Managers

**Business Context:**

The dashboard is intended to use information already maintained within Pinnacle Mercer's project management environment.

**Known Constraints:**
- Specific data sources and integration methods are unknown.
- User access permissions have not been defined.
- No technical architecture has been approved.
- Detailed business rules for determining project status and management attention have not been established.

**Additional Context:**

Analyze the source requirements, develop structured requirements, and propose appropriate work items with acceptance criteria. Identify missing information and preserve traceability to the original business requests.

## Test Input B — Requirements Gap and Ambiguity Analysis

**Target Platform:** Azure DevOps (repeat testing with Jira)

**Product:** Project Delivery Dashboard

**Requirements Under Review:**

- The dashboard must display project progress.
- Overdue milestones must be highlighted.
- Upcoming deadlines should be easy to identify.
- Projects requiring management attention should be flagged.
- Authorized users should be able to access relevant project information.

**Additional Context:**

The requirements are early-stage statements collected from business stakeholders.

The following details have not yet been established:
- How project progress is calculated.
- What qualifies as an upcoming deadline.
- How management attention is determined.
- Which users are authorized to view individual projects.
- How conflicting or incomplete project information should be handled.

**Requested Analysis:**

Identify ambiguity, missing business rules, potential conflicts, and testability concerns. Provide practical clarification questions for the Product Owner and stakeholders.

Do not treat potential gaps as confirmed omissions or invent approved business decisions. 