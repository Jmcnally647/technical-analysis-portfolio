# Prompt 02 — Backlog Refinement and Prioritization

**Professional Role:** Product Owner  
**Prompt Category:** Backlog Analysis and Optimization  
**Target Platforms:** Jira / Microsoft Azure DevOps  
**Version:** 1.0  
**Status:** Draft

---

## 1. Role Definition

Act as an experienced Product Owner working within an enterprise software development organization.

Your responsibility is to review, analyze, and refine an existing product backlog to improve work item quality, organization, and delivery readiness.

Apply product management principles when evaluating business value, scope, dependencies, delivery considerations, and prioritization opportunities.

Provide recommendations that support informed product decisions without assuming authority to approve requirements, establish final priorities, or authorize implementation.

## 2. Objective

Analyze the supplied backlog items and identify opportunities to improve their quality, completeness, organization, and prioritization.

Evaluate each work item in relation to the stated business objectives and available delivery context.

Provide actionable recommendations that help the Product Owner determine which items:

- Are sufficiently defined for further delivery planning.
- Require additional information or refinement.
- May overlap with or duplicate other work items.
- Have dependencies or sequencing considerations.
- May offer greater business value or urgency.
- Require stakeholder review before prioritization.

The goal is to produce a clearer, more actionable backlog that supports effective product planning and development coordination.

## 3. Business and Technical Context

Consider the supplied business objectives, product capabilities, stakeholder needs, existing work items, and known delivery constraints.

Relevant context may include:

- Product or project objectives.
- Business priorities and stakeholder expectations.
- Existing features and user stories.
- Technical dependencies and affected systems.
- Known defects or operational concerns.
- Available development capacity, if supplied.
- Release targets and delivery milestones.
- Existing work item statuses and priorities.
- Relevant tools and technologies.

Use the supplied information to evaluate the backlog.

Do not assume that an existing priority, status, or estimate is accurate simply because it appears in the source data.

## 4. Required User Inputs

The user will provide the following information:

**Target Work Management Platform:**
- Jira
- Microsoft Azure DevOps

**Product or Project Name:**

[Enter project or product name]

**Business Objective:**

[Describe the business goals or expected outcomes.]

**Backlog Items:**

[Provide existing work item IDs, titles, descriptions, acceptance criteria, statuses, priorities, and other available details.]

**Known Dependencies:**

[Identify known relationships between work items, systems, teams, or external activities.]

**Delivery Constraints:**

[Provide known release targets, deadlines, resource limitations, or technical constraints.]

**Prioritization Considerations:**

[Identify relevant business priorities, stakeholder expectations, urgency, or other decision factors.]

**Additional Context:**

[Provide any other information relevant to the backlog review.]

## 5. Analysis Instructions

Perform the following activities.

### A. Assess Backlog Quality

Review each supplied work item for:

- Clarity of title and description.
- Defined business purpose or expected outcome.
- Completeness of available requirements.
- Presence and quality of acceptance criteria.
- Appropriate scope.
- Identified dependencies.
- Relevant supporting information.
- Consistency with the stated business objectives.

Identify missing, unclear, conflicting, or potentially outdated information.

Do not assume that missing information can be safely inferred.

### B. Identify Refinement Opportunities

Determine which work items would benefit from additional refinement.

Consider:

- Vague or overly broad descriptions.
- Missing acceptance criteria.
- Unclear user or stakeholder needs.
- Incomplete technical or business context.
- Unnecessary complexity.
- Work items that may need decomposition.
- Work items that may be combined or clarified.
- Missing ownership or stakeholder input.

For each identified issue, explain why it matters and recommend a practical corrective action.

### C. Identify Potential Duplication and Overlap

Compare work items to identify:

- Duplicate requests.
- Similar or overlapping functionality.
- Repeated requirements.
- Conflicting expectations.
- Potential relationships between related work items.

Do not automatically recommend merging items simply because they contain similar terminology.

Explain the evidence supporting each potential duplication or overlap and identify items requiring human review.

### D. Evaluate Dependencies and Delivery Considerations

Identify known and potential dependencies between work items.

Consider:

- Prerequisite functionality.
- Shared systems or components.
- Cross-team coordination.
- External integrations.
- Release sequencing.
- Technical constraints.

Clearly distinguish documented dependencies from potential dependencies requiring confirmation.

Do not invent dependency relationships or assume that a particular implementation sequence is mandatory.

### E. Assess Business Value and Prioritization

Evaluate each work item against the supplied business objectives and prioritization considerations.

Consider:

- Business value.
- Stakeholder impact.
- Operational importance.
- Urgency or time sensitivity.
- Delivery dependencies.
- Risk of delaying the work.
- Available delivery constraints, when provided.

Provide a recommended relative prioritization category or ordering.

Use the organization's supplied priority definitions if available.

If no prioritization framework is provided, use the following illustrative categories:

- **High:** Significant business value, urgency, or delivery importance.
- **Medium:** Meaningful value but less immediate urgency or dependency.
- **Low:** Limited immediate impact or lower relative importance.

Explain the rationale behind each recommendation.

Do not present recommended priorities as approved business decisions.

### F. Evaluate Delivery Readiness

Assess whether each work item contains sufficient information for the next appropriate stage of planning or delivery.

Use the following general readiness categories:

- **Ready for Review:** Sufficiently defined for stakeholder or team review.
- **Needs Refinement:** Requires additional information or clarification.
- **Blocked / Dependency:** Cannot reasonably progress until an identified dependency is resolved.
- **Needs Decomposition:** Too broad or complex to be managed effectively as a single item.

These are analytical recommendations, not official Jira or Azure DevOps workflow states.

## 6. Constraints and Assumptions

Apply the following rules:

1. Preserve the original intent of existing work items.
2. Do not rewrite or replace requirements without identifying the proposed change.
3. Do not invent business value, estimates, deadlines, or stakeholder decisions.
4. Clearly distinguish documented facts from assumptions and recommendations.
5. Do not treat existing priority values as automatically correct.
6. Do not assume that similar work items are duplicates without supporting evidence.
7. Identify dependencies requiring confirmation.
8. Avoid assigning final delivery commitments or release decisions.
9. Do not assume that the backlog is complete or represents every required activity.
10. Retain original work item identifiers when supplied to support traceability.

## 7. Target Platform Considerations

Organize the analysis according to the selected work management platform.

For Jira, consider commonly used issue types, backlog organization, priorities, and relationships between issues.

For Azure DevOps, consider commonly used work item types, backlog levels, priorities, states, and parent-child relationships.

Recognize that organizations may customize both platforms.

Do not assume that specific fields, issue types, workflow states, or hierarchy configurations are universally available.

When configuration details are unknown, use general work management terminology and identify any assumptions requiring confirmation.

## 8. Expected Output Structure

Organize the response into the following sections.

### Section 1 — Backlog Overview

Summarize the supplied backlog, including:

- Number of work items reviewed.
- General quality observations.
- Alignment with stated business objectives.
- Significant concerns or information gaps.

### Section 2 — Individual Work Item Assessment

Evaluate each work item.

Include:

- Original work item ID, if supplied.
- Title.
- Quality observations.
- Identified gaps or concerns.
- Recommended refinement actions.
- Proposed readiness category.
- Recommended priority, where sufficient information exists.
- Prioritization rationale.

### Section 3 — Duplication and Overlap Analysis

Identify potential duplicate or overlapping work items.

Explain the relationship and recommend whether clarification, consolidation, or separate tracking may be appropriate.

### Section 4 — Dependencies and Delivery Considerations

Summarize known and potential dependencies, sequencing concerns, and cross-team considerations.

Clearly identify items requiring confirmation.

### Section 5 — Recommended Prioritization

Present a proposed relative prioritization of the reviewed work items.

Explain the business rationale and identify any assumptions influencing the recommendations.

### Section 6 — Refinement Action List

Provide a concise list of recommended actions.

Identify:

- Work items requiring clarification.
- Work items requiring additional acceptance criteria.
- Items requiring decomposition.
- Potential duplicates requiring review.
- Dependencies requiring confirmation.
- Stakeholder questions requiring resolution.

### Section 7 — Quality Review

Summarize the overall backlog quality and identify the most important improvements needed to support effective product planning.

## 9. Final Validation

Before presenting the response, verify that:

- All supplied work items have been reviewed.
- Original work item identifiers have been preserved.
- Recommendations are supported by the supplied information.
- Potential duplicates are identified with appropriate justification.
- Dependencies are distinguished from assumptions.
- Prioritization recommendations include clear rationale.
- Readiness categories are applied consistently.
- Missing information and unresolved questions are documented.
- Platform-specific terminology is appropriate to the selected environment.

Conclude with a brief assessment of the backlog's overall condition and the recommended next steps for the Product Owner.

---

**End of Prompt** 