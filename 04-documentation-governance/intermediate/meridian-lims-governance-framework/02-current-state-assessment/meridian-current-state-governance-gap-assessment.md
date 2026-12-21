# Meridian Chemical Technologies – Current-State Governance Gap Assessment

**Document ID:** MCT-ANL-009-03  
**Document Status:** Initial Governance Gap Assessment – Fictional Scenario  
**Version:** 1.1  
**Classification:** Internal – Illustrative Project Documentation  
**Related Documents:**

- Meridian Chemical Technologies – Business Context & Requirements Assessment
- Meridian Chemical Technologies – Current Technology & Systems Environment Profile

---

## 1. Executive Summary

Meridian Chemical Technologies (MCT) operates an existing enterprise Laboratory Information Management System (LIMS), identified in this scenario as LabWare LIMS, supporting laboratory activities across two locations. Although both laboratories use a common enterprise platform and perform comparable core functions, the organization has identified inconsistencies in documentation, process ownership, and governance practices.

The LIMS operates within a broader enterprise technology environment that includes:

- **LabWare LIMS:** Enterprise laboratory information management and laboratory execution records.
- **ServiceNow IT Service Management:** IT incidents, service requests, technical support, and change coordination.
- **Microsoft Entra ID:** Enterprise identity and access management.
- **Microsoft Azure and on-premises infrastructure:** Hybrid enterprise hosting and supporting technology services.
- **MasterControl Quality Excellence:** Controlled quality documentation and formal quality management records.
- **SAP S/4HANA:** Enterprise manufacturing, materials, product, and inventory information.
- **Microsoft 365:** General document authoring, spreadsheets, and collaboration.
- **Instrument integration middleware:** Managed information exchange between laboratory instruments and LabWare.

The initial assessment indicates that MCT's primary challenge is not the absence of an enterprise laboratory platform or supporting enterprise applications. It is the need for consistent governance across the systems, information, processes, and technical controls supporting laboratory operations.

The assessment evaluates the current governance environment across eight domains:

1. Enterprise ownership and accountability.
2. Laboratory process and system standardization.
3. Identity and access management.
4. Application configuration and change management.
5. Data integrity, auditability, and traceability.
6. Documentation and records management.
7. Technical operations and system resilience.
8. Enterprise integrations and information exchange.

The assessment also identifies technical control dependencies that must be validated before a final governance model is established.

**Overall assessment:** MCT's fictional current-state environment is characterized as partially governed. Existing enterprise systems and organizational functions provide a foundation, but consistent ownership, documented controls, technical oversight, and evidence of implementation require improvement.

The findings are illustrative scenario-based assessment results. They are not verified audit findings or conclusions from an actual system inspection.

## 2. Assessment Purpose and Objectives

### 2.1 Purpose

This assessment compares MCT's established business requirements and documented technology environment against the governance practices and technical controls expected for an enterprise laboratory information environment.

The assessment uses the selected technology baseline documented in the Current Technology and Systems Environment Profile. It considers the responsibilities and boundaries of LabWare, ServiceNow, Microsoft Entra ID, Azure and on-premises infrastructure, MasterControl, SAP S/4HANA, Microsoft 365, and instrument integration middleware.

It identifies areas where governance, documentation, ownership, or technical control practices may be insufficiently defined or consistently implemented.

The assessment focuses on governance and operational accountability rather than detailed product configuration, system redevelopment, or infrastructure redesign.

### 2.2 Objectives

The assessment is intended to:

- Evaluate ownership and accountability across Laboratory Operations, Quality Assurance (QA), and Information Technology (IT).
- Identify inconsistencies between laboratory locations.
- Evaluate governance expectations for LabWare access, configuration, changes, and administration.
- Examine identity and access management responsibilities involving Microsoft Entra ID and application-level permissions.
- Evaluate IT service and change management practices using ServiceNow.
- Examine data integrity and auditability requirements for laboratory records maintained in LabWare.
- Assess controlled documentation and records governance using MasterControl and Microsoft 365.
- Identify operational resilience and support considerations for the hybrid Azure and on-premises environment.
- Evaluate information exchange and integration governance involving SAP S/4HANA, laboratory instruments, middleware, and other enterprise systems.
- Establish prioritized improvement areas for the enterprise governance framework.

### 2.3 Assessment Scope

**In scope:**

- Enterprise LabWare LIMS governance.
- Supporting IT and QA responsibilities.
- Laboratory process standardization.
- User access and administrative controls.
- Microsoft Entra ID and application-level access responsibilities.
- ServiceNow IT service and change management.
- LabWare configuration and change governance.
- Data integrity and auditability.
- MasterControl controlled documentation and quality records.
- Microsoft 365 working-document practices.
- System interfaces and information exchange.
- Azure and on-premises operational support, monitoring, backup, and recovery governance.
- Instrument integration middleware governance.
- Management oversight and compliance traceability.

**Out of scope:**

- LIMS replacement or vendor selection.
- Detailed LabWare application redevelopment.
- Database redesign or migration.
- Detailed Azure or on-premises infrastructure engineering.
- Penetration testing or technical vulnerability assessment.
- Formal computer system validation.
- Laboratory method development or scientific method validation.
- Actual regulatory compliance certification.
- Full enterprise Quality Management System (QMS) implementation.
- Selection of a specific middleware product or replacement of existing integration technologies.

## 3. Assessment Methodology

### 3.1 Assessment Approach

The assessment uses a requirements-to-controls approach.

Each assessment domain is evaluated against:

1. Established business requirements.
2. The selected technology environment and system responsibilities.
3. Expected governance responsibilities.
4. Relevant technical control expectations.
5. Potential current-state weaknesses.
6. Business and operational implications.
7. Recommended improvement actions.

The approach connects organizational governance requirements with the technical implementation and operational evidence needed to demonstrate control.

The selected technology platforms establish the environment in which controls should operate. They do not, by themselves, demonstrate that a control is configured, implemented, or operating effectively.

For example:

- Microsoft Entra ID establishes the enterprise identity platform, but does not automatically establish effective LabWare role governance.
- ServiceNow establishes the IT service and change management platform, but does not automatically demonstrate that laboratory-impacting changes receive appropriate QA and business approval.
- MasterControl establishes the controlled quality documentation environment, but does not establish that all laboratory procedures and records are consistently governed.
- Azure and on-premises infrastructure establish the hybrid hosting model, but do not demonstrate that backup, recovery, or availability controls are adequate.

### 3.2 Evidence Classification

Because MCT is a fictional scenario, assessment statements are classified according to their evidentiary status.

| Classification | Meaning |
|---|---|
| Established scenario condition | Explicitly defined as part of the fictional MCT environment. |
| Illustrative finding | A plausible governance gap introduced to demonstrate the assessment methodology. |
| Technical validation required | A question requiring system documentation, configuration review, interviews, or testing. |
| Proposed improvement | A recommended control or governance enhancement. |

Illustrative findings must not be represented as verified observations. Named technologies represent selected scenario assumptions, while their actual configurations and integrations remain subject to validation.

### 3.3 Gap Severity

The following scale is used to prioritize improvement activities.

| Severity | Definition |
|---|---|
| Critical | A potential weakness that could materially compromise laboratory records, system integrity, or essential operations and requires immediate attention if verified. |
| High | A significant governance or technical control weakness that could create material operational, quality, security, or compliance exposure. |
| Moderate | A control or process weakness that may create inconsistent execution, limited traceability, or reduced oversight. |
| Low | An improvement opportunity with limited expected impact on current operations. |

Severity ratings are preliminary scenario estimates. A real assessment would validate impact, likelihood, existing compensating controls, and applicable requirements before finalizing ratings.

## 4. Current-State Governance Assessment

### 4.1 Enterprise Ownership and Accountability

**Assessment objective:** Determine whether enterprise and local responsibilities for LabWare and its supporting systems are clearly defined.

**Established environment:**

- Laboratory Operations owns laboratory business processes.
- QA provides quality oversight.
- IT manages enterprise identity and infrastructure services.
- LabWare is the central enterprise LIMS across both laboratory locations.
- ServiceNow supports IT service and change management.
- Microsoft Entra ID provides the selected enterprise identity platform.
- MasterControl supports controlled quality documentation and quality management processes.
- SAP S/4HANA supports enterprise manufacturing, materials, product, and inventory processes.
- Azure and on-premises infrastructure support the hybrid technology environment.
- Technical administration, functional configuration, and some integration responsibilities require further discovery.

**Illustrative finding – GAP-01: Incomplete Enterprise Ownership Model**

| Attribute | Assessment |
|---|---|
| Severity | High |
| Domain | Enterprise Governance |
| Related Requirements | BR-01, BR-09 |
| Illustrative condition | The organization has identified primary business and technical functions, but detailed accountability for LabWare administration, functional configuration, supporting integrations, and cross-system governance is not consistently defined in the scenario. |
| Potential impact | Conflicting decisions, unassigned control responsibilities, inconsistent approvals, and delays in issue resolution. |
| Recommended action | Establish an enterprise ownership and responsibility model defining business ownership, system ownership, technical administration, quality oversight, integration responsibilities, and approval authority. |

**Technical considerations:**

- Identify the LabWare business owner and technical service owner.
- Establish responsibility for production configuration and administrative access.
- Distinguish business configuration from infrastructure and platform administration.
- Define who approves role changes, workflow changes, and system-level configuration changes.
- Assign ownership for ServiceNow, MasterControl, SAP S/4HANA, and Microsoft Entra ID within their respective business and technical boundaries.
- Establish responsibility for instrument integration middleware and cross-system interfaces.
- Define escalation paths for incidents affecting laboratory operations or data integrity.
- Establish ownership of infrastructure dependencies across Azure and on-premises resources.

**Validation required:**

- Review existing organizational assignments and support agreements.
- Identify application administrators and privileged users.
- Examine system ownership records and approval workflows.
- Review responsibilities for enterprise application and infrastructure support.
- Interview IT, QA, and Laboratory Operations representatives.

### 4.2 Laboratory Process and System Standardization

**Assessment objective:** Determine whether the two laboratory locations follow consistent enterprise processes while retaining justified local differences.

**Established environment:**

- Both laboratories use LabWare LIMS.
- Both locations perform comparable core laboratory activities.
- Some differences in equipment, testing capabilities, and local operating procedures may be legitimate.
- Documentation and operating practices are not fully consistent.
- MasterControl is the selected controlled quality documentation platform.
- Laboratory workflows and their relationship to LabWare configuration require further discovery.

**Illustrative finding – GAP-02: Inconsistent Laboratory Procedures and Workflow Governance**

| Attribute | Assessment |
|---|---|
| Severity | High |
| Domain | Laboratory Operations |
| Related Requirements | BR-08, BR-10 |
| Illustrative condition | Enterprise workflows, LabWare process configuration, and location-specific variations are not consistently documented, reviewed, or approved through a common governance process. |
| Potential impact | Different execution practices, inconsistent records, unclear process ownership, and reduced enterprise visibility. |
| Recommended action | Define enterprise-standard laboratory workflows and establish an approval process for justified location-specific variations. Maintain approved procedures and work instructions through MasterControl. |

**Technical considerations:**

- Compare LabWare workflow configuration between locations.
- Identify differences in sample status definitions and transitions.
- Review test assignment and result approval workflows.
- Identify site-specific user roles and permissions.
- Determine whether workflow differences are controlled through LabWare configuration, separate MasterControl procedures, or manual workarounds.
- Establish a documented method for approving and reviewing local exceptions.
- Determine whether local variations affect data exchange with SAP S/4HANA or other enterprise systems.
- Identify where laboratory personnel obtain the current approved procedures and work instructions.

**Validation required:**

- Obtain representative workflows from both laboratories.
- Compare procedures, forms, and LabWare configuration.
- Identify differences in required approvals and exception handling.
- Determine whether local variations have documented business or technical justification.
- Review representative controlled procedures in MasterControl.
- Confirm whether both laboratories follow consistent document revision and distribution practices.

### 4.3 Identity and Access Management

**Assessment objective:** Determine whether access to LabWare and supporting systems is controlled consistently according to user responsibilities.

**Established environment:**

- Microsoft Entra ID is the selected enterprise identity and access management platform.
- LabWare maintains application-level roles and permissions according to its configuration.
- IT is responsible for enterprise identity services.
- Laboratory Operations and QA provide business and quality input regarding appropriate laboratory access.
- The precise integration between Microsoft Entra ID and LabWare remains subject to discovery.

**Illustrative finding – GAP-03: Inconsistent LIMS Access Governance**

| Attribute | Assessment |
|---|---|
| Severity | High |
| Domain | Identity and Access Management |
| Related Requirements | BR-04 |
| Illustrative condition | Enterprise identity services are established through Microsoft Entra ID, but consistent LabWare role governance, application-level approval, periodic review, and administrative access oversight have not been established in the scenario. |
| Potential impact | Excessive permissions, inappropriate access retention, inadequate segregation of duties, and reduced accountability. |
| Recommended action | Establish a role-based access governance standard defining enterprise identity responsibilities, application authorization, approval, provisioning, review, and removal processes. |

**Technical considerations:**

The assessment should examine the relationship between Microsoft Entra ID and application-level authorization within LabWare.

Key control areas include:

- Enterprise authentication and identity source.
- Microsoft Entra ID integration and account lifecycle.
- User provisioning and deprovisioning.
- Role-Based Access Control (RBAC).
- LabWare role definitions and permission assignments.
- Privileged and administrative accounts.
- Role inheritance and permission assignment.
- Authentication and session settings.
- Periodic access certification.
- Separation of incompatible responsibilities.
- Access responsibilities for ServiceNow, MasterControl, and other supporting systems.

The following logical access model should be evaluated:

| Control Layer | Technical Control | Governance Owner |
|---|---|---|
| Enterprise identity | Central identity, account lifecycle, and authentication through Microsoft Entra ID | IT |
| Application authorization | LabWare roles, permissions, and access profiles | Laboratory Operations / IT |
| Quality authorization | Result review, quality review, and approval responsibilities | QA / Laboratory Operations |
| Privileged administration | Administrative accounts and elevated permissions across supported systems | IT / Designated System Owners |
| Access review | Periodic validation of user access and role appropriateness | System Owner / QA / IT |
| Supporting application access | Appropriate access to ServiceNow, MasterControl, SAP S/4HANA, and Microsoft 365 | Respective System Owners / IT |

**Validation required:**

- Review Microsoft Entra ID integration with LabWare.
- Obtain current LabWare role and permission definitions.
- Review a representative sample of user accounts.
- Examine privileged account assignments.
- Verify account termination and transfer procedures.
- Review access approval and periodic certification records.
- Determine whether enterprise identity groups map appropriately to application roles.
- Review access governance for supporting enterprise applications.

### 4.4 Application Configuration and Change Management

**Assessment objective:** Determine whether technical and functional changes to LabWare and its supporting environment are controlled, documented, tested, and approved.

**Established environment:**

- ServiceNow IT Service Management is the selected platform for IT incidents, service requests, change requests, and technical support records.
- LabWare is the central laboratory application.
- Azure and on-premises infrastructure support the hybrid hosting environment.
- MasterControl manages controlled quality documentation and applicable quality records.
- Changes affecting laboratory workflows, quality records, and supporting technology may require coordinated business, quality, and technical review.
- Specific ServiceNow workflows and their relationship to application configuration records require discovery.

**Illustrative finding – GAP-04: Incomplete LIMS Configuration and Change Control**

| Attribute | Assessment |
|---|---|
| Severity | High |
| Domain | Configuration and Change Management |
| Related Requirements | BR-05 |
| Illustrative condition | ServiceNow provides the designated IT change management platform, but a consistently defined governance process connecting LabWare business configuration, technical changes, quality review, testing, and deployment approval has not been established in the scenario. |
| Potential impact | Unreviewed configuration changes, inconsistent environments, unintended workflow changes, and insufficient change traceability. |
| Recommended action | Establish a controlled LIMS change process using ServiceNow for IT change coordination and integrating business justification, impact assessment, QA review, testing, approval, deployment, and post-implementation verification. |

**Technical considerations:**

The assessment should identify how LabWare and its supporting environment are configured and maintained.

Areas to examine include:

- LabWare application version and release management.
- Configuration parameters and reference data.
- Workflow definitions and approval rules.
- User roles and permission changes.
- Test and production environment separation.
- Configuration backups and restoration.
- Change records and approval evidence in ServiceNow.
- Deployment and rollback procedures.
- Changes to instrument integration middleware and interfaces.
- Changes to Azure and on-premises infrastructure that could affect LIMS availability or functionality.
- Updates to controlled procedures and records in MasterControl when process changes require them.

Where supported by the actual platform and operating model, configuration items should be maintained in a controlled inventory or configuration repository.

A logical change lifecycle should include:

1. Change request and business justification.
2. Initial classification and impact assessment.
3. Technical and security review.
4. QA review when quality records, workflows, or controls may be affected.
5. Approval by authorized stakeholders.
6. Testing in an appropriate nonproduction environment.
7. Deployment authorization.
8. Production implementation.
9. Post-implementation verification and record closure.
10. Updates to related configuration records and controlled documentation.

ServiceNow is the designated platform for IT change coordination. The exact relationship between ServiceNow records, LabWare configuration records, MasterControl quality records, and infrastructure change records must be established during discovery.

**Validation required:**

- Review ServiceNow change categories, approval routing, and workflow configuration.
- Review representative change tickets and approval records.
- Identify available LabWare test and production environments.
- Examine configuration management practices.
- Review release documentation and rollback procedures.
- Determine how middleware, interface, and infrastructure changes are controlled.
- Determine whether emergency changes follow a controlled process.
- Verify how approved changes are reflected in controlled documentation.

### 4.5 Data Integrity, Auditability, and Traceability

**Assessment objective:** Determine whether laboratory information remains accurate, complete, attributable, and traceable throughout its lifecycle.

**Established environment:**

- LabWare is the designated system of record for laboratory samples, testing workflows, results, and associated laboratory records within its configured scope.
- Instrument integration middleware provides the assumed exchange layer between laboratory instruments and LabWare.
- MasterControl manages applicable formal quality events and controlled quality records.
- SAP S/4HANA is the designated enterprise system for manufacturing, material, product, and inventory records within its configured scope.
- Audit trail functionality and actual record exchange configurations require technical validation.

**Illustrative finding – GAP-05: Inconsistent Data Integrity and Record Traceability Controls**

| Attribute | Assessment |
|---|---|
| Severity | High |
| Domain | Data Integrity |
| Related Requirements | BR-06, BR-07 |
| Illustrative condition | LabWare provides the central laboratory information environment, but enterprise requirements for data corrections, result changes, audit review, instrument data exchange, and cross-system record traceability are not consistently documented in the scenario. |
| Potential impact | Reduced confidence in laboratory records, difficulty reconstructing activities, incomplete traceability, and increased risk during investigations or audits. |
| Recommended action | Establish an enterprise data integrity standard defining record lifecycle controls, correction practices, audit trail expectations, instrument data traceability, review responsibilities, and evidence retention. |

**Technical considerations:**

The assessment should examine how laboratory records are created, modified, reviewed, and retained across the relevant systems.

Important control points include:

| Control Area | Technical Detail to Evaluate |
|---|---|
| Record creation | Unique sample and test identifiers, required fields, timestamps, and user attribution in LabWare |
| Result entry | Data validation, permitted values, units of measure, and required supporting information |
| Result correction | Original value preservation, correction reason, user identity, date, and approval |
| Review and approval | Role-based authorization, review status, and approval evidence where applicable |
| Audit trail | User, activity, timestamp, affected record, previous value, updated value, and reason where supported |
| Record relationships | Traceability among samples, tests, results, equipment, procedures, instrument data, and quality events |
| Instrument data | Traceability between instrument-generated information, middleware exchanges, and LabWare records |
| Quality events | Relationships between LabWare records and associated MasterControl deviations or investigations |
| Business information | Traceability between laboratory records and relevant SAP S/4HANA product, material, or batch information |
| Record retention | Retention periods, archival, retrieval, and authorized disposition |
| Reporting | Accuracy, source identification, and protection against unauthorized alteration |

A key distinction is that the existence of an audit trail feature does not automatically establish effective audit governance. The organization must also define which events require review, who performs that review, how exceptions are handled, and how evidence is retained.

Cross-system traceability must also distinguish between authoritative records and supporting references. For example, LabWare maintains laboratory results, while MasterControl maintains formal quality event records within its configured scope. Neither system should be assumed to replace the other's record responsibilities.

**Validation required:**

- Review LabWare audit trail capabilities and configuration.
- Examine sample and result correction workflows.
- Verify whether original values and change history remain accessible.
- Review approval permissions and electronic signature functionality, if present.
- Determine how instrument data is transferred and reconciled through middleware.
- Review relationships between LabWare records and MasterControl quality events.
- Determine how relevant SAP S/4HANA identifiers are associated with laboratory records.
- Determine how records are retained and retrieved.
- Identify applicable regulatory or contractual record requirements.

### 4.6 Documentation and Records Management

**Assessment objective:** Determine whether system and laboratory documentation is controlled consistently across the enterprise.

**Established environment:**

- MasterControl Quality Excellence is the selected QMS platform for controlled quality documentation and formal quality records within its configured scope.
- Microsoft 365 supports general document authoring, spreadsheets, collaboration, and working materials.
- LabWare maintains laboratory execution records and results within its configured scope.
- ServiceNow maintains IT service and change management records.
- SAP S/4HANA maintains applicable enterprise manufacturing and material records.
- Documentation and operating practices are not fully consistent between the two laboratory locations.

**Illustrative finding – GAP-06: Fragmented Documentation and Records Governance**

| Attribute | Assessment |
|---|---|
| Severity | High |
| Domain | Documentation and Records |
| Related Requirements | BR-02, BR-03 |
| Illustrative condition | The organization has designated MasterControl as its controlled quality document platform and Microsoft 365 for general document authoring, but documentation and record responsibilities are not consistently standardized across the two laboratory locations or clearly mapped to their authoritative systems. |
| Potential impact | Use of outdated procedures, inconsistent work practices, incomplete records, and difficulty demonstrating approved operating practices. |
| Recommended action | Establish a controlled documentation and records standard defining document ownership, approval, revision, distribution, retention, retrieval, and system-of-record boundaries. |

**Technical considerations:**

- Identify the authoritative document repository and applicable record system for each information type.
- Examine MasterControl document versioning and approval workflows.
- Determine how approved procedures are made available to both laboratory locations.
- Establish how working documents created in Microsoft 365 are submitted for controlled review and approval.
- Determine how access and editing permissions are controlled.
- Review document retention and archival capabilities.
- Identify relationships between LabWare records and controlled procedures.
- Establish how obsolete documents are withdrawn from use.
- Determine whether ServiceNow change records reference associated controlled document updates.
- Determine how system-generated records are retained independently of operational reports.
- Clarify the distinction between working documents, controlled documents, and formal system records.

The initial system-of-record boundaries are:

| Information Type | Designated System |
|---|---|
| Controlled quality procedures and approved quality documents | MasterControl |
| Working documents and collaboration materials | Microsoft 365 |
| Laboratory samples, test assignments, and results | LabWare |
| IT incidents, service requests, and change records | ServiceNow |
| Enterprise manufacturing and material records | SAP S/4HANA |

**Validation required:**

- Inventory current document repositories.
- Review representative procedures and work instructions in MasterControl.
- Examine revision and approval histories.
- Compare document-control practices across both locations.
- Identify records maintained outside their designated systems.
- Review Microsoft 365 document practices and controlled-document submission procedures.
- Determine how supporting records are linked across systems.
- Confirm retention and disposition requirements.

### 4.7 Technical Operations and System Resilience

**Assessment objective:** Determine whether the LIMS has defined operational controls supporting availability, recovery, monitoring, and technical support.

**Established environment:**

- LabWare operates within a hybrid deployment model using Microsoft Azure and on-premises infrastructure.
- IT is responsible for enterprise infrastructure and technical service delivery.
- ServiceNow is the selected platform for IT incidents, service requests, and change coordination.
- Instrument integration middleware supports laboratory instrument data exchange.
- The precise allocation of LabWare application services, database services, storage, and middleware between Azure and on-premises resources remains subject to discovery.

**Illustrative finding – GAP-07: Incomplete Operational Resilience Governance**

| Attribute | Assessment |
|---|---|
| Severity | High |
| Domain | IT Operations and Resilience |
| Related Requirements | BR-01, BR-09 |
| Illustrative condition | MCT has an established hybrid infrastructure model and an IT service management platform, but application-specific service ownership, recovery expectations, and evidence of operational control have not been established in the scenario. |
| Potential impact | Unclear recovery responsibilities, extended service interruption, loss of operational visibility, and uncertainty regarding record recoverability. |
| Recommended action | Establish an application operations standard covering monitoring, backup, recovery, incident response, service ownership, and supporting infrastructure dependencies. |

**Technical considerations:**

The assessment should examine the LabWare operational architecture and its supporting services across Azure and on-premises infrastructure.

| Technical Area | Assessment Considerations |
|---|---|
| Hosting | Azure and on-premises allocation, infrastructure ownership, and dependencies |
| Environments | Production, test, development, and training environments where applicable |
| Application services | LabWare application components, dependencies, service availability, and maintenance |
| Database services | Database ownership, availability, backup, and recovery responsibilities |
| Integration middleware | Hosting, availability, monitoring, and dependencies supporting instrument data exchange |
| Backup | Scope, frequency, retention, encryption, and monitoring |
| Recovery | Recovery Time Objective (RTO), Recovery Point Objective (RPO), restoration procedures, and testing |
| Monitoring | Application availability, resource utilization, service failures, and alert escalation |
| Incident management | ServiceNow incident classification, ownership, escalation, and communication |
| Vendor support | LabWare support agreements, escalation arrangements, and service dependencies |
| Infrastructure security | Administrative access, network connectivity, and security monitoring |

RTO represents the target time to restore a service after disruption. RPO represents the maximum acceptable period of data loss measured in time. Both should be established according to business impact and approved service requirements rather than assumed.

ServiceNow provides the designated IT service management environment, but the effectiveness of operational controls depends on defined ownership, documented procedures, monitoring, and evidence.

**Validation required:**

- Confirm the Azure and on-premises hosting architecture.
- Determine the allocation of LabWare application and database components.
- Identify middleware and instrument integration dependencies.
- Review backup schedules and retention settings.
- Obtain evidence of restoration testing.
- Identify monitoring and alerting capabilities.
- Review ServiceNow incident records and support procedures.
- Establish application availability and recovery expectations.
- Determine responsibilities for infrastructure, application, and integration recovery.

### 4.8 Enterprise Integrations and Information Exchange

**Assessment objective:** Determine whether information exchanges between LabWare and other enterprise systems are identified, controlled, monitored, and supported.

**Established environment:**

- LabWare is the central laboratory information platform.
- SAP S/4HANA supports manufacturing, material, product, and inventory processes.
- MasterControl supports controlled quality documentation and formal quality management records.
- Microsoft Entra ID is the selected enterprise identity platform.
- ServiceNow supports IT service and change management.
- Laboratory instruments exchange data with LabWare through integration middleware.
- The specific interfaces, exchange mechanisms, and integration configurations have not been confirmed.

**Illustrative finding – GAP-08: Insufficient Integration and Interface Governance**

| Attribute | Assessment |
|---|---|
| Severity | Moderate |
| Domain | Enterprise Architecture and Integration |
| Related Requirements | BR-01, BR-06, BR-09 |
| Illustrative condition | The enterprise systems and logical information relationships are identified, but specific interfaces, data ownership, integration responsibilities, and information reconciliation practices have not been documented or validated in the scenario. |
| Potential impact | Inconsistent information, interface failures, duplicate data entry, unclear ownership, and incomplete traceability. |
| Recommended action | Establish an integration inventory and interface governance process documenting system relationships, data ownership, technical dependencies, monitoring, and exception handling. |

**Technical considerations:**

Potential integration and information exchange areas include:

- Microsoft Entra ID authentication and identity information for LabWare.
- SAP S/4HANA material, product, batch, and manufacturing information.
- Laboratory results or status information exchanged between LabWare and enterprise business processes.
- MasterControl controlled procedure references and quality event relationships.
- ServiceNow technical incident and change records associated with LabWare and supporting systems.
- Laboratory instrument data exchanged through integration middleware.
- Azure and on-premises infrastructure services supporting application and interface availability.
- Microsoft 365 working documents submitted for controlled review and publication through MasterControl.

The assessment should determine whether exchanges occur through application programming interfaces (APIs), middleware, managed file transfers, instrument interfaces, or documented manual processes.

For each confirmed interface, document:

1. Source and destination systems.
2. Business and technical owners.
3. Data elements and identifiers exchanged.
4. Exchange mechanism and frequency.
5. Authentication and authorization.
6. Encryption and transmission protection.
7. Error detection and handling.
8. Reconciliation and recovery procedures.
9. Logging and monitoring.
10. Change and version management.
11. Record ownership and retention responsibilities.

No specific integration technology, direct connection, or automated exchange is assumed to exist until confirmed through discovery.

**Validation required:**

- Obtain system interface inventories.
- Review architecture and data flow diagrams.
- Identify Microsoft Entra ID and LabWare authentication arrangements.
- Determine whether SAP S/4HANA exchanges material, product, batch, or laboratory information with LabWare.
- Determine how LabWare and MasterControl reference related quality information.
- Identify instrument connectivity and middleware configurations.
- Examine interface error handling and reconciliation.
- Identify dependencies on third-party services.
- Establish ownership for interface monitoring and support.

## 5. Consolidated Gap Register

The following register summarizes the illustrative findings and their relative priority.

| Gap ID | Assessment Domain | Illustrative Gap | Severity | Priority |
|---|---|---|---|---|
| GAP-01 | Enterprise Governance | Incomplete enterprise ownership model | High | 1 |
| GAP-02 | Laboratory Operations | Inconsistent procedures and workflow governance | High | 2 |
| GAP-03 | Identity and Access | Inconsistent LIMS access governance | High | 3 |
| GAP-04 | Configuration Management | Incomplete LIMS configuration and change control | High | 4 |
| GAP-05 | Data Integrity | Inconsistent data integrity and record traceability controls | High | 5 |
| GAP-06 | Documentation and Records | Fragmented documentation and records governance | High | 6 |
| GAP-07 | IT Operations | Incomplete operational resilience governance | High | 7 |
| GAP-08 | Integration Governance | Insufficient integration and interface governance | Moderate | 8 |

Priority represents the proposed sequence for addressing the gaps in the governance initiative. It is not a numerical risk score or a claim that one gap is more severe than another in every operational context.

## 6. Cross-Functional Governance Implications

The findings demonstrate that the governance challenges are interconnected. No single department can establish effective LIMS governance independently.

### 6.1 Laboratory Operations

Laboratory Operations should:

- Own laboratory business processes.
- Define operational requirements and workflow expectations.
- Approve laboratory-specific process variations.
- Establish responsibility for LabWare sample and result workflows.
- Participate in user access and role definition.
- Support validation of laboratory records and operational procedures.
- Coordinate with QA on controlled procedures and quality requirements.
- Participate in instrument integration governance where laboratory workflows are affected.

### 6.2 Quality Assurance

QA should:

- Establish quality oversight requirements.
- Govern controlled documentation and quality records in MasterControl.
- Define review and approval expectations.
- Establish data integrity and record traceability requirements.
- Evaluate changes that may affect quality processes or records.
- Maintain applicable quality evidence and oversight records.
- Define expectations for laboratory result review and approval.
- Participate in cross-system traceability and record governance.

### 6.3 Information Technology

IT should:

- Govern Microsoft Entra ID and enterprise identity services.
- Manage Azure and on-premises infrastructure services.
- Support LabWare technical administration and application operations.
- Govern ServiceNow IT service and change management.
- Establish technical security and configuration controls.
- Maintain infrastructure and service documentation.
- Support backup, recovery, monitoring, and incident management.
- Coordinate technical changes and system dependencies.
- Support instrument integration middleware and enterprise interface operations.
- Coordinate technical support for MasterControl and other enterprise applications.

### 6.4 Shared Governance Responsibilities

The following responsibilities require coordination:

- LabWare business and technical ownership.
- Application configuration and change approval.
- User role and permission governance.
- Data integrity and audit trail oversight.
- Controlled documentation and records management.
- System integration and information exchange.
- Incident escalation and business continuity.
- System-of-record boundary management.
- Governance review and control effectiveness.

A formal responsibility assignment model should be established in the next deliverable.

## 7. Technical Discovery and Validation Plan

Before finalizing the enterprise governance framework, MCT should validate the technical environment and the illustrative gaps.

### 7.1 Required Technical Artifacts

| Artifact | Purpose | Primary Source |
|---|---|---|
| LabWare product and architecture documentation | Establish application, hosting, and platform components | IT / Laboratory Operations / Vendor |
| Environment inventory | Identify production and nonproduction environments across Azure and on-premises infrastructure | IT |
| User and role matrix | Establish access assignments and permissions | IT / Laboratory Operations |
| Microsoft Entra ID integration documentation | Establish identity, authentication, and provisioning arrangements | IT |
| Application configuration inventory | Identify managed settings and configuration ownership | LIMS Administrator |
| ServiceNow change records | Evaluate change approval, testing, and deployment practices | IT / QA |
| Audit trail configuration documentation | Establish system logging and traceability capabilities | LIMS Administrator |
| Backup and recovery documentation | Evaluate data protection and restoration practices | IT |
| Infrastructure architecture documentation | Identify Azure and on-premises dependencies and responsibilities | IT |
| Interface inventory and data flow diagrams | Identify system connections and information exchanges | IT / System Owners |
| Instrument integration documentation | Establish middleware, instrument connectivity, and data exchange | IT / Laboratory Operations |
| Controlled document inventory | Establish authoritative procedures and records | QA |
| MasterControl configuration documentation | Establish document-control and quality event workflows | QA / IT |
| Laboratory workflow documentation | Compare enterprise and local operating practices | Laboratory Operations |
| SAP information exchange documentation | Establish enterprise material and manufacturing data relationships | Enterprise Business Owners / IT |

### 7.2 Technical Review Activities

The following activities are recommended:

- Review the LabWare architecture and hybrid hosting model.
- Identify application, database, and integration dependencies.
- Review Microsoft Entra ID authentication and account management arrangements.
- Review representative LabWare role and permission configurations.
- Examine ServiceNow change and release records.
- Review audit trail capabilities and representative record histories.
- Examine backup and recovery procedures for Azure and on-premises components.
- Review documented system interfaces and error-handling practices.
- Examine MasterControl controlled-document and quality