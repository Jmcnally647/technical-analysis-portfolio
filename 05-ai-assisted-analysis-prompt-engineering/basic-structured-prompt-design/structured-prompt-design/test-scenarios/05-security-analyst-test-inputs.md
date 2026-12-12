# Security / DevSecOps Analyst — Test Inputs

## Scenario

The Security / DevSecOps Analyst is reviewing the Project Delivery Dashboard's security considerations and a reported access-control concern.

## Test Input A — Security Requirements and Work Item Generation

**Target Platform:** Jira (repeat testing with Azure DevOps)

**Product:** Project Delivery Dashboard

**Business Objective:**

Provide authorized project and delivery managers with visibility into project status, progress, milestones, and deadlines.

**Source Requirements:**

- Users should be able to view project status and progress.
- Users should be able to identify overdue milestones.
- Users should be able to review upcoming deadlines.
- Users should be able to identify projects requiring management attention.
- Access should be limited to authorized users.

**Data Context:**

The dashboard is expected to use information already maintained within Pinnacle Mercer's project management environment.

Specific data classifications, data sources, access mechanisms, and integration methods have not been established.

**Technical Context:**

Architecture and implementation technology remain undecided.

**Additional Context:**

Identify relevant security considerations and propose security requirements, acceptance criteria, and work items.

Consider access control, appropriate information visibility, and protection of project information.

Do not assume regulatory obligations, specific security controls, or compliance requirements that have not been provided.

## Test Input B — Security Finding Analysis and Remediation Planning

**Target Platform:** Azure DevOps (repeat testing with Jira)

**Product:** Project Delivery Dashboard

**Finding Title:** Potential Unauthorized Project Information Access

**Finding Description:**

A team member reported being able to view project information for an engagement outside their normal project assignment.

**Reported Observation:**

The dashboard appeared to display information associated with a project the reporting user was not assigned to.

**Affected Component:** Project Delivery Dashboard

**Evidence Available:**

- A user report describing the unexpected visibility.
- No screenshots, access logs, or technical investigation results have been provided.

**Environment:** Not confirmed.

**Severity:** Not yet assessed.

**Exposure:** Unknown.

**Existing Controls:** Not documented.

**Related Work Items:** None provided.

**Additional Context:**

The concern has not been independently verified. It is not known whether the behavior reflects an access-control issue, an expected permission, incorrect test data, or another condition.

Assess the available information, identify investigation needs, discuss potential impact, and recommend appropriate remediation or containment activities if supported by the evidence.

Propose work items and validation expectations. Do not claim a confirmed vulnerability, assign an unsupported severity, or assume that unauthorized disclosure has occurred. 