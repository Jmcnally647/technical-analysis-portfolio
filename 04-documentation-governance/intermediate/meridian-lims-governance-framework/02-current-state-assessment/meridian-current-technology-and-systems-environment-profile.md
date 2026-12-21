# Meridian Chemical Technologies – Current Technology & Systems Environment Profile

**Document ID:** MCT-ANL-009-02  
**Document Status:** Initial Environment Profile – Fictional Scenario  
**Version:** 1.1  
**Classification:** Internal – Illustrative Project Documentation  
**Related Document:** Meridian Chemical Technologies – Business Context & Requirements Assessment

---

## 1. Purpose and Overview

This document establishes the logical technology and systems environment supporting laboratory operations at Meridian Chemical Technologies (MCT).

The profile provides the technical foundation for evaluating the current governance environment surrounding MCT's enterprise Laboratory Information Management System (LIMS). It identifies the selected enterprise technology platforms, their functional responsibilities, logical information flows, ownership areas, and technical considerations that must be understood before assessing governance gaps.

MCT operates two laboratory locations using an established enterprise LIMS. Although the platform provides a shared technology foundation, the organization has identified inconsistencies in documentation, operational practices, and governance between locations.

The LIMS operates within a broader enterprise environment that includes Microsoft infrastructure services, IT service and change management, quality management, enterprise resource planning, and laboratory instrument integration capabilities.

The purpose of this profile is to establish how the LIMS fits into the broader Information Technology (IT), Quality Assurance (QA), Laboratory Operations, and enterprise business environment.

The selected products and deployment characteristics documented here are fictional scenario assumptions. They provide a consistent technical baseline for the project deliverables and are not representations of a verified real-world MCT installation.

Specific product versions, licensing arrangements, infrastructure configurations, database technologies, network topology, interface specifications, and detailed security configurations remain subject to technical discovery.

## 2. Environment Overview

### 2.1 Enterprise Technology Environment

MCT maintains an enterprise technology environment supporting corporate operations, laboratory activities, manufacturing, quality management, and business administration.

The organization uses a Microsoft-centered infrastructure environment supplemented by specialized enterprise applications.

The established technology baseline is:

| Technology Area | Selected Platform | Primary Function |
|---|---|---|
| Laboratory Information Management System (LIMS) | LabWare LIMS | Manages laboratory samples, testing workflows, results, reviews, and laboratory records. |
| IT service and change management | ServiceNow IT Service Management | Manages IT incidents, service requests, change requests, approvals, and technical support records. |
| Identity and access management | Microsoft Entra ID | Provides enterprise identity, authentication, account lifecycle, and access management capabilities. |
| Cloud infrastructure | Microsoft Azure | Provides cloud infrastructure and supporting enterprise technology services. |
| On-premises infrastructure | Microsoft-centered enterprise infrastructure | Supports local computing, storage, connectivity, and applications or services requiring on-premises resources. |
| Quality Management System (QMS) | MasterControl Quality Excellence | Supports controlled quality documentation, deviations, corrective and preventive actions, and quality records. |
| Enterprise Resource Planning (ERP) | SAP S/4HANA | Supports manufacturing, materials, inventory, product, and enterprise business processes. |
| Productivity and collaboration | Microsoft 365 | Supports document authoring, spreadsheets, collaboration, and general business productivity. |

The technology baseline establishes the assumed platforms and their intended responsibilities. It does not establish the specific product versions, modules, licensing tiers, configurations, or technical implementation details.

### 2.2 Hybrid Infrastructure Model

MCT uses a hybrid infrastructure model combining Microsoft Azure services with on-premises enterprise resources.

This approach accommodates centralized enterprise technology management while supporting laboratory-specific operational requirements, local connectivity, and applications or services that may depend on on-premises resources.

The hybrid environment may include:

- Azure-hosted application and infrastructure services.
- On-premises computing, storage, and network resources.
- Secure connectivity between corporate infrastructure, Azure, and laboratory locations.
- Centralized enterprise identity and access management.
- Infrastructure monitoring, security, backup, and recovery services.
- Local connectivity components supporting laboratory instruments and operational systems.

The precise allocation of application services, databases, middleware, and supporting infrastructure between Azure and on-premises environments has not been established.

The term *hybrid deployment* describes the overall infrastructure model. It does not imply that an individual application's database or application components are necessarily distributed across both environments.

### 2.3 Laboratory Technology Environment

Each MCT laboratory depends on technology to support sample handling, testing, results management, equipment records, and quality review.

LabWare LIMS serves as the central laboratory information platform across both locations.

The LIMS is supported by enterprise technology services and operates within a broader environment that includes:

- Microsoft Entra ID for enterprise identity and access management.
- Azure and on-premises infrastructure for hosting and supporting services.
- ServiceNow for IT service management and technical change coordination.
- MasterControl for controlled quality documentation and quality management processes.
- SAP S/4HANA for enterprise manufacturing, material, product, and inventory information.
- Laboratory instruments and integration middleware for instrument-generated data exchange.
- Microsoft 365 for general document authoring and collaboration.

The two laboratory locations perform comparable core functions. Differences in equipment, testing capabilities, and local operational requirements may influence how individual workflows are performed.

The governance model must distinguish between:

- Enterprise processes that should be standardized.
- Laboratory-specific procedures justified by operational or technical requirements.
- Local variations resulting from historical practices or inconsistent governance.
- Technical differences that require further assessment before standardization decisions are made.

## 3. Information Technology Environment

### 3.1 Identity and Access Management

Microsoft Entra ID is the selected enterprise identity and access management platform for MCT.

It provides the assumed foundation for enterprise identity, authentication, and account lifecycle management across supported applications and services.

For the LIMS environment, access management should address:

- User account creation, modification, and termination.
- Enterprise identity and authentication integration.
- Role-based access assignments.
- Authentication requirements.
- Privileged and administrative access.
- Periodic access reviews.
- Separation of incompatible responsibilities where appropriate.
- Documentation and approval of access changes.

**Ownership:** IT is responsible for enterprise identity services and supporting technical access controls. Laboratory Operations and QA provide business and quality input regarding appropriate LIMS permissions.

**System boundary:** Microsoft Entra ID manages enterprise identity and authentication capabilities. LabWare remains responsible for application-level roles, permissions, and functional authorization according to its configuration.

The precise integration between LabWare and Microsoft Entra ID, including single sign-on, account provisioning, role mapping, and privileged access arrangements, remains subject to technical discovery.

### 3.2 Infrastructure and Hosting

MCT uses Microsoft Azure and on-premises infrastructure to support its enterprise technology environment.

The LIMS follows a hybrid deployment model, with application and supporting services distributed across cloud and on-premises resources according to operational requirements.

Infrastructure governance should address:

- Application hosting and infrastructure ownership.
- Production and nonproduction environments.
- Infrastructure maintenance responsibilities.
- Connectivity between Azure and laboratory locations.
- System availability expectations.
- Backup and recovery arrangements.
- Disaster recovery responsibilities.
- Infrastructure monitoring and escalation procedures.
- Dependencies on external service providers.
- Security boundaries and administrative access.

**Ownership:** IT manages enterprise infrastructure and coordinates technical service delivery. Application-specific responsibilities are shared with designated system owners and support personnel.

**System boundary:** Azure and on-premises infrastructure provide the underlying hosting and technical services. LabWare remains the designated laboratory application. Infrastructure management does not replace the business ownership or functional governance of the LIMS.

The specific allocation of application services, database services, storage, backup components, and integration middleware between Azure and on-premises resources requires technical validation.

### 3.3 Technical Support and Service Management

ServiceNow IT Service Management is the selected platform for coordinating IT service management activities.

For the MCT scenario, ServiceNow provides the primary system for tracking:

- IT incidents.
- Service requests.
- Problem records.
- System change requests.
- Change approvals and implementation status.
- Technical support activities.
- Service-related documentation and evidence.

The support model must distinguish between:

| Support Area | Expected Responsibility |
|---|---|
| Laboratory functional support | Investigates workflow and business-process questions. |
| LIMS application support | Investigates application behavior, configuration, and technical issues. |
| Infrastructure support | Addresses hosting, connectivity, and underlying platform issues. |
| Identity and access support | Coordinates enterprise account and authentication issues. |
| Quality support | Evaluates issues affecting controlled records, procedures, or data integrity. |
| Instrument integration support | Investigates middleware, instrument connectivity, and data exchange issues. |
| Vendor support | Provides product-level assistance when applicable. |

**Ownership:** IT manages the ServiceNow service management environment and coordinates technical support processes. Laboratory Operations owns laboratory functional processes. QA evaluates issues with potential quality or data integrity implications.

**System boundary:** ServiceNow is the system of record for IT service and change management activities. It is not the system of record for laboratory samples, test results, or controlled quality documents.

The detailed support organization, escalation paths, service-level expectations, and vendor support arrangements require discovery.

### 3.4 Change and Configuration Management

Changes to LabWare and its supporting environment may affect laboratory operations, system functionality, data integrity, and controlled processes.

ServiceNow provides the designated platform for recording and coordinating IT change requests and associated approvals.

The governance model should establish controls for:

- Change requests and business justification.
- Impact assessment.
- Technical and quality review.
- Approval before implementation.
- Testing and acceptance.
- Deployment authorization.
- Configuration and version records.
- Post-implementation review.
- Emergency changes and retrospective approval, where appropriate.

The change lifecycle must account for both technical changes managed by IT and functional or procedural changes owned by Laboratory Operations and QA.

For example, a proposed LabWare configuration change may require:

1. A change request recorded in ServiceNow.
2. Business impact assessment by Laboratory Operations.
3. Quality impact assessment by QA.
4. Technical assessment by the designated LIMS application administrator and IT.
5. Testing and documented acceptance before production implementation.
6. Authorized deployment and implementation evidence.
7. Appropriate updates to controlled documentation and configuration records.

The specific ServiceNow workflow, approval routing, change categories, and integration with LabWare configuration records remain subject to discovery.

### 3.5 Endpoint, Network, and Security Services

MCT's Microsoft-centered enterprise environment includes supporting endpoint, network, and security capabilities.

These services provide the technical foundation for authorized access to enterprise systems and communication between corporate infrastructure, Azure, laboratory locations, and connected devices.

Governance considerations include:

- Endpoint configuration and security maintenance.
- Approved software and workstation management.
- Network segmentation and secure connectivity.
- Administrative access to infrastructure and applications.
- Security monitoring and event escalation.
- Protection of laboratory and enterprise information.
- Remote support and third-party access.
- Vulnerability and patch management.

The specific endpoint management, network security, monitoring, and security tooling products are not established by this profile and remain technical discovery items.

## 4. Quality Assurance Systems and Processes

### 4.1 Quality Management Environment

MasterControl Quality Excellence is the selected QMS platform for MCT.

It provides the assumed enterprise environment for controlled quality documentation, quality events, deviations, and corrective and preventive action processes.

The quality environment supports governance activities including:

- Controlled document creation, review, approval, and revision.
- Quality event and deviation management.
- Corrective and preventive action tracking.
- Quality record management.
- Document and record traceability.
- Quality review and approval responsibilities.

**Ownership:** QA is responsible for quality governance and oversight. Laboratory Operations is responsible for implementing applicable approved procedures within laboratory activities. IT supports the technical operation of the platform.

**System boundary:** MasterControl is the designated system for controlled quality documents and formal quality records within its configured scope. It does not replace LabWare as the system of record for laboratory execution records and test results.

The specific MasterControl modules, workflows, configuration, and integration with other systems require discovery.

### 4.2 Controlled Documentation and Records

Controlled documentation establishes the approved procedures, work instructions, standards, and supporting records used by laboratory personnel.

MCT uses Microsoft 365 for general document authoring, spreadsheets, collaboration, and working materials. MasterControl provides the designated controlled-document and quality record management environment.

This distinction is important: a document created or stored in Microsoft 365 does not automatically become an approved controlled quality document.

The documentation governance model should establish:

- Where working documents and drafts are maintained.
- How controlled documents are submitted for review and approval.
- How approved documents are released and made available to laboratory personnel.
- How revisions are communicated across both laboratory locations.
- How obsolete documents are withdrawn or retained.
- How records are protected from unauthorized modification or deletion.
- How retention and retrieval requirements are established.
- How document-control practices are kept consistent across both locations.

**Ownership:** QA is responsible for quality oversight and controlled-document requirements. Laboratory Operations ensures that applicable procedures are implemented within laboratory activities. IT supports the technical platforms.

### 4.3 Deviations and Corrective Action Management

Laboratory activities may generate deviations, nonconformances, investigation records, and corrective or preventive actions.

MasterControl is the selected platform for managing formal quality events and associated corrective and preventive action processes within its configured scope.

Relevant governance considerations include:

- Issue identification and documentation.
- Investigation ownership.
- Impact assessment.
- Review and approval responsibilities.
- Corrective and preventive action tracking.
- Closure authorization.
- Links between quality events and affected samples, results, equipment, or procedures.
- Appropriate references to supporting LabWare and ServiceNow records.

The exact integration between MasterControl and LabWare has not been established. Cross-system traceability may rely on direct integration, record references, or controlled procedures depending on the implemented capabilities.

### 4.4 Equipment and Calibration Records

Laboratory equipment must be maintained and monitored in accordance with applicable operational and quality requirements.

Equipment inventories, maintenance records, calibration information, and equipment status may be maintained through dedicated applications, controlled quality records, or other approved systems.

MasterControl provides the designated quality management environment for applicable controlled equipment and calibration records within its configured scope.

LabWare may reference equipment identifiers or relevant equipment status as part of laboratory workflows, subject to its actual configuration.

The assessment should establish:

- Where authoritative equipment records are maintained.
- Who owns equipment inventory and maintenance information.
- How calibration status is reviewed and communicated.
- How equipment status affects laboratory testing authorization.
- Whether equipment records are referenced or exchanged between LabWare and MasterControl.
- How equipment-related exceptions are documented and approved.

The precise system configuration and record ownership arrangements require discovery.

## 5. Laboratory Information Management System Environment

### 5.1 LIMS Identification and Role

LabWare LIMS is the selected enterprise laboratory information platform for MCT.

The system supports laboratory activities across both locations and provides the central application environment for managing laboratory samples, testing workflows, results, and associated records.

The assumed deployment model is hybrid, using a combination of Microsoft Azure and on-premises infrastructure.

LabWare is the designated system of record for laboratory execution information within its configured scope.

The system is expected to provide or support the following functional capabilities:

| Functional Area | Description |
|---|---|
| Sample management | Sample identification, registration, tracking, and status management. |
| Test management | Association of samples with required tests and testing activities. |
| Results management | Recording, reviewing, and maintaining laboratory test results. |
| Workflow management | Coordination of sample processing and laboratory activities. |
| Review and approval | Review and authorization of applicable results and records. |
| User and role administration | Management of application users, roles, and permissions. |
| Auditability | Recording of relevant system activity and changes, subject to product capabilities and configuration. |
| Reporting | Access to laboratory information and operational reporting. |
| Equipment references | Association of laboratory activities with relevant equipment information, where supported. |
| Instrument data exchange | Receipt of instrument-generated data and results through configured integration components. |

This functional description represents the expected scope of the MCT enterprise laboratory platform. The availability and configuration of individual capabilities must be verified.

### 5.2 LIMS Deployment and Hosting Model

MCT uses a hybrid deployment model for LabWare LIMS.

The environment combines Azure-hosted services and on-premises resources to support enterprise application operations and laboratory connectivity.

The architecture is intended to provide centralized enterprise technology oversight while accommodating local operational requirements at both laboratory locations.

The following architectural characteristics are established scenario assumptions:

- LabWare operates as the shared enterprise LIMS across both laboratory locations.
- Its supporting environment uses both Azure and on-premises infrastructure.
- Infrastructure and hosting responsibilities fall under IT governance.
- Laboratory Operations owns the business processes supported by the LIMS.
- QA oversees applicable quality and data integrity requirements.
- Application-level configuration and administration responsibilities require formal assignment.

The exact placement of application services, database services, storage, backup components, and supporting services has not been established.

The project will not assume a specific database engine, operating system, server configuration, network topology, or product version.

### 5.3 Laboratory User Roles

LabWare is expected to support different user responsibilities based on laboratory operations and governance requirements.

Potential role categories include:

- Laboratory analysts and technicians.
- Laboratory supervisors.
- Laboratory management.
- QA reviewers and approvers.
- LIMS application administrators.
- IT support personnel.
- Other authorized business or technical users.

Role definitions should reflect actual job responsibilities and the principle of granting only the access necessary to perform assigned duties.

Enterprise identity is managed through Microsoft Entra ID where supported. Application-level roles and permissions remain subject to LabWare configuration.

The assessment should identify whether role definitions are standardized across locations and whether differences are justified by legitimate operational requirements.

### 5.4 Sample and Results Lifecycle

LabWare supports information associated with laboratory samples and testing activities.

At a logical level, the lifecycle may include:

1. Sample request, receipt, or registration.
2. Sample identification and tracking.
3. Test assignment and work scheduling.
4. Laboratory testing and result entry.
5. Results review and approval.
6. Final status determination and reporting.
7. Record retention and retrieval.

Additional activities may include retesting, investigations, corrections, cancellations, and disposition decisions.

The detailed workflow, approval requirements, and system-enforced controls must be confirmed through process discovery.

### 5.5 Instrument Integration and Middleware

MCT uses laboratory instrument integration middleware as the assumed mechanism for exchanging instrument-generated data and results with LabWare.

The middleware provides an intermediary integration layer between laboratory instruments and the enterprise LIMS.

This approach allows instrument connectivity to be managed through defined interfaces rather than assuming that every instrument communicates directly with LabWare.

The logical integration model includes:

- Laboratory instruments generating measurement data and associated information.
- Middleware receiving, processing, or routing instrument data.
- LabWare receiving applicable data and associating it with the appropriate sample and test records.
- Laboratory personnel reviewing results and resolving exceptions according to approved procedures.

The specific middleware product, instrument inventory, communication protocols, interface configurations, and data validation responsibilities have not been established.

The governance model must address:

- Ownership of instrument interfaces and middleware configuration.
- Authorization and approval of interface changes.
- Testing and acceptance of instrument integrations.
- Monitoring of failed or incomplete data exchanges.
- Reconciliation and exception handling.
- Traceability between instrument-generated information and LIMS records.
- Retention of relevant integration evidence.
- Technical support and escalation responsibilities.

The use of middleware is an established scenario assumption. The detailed implementation remains subject to discovery.

### 5.6 Audit Trails and Data Integrity

LabWare may maintain audit information documenting user activity, record changes, and relevant system events.

The assessment should establish:

- Which activities are captured by the system.
- Whether audit records identify the user, activity, date, and affected information.
- Whether audit records are protected from unauthorized alteration.
- How audit records are reviewed and retained.
- Whether changes to laboratory results require documented justification and approval.
- How corrections and invalidated results are handled.
- Whether audit information can be retrieved for investigations and quality reviews.
- How instrument-generated information and middleware exchanges are traceable to laboratory records.

Audit trail functionality should be evaluated based on actual system capabilities and configuration rather than assumed product features.

QA provides oversight of laboratory data integrity requirements. Laboratory Operations is responsible for following approved laboratory procedures, and IT supports the technical controls and availability of relevant system records.

## 6. Enterprise System Relationships and Information Flows

### 6.1 Logical System Architecture

The following model illustrates the selected enterprise technology environment and the primary logical relationships supporting MCT laboratory operations.

It represents the fictional scenario architecture rather than a verified infrastructure or interface design.

```mermaid
flowchart TD
    subgraph INFRA["Enterprise Infrastructure"]
        AZ["Microsoft Azure"]
        ON["On-Premises Infrastructure"]
        ID["Microsoft Entra ID"]
        M365["Microsoft 365"]
        SN["ServiceNow IT Service Management"]
    end

    subgraph LAB["Laboratory Environment"]
        INST["Laboratory Instruments"]
        MW["Instrument Integration Middleware"]
        LIMS["LabWare LIMS"]
        OPS["Laboratory Operations<br/>Two Laboratory Locations"]
    end

    subgraph QUALITY["Quality Environment"]
        MC["MasterControl Quality Excellence<br/>Controlled Documents and Quality Records"]
        QA["Quality Assurance"]
    end

    subgraph BUSINESS["Enterprise Business Environment"]
        SAP["SAP S/4HANA<br/>Manufacturing, Materials, and Inventory"]
    end

    AZ <-->|"Hybrid infrastructure services"| ON
    ID -->|"Identity and authentication"| LIMS
    AZ -->|"Hosting and infrastructure services"| LIMS
    ON -->|"Local connectivity and supporting services"| LIMS

    INST <-->|"Instrument data and results"| MW
    MW <-->|"Managed data exchange"| LIMS

    OPS <-->|"Laboratory workflows and records"| LIMS
    LIMS <-->|"Business and laboratory information<br/>subject to interface validation"| SAP

    QA <-->|"Quality oversight"| MC
    MC <-->|"Controlled procedures and quality record references"| LIMS

    SN -->|"IT incidents and change coordination"| LIMS
    M365 -->|"Working documents and collaboration"| MC

    classDef infrastructure fill:#dce9f7,stroke:#356b9a,color:#172b3d,stroke-width:1.5px
    classDef laboratory fill:#dcefe2,stroke:#378052,color:#173a25,stroke-width:1.5px
    classDef quality fill:#f8e9c8,stroke:#a97924,color:#38290f,stroke-width:1.5px
    classDef business fill:#e9e1f5,stroke:#7552a3,color:#302044,stroke-width:1.5px

    class AZ,ON,ID,M365,SN infrastructure
    class INST,MW,LIMS,OPS laboratory
    class MC,QA quality
    class SAP business
```

**Diagram interpretation:**

- LabWare is the central laboratory information platform.
- Azure and on-premises infrastructure provide the hybrid hosting and supporting technology environment.
- Microsoft Entra ID provides enterprise identity and authentication services.
- Instrument integration middleware provides the logical exchange layer between laboratory instruments and LabWare.
- ServiceNow coordinates IT incidents and technical changes affecting the LIMS environment.
- MasterControl supports controlled quality documentation and formal quality records.
- SAP S/4HANA supports enterprise manufacturing, materials, and inventory processes.
- Microsoft 365 supports document authoring and collaboration, while MasterControl remains the designated controlled quality document platform.

The arrows represent logical relationships and intended information exchanges. They do not confirm that direct application interfaces, automated integrations, or specific APIs have been implemented.

The actual integration methods may include direct interfaces, middleware, managed file exchanges, reports, manual entry, or documented procedures.

### 6.2 Information Exchange Considerations

Discovery should establish how information moves between LabWare and related enterprise systems.

| Source | Destination | Potential Information Exchange | Validation Required |
|---|---|---|---|
| Microsoft Entra ID | LabWare | Enterprise identity and authentication information | Authentication integration, account provisioning, role mapping |
| SAP S/4HANA | LabWare | Material, product, batch, or manufacturing context | Data ownership, interface direction, identifiers, reconciliation |
| LabWare | SAP S/4HANA | Laboratory results or status information relevant to business processes | Approved data exchange, timing, validation, exception handling |
| Laboratory instruments | Integration middleware | Instrument-generated measurements and data | Instrument inventory, protocols, interface ownership |
| Integration middleware | LabWare | Structured instrument data and results | Data mapping, validation, error handling, traceability |
| MasterControl | LabWare | Controlled procedure references and quality record relationships | Record ownership, references, document revision controls |
| LabWare | MasterControl | Quality event or investigation references, where applicable | Traceability and approved information exchange |
| ServiceNow | IT support personnel and system owners | Incidents, change requests, approvals, and implementation records | Workflow, ownership, evidence, escalation |
| Microsoft 365 | MasterControl | Working documents submitted for controlled review and publication | Document approval, controlled release, revision history |

For each identified information exchange, the assessment should document:

- Source and destination systems.
- Business owner and technical owner.
- Information exchanged.
- Exchange method.
- Frequency and timing.
- Error handling and reconciliation.
- Security and access requirements.
- Record ownership and retention responsibilities.
- Supporting evidence and traceability requirements.

### 6.3 System-of-Record Boundaries

MCT must distinguish between systems that support a process and systems designated as authoritative sources for specific records.

The initial scenario boundaries are:

| Information or Record Type | Designated System | Governance Boundary |
|---|---|---|
| Laboratory samples and sample status | LabWare LIMS | Authoritative laboratory sample records. |
| Laboratory test assignments and results | LabWare LIMS | Authoritative laboratory execution and result records. |
| Laboratory review and approval history | LabWare LIMS | Subject to configured workflows and audit capabilities. |
| Instrument-generated data exchanged with LIMS | Instrument integration environment and LabWare | Middleware supports exchange; LabWare maintains the associated laboratory record within its scope. |
| IT incidents and service requests | ServiceNow | Authoritative IT service management records. |
| IT change requests and approvals | ServiceNow | Authoritative IT change coordination records and associated evidence references. |
| Enterprise user identities | Microsoft Entra ID | Authoritative enterprise identity records. |
| Controlled quality documents | MasterControl | Authoritative approved quality documents within its configured scope. |
| Deviations and corrective actions | MasterControl | Authoritative formal quality event and action records within its configured scope. |
| Manufacturing and material information | SAP S/4HANA | Authoritative enterprise manufacturing and material records within its configured scope. |
| Working documents and collaboration materials | Microsoft 365 | Working and collaboration materials; not automatically controlled quality records. |
| Infrastructure configuration and operational records | Designated IT configuration and operational repositories | Exact repository and record ownership require discovery. |

These boundaries are the initial governance assumptions for the project. They must be validated against actual system capabilities, organizational requirements, and applicable record-retention obligations before implementation.

## 7. System Ownership and Governance Responsibilities

### 7.1 Initial Ownership Model

The following table establishes the initial ownership model for the selected environment.

It represents a proposed responsibility baseline that must be validated with MCT stakeholders.

| System or Area | Primary Ownership | Supporting Responsibilities |
|---|---|---|
| LabWare LIMS business processes | Laboratory Operations | Laboratory supervisors, analysts, process owners |
| LabWare technical administration | IT / Designated Application Administration | Vendor support and authorized technical personnel |
| LabWare functional configuration | Laboratory Operations | QA, IT, designated application administrators |
| Enterprise identity and access | IT | Security and application owners |
| Azure and on-premises infrastructure | IT | Infrastructure operations and security |
| ServiceNow IT Service Management | IT | System owners and change stakeholders |
| MasterControl quality processes | QA | Laboratory Operations and IT |
| SAP S/4HANA business processes | Designated Enterprise Business Owners | IT and applicable process owners |
| Instrument integration middleware | IT / Designated Integration Support | Laboratory Operations and application support |
| Laboratory instrument operations | Laboratory Operations | Equipment owners, QA, technical support |
| Controlled quality documentation | QA | Document owners and Laboratory Operations |
| System changes | Shared governance | Business approval, technical assessment, QA review, implementation |
| Laboratory data and records | Shared governance | Laboratory Operations, QA, and IT according to record type and system responsibility |
| Enterprise reporting | Designated Business Owners | QA, IT, Laboratory Operations, and reporting stakeholders |

### 7.2 Governance and Accountability Principles

The governance framework should establish clear accountability for the following responsibilities:

- **Business ownership:** Laboratory Operations owns laboratory business processes and defines operational requirements.
- **Quality oversight:** QA establishes quality expectations, oversees controlled documentation, and evaluates changes or issues affecting quality records and data integrity.
- **Technical ownership:** IT manages enterprise infrastructure, identity services, technical support, and applicable application operations.
- **Application administration:** Designated administrators manage authorized application configuration and technical maintenance.
- **Change authorization:** Business owners approve changes affecting their processes. QA reviews quality impact where applicable. IT assesses technical risk and coordinates authorized implementation.
- **Record ownership:** Each record type must have an identified business owner, authoritative system, retention requirement, and appropriate access controls.

Clear ownership is necessary to prevent gaps in approval authority, operational accountability, technical support, and record management.

The governance framework developed later in this initiative will formalize these responsibilities through defined roles, approval authorities, and supporting procedures.

## 8. Technical and Governance Discovery Requirements

The selected technology baseline establishes the major platforms and their intended responsibilities. The following discovery activities will validate implementation details and identify gaps between the intended environment and actual operational practices.

| ID | Discovery Area | Information Required | Primary Stakeholder |
|---|---|---|---|
| ENV-01 | LIMS identification | LabWare version, modules, licensing, vendor support arrangements | IT / Laboratory Operations |
| ENV-02 | Hosting and infrastructure | Azure and on-premises allocation, environments, infrastructure ownership, availability | IT |
| ENV-03 | Identity and access | Microsoft Entra ID integration, authentication, account lifecycle, role definitions, access reviews | IT / Laboratory Operations |
| ENV-04 | Application administration | LabWare administrative roles, configuration ownership, support responsibilities | IT / Laboratory Operations |
| ENV-05 | Quality systems | MasterControl modules, document repositories, deviation and corrective action workflows | QA |
| ENV-06 | System integrations | LabWare interfaces with SAP, MasterControl, Entra ID, and other systems | IT / System Owners |
| ENV-07 | Instrument integration | Middleware product, instrument inventory, communication protocols, data exchange | IT / Laboratory Operations |
| ENV-08 | Laboratory workflows | Sample, testing, review, approval, and exception workflows | Laboratory Operations |
| ENV-09 | Auditability | Audit trail capabilities, review practices, retention, and access | QA / IT |
| ENV-10 | Change management | ServiceNow change workflows, approval routing, testing, deployment, configuration records | IT / QA / Laboratory Operations |
| ENV-11 | Backup and recovery | Backup architecture, recovery procedures, testing, service expectations | IT |
| ENV-12 | Records management | Record ownership, retention, retrieval, archival, and disposition | QA / IT |
| ENV-13 | Site-level differences | Local workflows, equipment, permissions, procedures, and justified exceptions | Both Laboratory Locations |
| ENV-14 | Network and security | Network segmentation, laboratory connectivity, security monitoring, privileged access | IT |
| ENV-15 | Microsoft 365 document practices | Working document locations, controlled document submission, collaboration boundaries | QA / IT |
| ENV-16 | SAP information exchange | Material, product, batch, and laboratory data ownership and exchange requirements | Enterprise Business Owners / IT |

Discovery findings should be recorded with supporting evidence where available. Unverified statements should remain identified as assumptions or open questions.

## 9. Known Conditions, Assumptions, and Limitations

### 9.1 Established Scenario Conditions

The following conditions are established for the fictional MCT scenario:

- MCT operates two laboratory locations.
- Both locations use an existing enterprise LabWare LIMS.
- The LIMS uses a hybrid deployment model combining Azure and on-premises infrastructure.
- Laboratory instruments exchange data with the LIMS through integration middleware.
- MCT uses Microsoft Entra ID for enterprise identity and access management.
- MCT uses ServiceNow IT Service Management for IT incidents, service requests, and change management.
- MCT uses MasterControl Quality Excellence for controlled quality documentation and formal quality management processes.
- MCT uses SAP S/4HANA for enterprise manufacturing, material, product, and inventory processes.
- MCT uses Microsoft 365 for general document authoring and collaboration.
- The laboratories perform comparable core functions.
- Laboratory documentation, ownership, and operating practices are not fully consistent.
- Laboratory Operations is the business owner of laboratory processes.
- QA provides quality oversight.
- IT manages enterprise identity and infrastructure services.

These are fictional scenario assumptions used to establish a consistent basis for the portfolio deliverables.

### 9.2 Working Assumptions

The following assumptions provide a reasonable basis for initial analysis but require validation:

- LabWare supports sample tracking, test management, laboratory workflows, and results management.
- Different user roles exist within the LIMS.
- LabWare maintains relevant audit information according to its configured capabilities.
- Microsoft Entra ID supports centralized identity and authentication for applicable enterprise applications.
- ServiceNow is the primary system for IT change coordination and technical support records.
- MasterControl maintains approved quality documentation and applicable quality records.
- SAP S/4HANA is the authoritative enterprise source for applicable manufacturing and material information.
- Middleware provides a managed integration layer for laboratory instrument data exchange.
- Azure and on-premises infrastructure are subject to enterprise security, availability, backup, and recovery governance.
- Microsoft 365 is used for working documents, not as a substitute for the formal controlled quality document process.
- Some laboratory-specific process variations are legitimate and may need to be retained.

### 9.3 Items Requiring Discovery

The following information is not established and must not be treated as fact:

- LabWare product version, modules, licensing, and detailed configuration.
- Specific Azure and on-premises allocation of application, database, storage, and supporting services.
- Database technology, backup architecture, recovery objectives, and monitoring configuration.
- Instrument inventory, middleware product, communication protocols, and interface inventory.
- Specific LabWare integrations with SAP S/4HANA, MasterControl, and Microsoft Entra ID.
- Exact direction, frequency, and content of system information exchanges.
- ServiceNow configuration, change categories, approval routing, and workflow automation.
- MasterControl configuration, document-control workflows, and retention rules.
- Detailed Microsoft 365 document management and collaboration configuration.
- Network segmentation, laboratory connectivity, security boundaries, and third-party support access.
- Current access-control and administrative practices.
- Audit trail configuration and review procedures.
- Actual laboratory workflow differences.
- Applicable customer, contractual, regulatory, and accreditation obligations.

### 9.4 Assessment Limitations

This profile is a fictional, illustrative technical baseline. It is not the result of an actual system inspection, stakeholder interview, infrastructure review, security assessment, or laboratory audit.

Product names and platform selections are scenario assumptions. They do not establish that specific products, modules, integrations, or capabilities have been implemented or independently validated.

No conclusion regarding regulatory compliance, system security, technical adequacy, or laboratory accreditation should be drawn from this document alone.

The purpose of the profile is to provide a realistic and sufficiently defined technology context for evaluating governance requirements and developing the subsequent project deliverables.

## 10. Relationship to the Current-State Governance Gap Assessment

This environment profile provides the technical and organizational context for the current-state governance gap assessment.

The assessment will use the established business requirements and technology baseline to evaluate whether MCT has appropriate ownership, documented processes, controls, and oversight across the enterprise LIMS environment.

The assessment will focus on governance and operational consistency rather than attempting to redesign or replace the existing technology platform.

Specific areas of evaluation will include:

- Enterprise ownership and accountability across the selected systems.
- Consistency of laboratory processes and LIMS configuration governance.
- Identity and access management through Microsoft Entra ID and LabWare.
- IT service and change management through ServiceNow.
- Quality documentation and records governance through MasterControl.
- Laboratory data integrity, auditability, and instrument integration.
- Hybrid infrastructure and operational resilience.
- Information exchange and system-of-record boundaries.
- Differences between laboratory locations and the justification of local exceptions.

The resulting findings will inform the enterprise governance framework, documentation and records management standard, lifecycle workflow, traceability matrix, and implementation roadmap.

---

## Appendix A – Acronyms and Terminology

| Term | Definition |
|---|---|
| API | Application Programming Interface |
| Azure | Microsoft cloud computing platform |
| CAPA | Corrective and Preventive Action |
| ERP | Enterprise Resource Planning |
| IT | Information Technology |
| LIMS | Laboratory Information Management System |
| MCT | Meridian Chemical Technologies |
| M365 | Microsoft 365 |
| QA | Quality Assurance |
| QMS | Quality Management System |
| SSO | Single Sign-On |
| Audit trail | A record of relevant system activities and changes that supports traceability and review |
| Controlled document | A document managed through an established approval, revision, distribution, and retention process |
| Data integrity | The completeness, consistency, accuracy, and reliability of information throughout its lifecycle |
| Hybrid infrastructure | An environment combining cloud-based and on-premises technology resources |
| Instrument integration middleware | Software or services that facilitate controlled communication and data exchange between laboratory instruments and enterprise applications |
| Logical system relationship | A description of how systems or organizational functions relate, independent of specific technical implementation |
| Role-based access control | An approach to granting permissions according to defined user roles and responsibilities |
| System of record | The designated authoritative system for maintaining a specific category of business or operational information |

## Appendix B – Reference Framework

### B.1 Purpose and Authority

Meridian Chemical Technologies (MCT) establishes this reference framework as the foundation for its enterprise technology governance, laboratory operations, information security, quality management, and records management practices.

The standards, regulatory requirements, and control frameworks identified in this appendix are not merely informational references. MCT will use applicable requirements as the basis for its internal policies, procedures, system controls, and operational practices.

MCT departments and personnel responsible for the systems and processes within this initiative are expected to comply with:

- Applicable laws, regulations, and contractual obligations.
- External standards and control frameworks formally adopted by MCT.
- MCT internal governance directives, policies, standards, and approved procedures.

The applicability of external requirements must be evaluated against MCT's actual business activities, products, laboratory functions, customer obligations, and regulatory environment. Where a requirement does not apply, the rationale and applicability determination should be documented.

Where MCT elects to adopt a standard or control beyond its mandatory legal obligations, that adoption establishes an internal company requirement within the approved scope.

### B.2 External Standards and Control Frameworks

| Reference | Governance Application | MCT Application |
|---|---|---|
| [NIST Special Publication 800-53, Revision 5, including applicable updates](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) – Security and Privacy Controls for Information Systems and Organizations | Access control, auditability, configuration management, system integrity, contingency planning, and security oversight. | MCT adopts applicable controls as a baseline for enterprise system security and governance, tailoring implementation to organizational risk and business requirements. |
| [NIST Special Publication 800-92](https://csrc.nist.gov/pubs/sp/800/92/final) – Guide to Computer Security Log Management | Logging practices, event collection, retention, review, and accountability. | MCT uses applicable guidance to establish consistent logging and monitoring practices. The 2006 publication is the finalized edition; the Revision 1 publication identified by NIST is a draft and must not be treated as a finalized standard. |
| [ISO/IEC 17025:2017](https://www.iso.org/standard/17025) – General Requirements for the Competence of Testing and Calibration Laboratories | Laboratory competence, impartiality, consistent operations, equipment, technical records, and result reliability. | MCT adopts applicable principles as a laboratory governance baseline. Specific accreditation obligations or claims must be established separately and must not be assumed. |
| [OSHA 29 CFR 1910.1450](https://www.ecfr.gov/current/title-29/section-1910.1450) – Occupational Exposure to Hazardous Chemicals in Laboratories | Laboratory chemical hygiene and occupational safety requirements. | MCT must comply where its laboratory operations fall within the regulation's scope. |
| [OSHA 29 CFR 1910.1200](https://www.ecfr.gov/current/title-29/section-1910.1200) – Hazard Communication | Chemical hazard communication, classification, labeling, and safety information. | MCT must comply with applicable requirements for covered chemical operations and workplace activities. |
| [FDA 21 CFR Part 11](https://www.ecfr.gov/current/title-21/part-11) – Electronic Records; Electronic Signatures | Controls for electronic records and electronic signatures subject to applicable FDA requirements. | MCT must assess applicability based on regulated activities and associated electronic records or signatures. Where applicable, relevant controls must be incorporated into system governance and procedures. |
| [ASTM International Standards](https://www.astm.org/) | Technical methods, material specifications, testing practices, and measurement requirements. | MCT must use applicable approved methods and specifications based on product requirements, customer commitments, and relevant regulatory obligations. |

MCT must periodically review the applicability and currency of these references. Superseded, revised, or withdrawn publications must be evaluated before continued use.

### B.3 MCT Internal Governance Directives

The following proposed internal directives translate the external framework into organizational requirements. These are fictional MCT directives established for this illustrative initiative.

| Directive ID | Proposed Directive | Responsible Function |
|---|---|---|
| MCT-GOV-001 | Enterprise System Ownership and Governance | Enterprise Governance |
| MCT-IT-001 | Enterprise System Access Control | Information Technology |
| MCT-IT-002 | System Change and Configuration Management | Information Technology |
| MCT-QA-001 | Controlled Documentation and Records Management | Quality Assurance |
| MCT-QA-002 | Laboratory Data Integrity and Review | Quality Assurance |
| MCT-QA-003 | Laboratory Equipment and Calibration Records | Quality Assurance / Laboratory Operations |

These directives establish the expected internal policy structure. Their requirements, approval authorities, implementation responsibilities, and supporting procedures will be defined through the governance framework and subsequent project deliverables.

### B.4 Compliance and Implementation Expectations

MCT is expected to establish a documented process for translating applicable external and internal requirements into operational controls.

At a minimum, the process should include:

1. **Applicability determination:** Identify relevant laws, regulations, contractual requirements, and adopted standards.
2. **Requirements interpretation:** Identify the specific organizational, technical, and operational obligations.
3. **Control assignment:** Assign accountable business and technical owners.
4. **Policy and procedure development:** Establish approved directives, standards, and procedures.
5. **Implementation:** Incorporate requirements into applicable systems, workflows, and operational practices.
6. **Evidence and traceability:** Maintain records demonstrating implementation, review, and compliance.
7. **Periodic review:** Reassess applicability, control effectiveness, and changes to external requirements.

The governance and compliance traceability matrix developed through this initiative will connect applicable framework requirements to MCT business requirements, internal directives, assigned responsibilities, and implementation evidence.

---

## Appendix C – Document Governance

| Attribute | Value |
|---|---|
| Document Owner | Enterprise Governance Initiative |
| Prepared By | Senior Technical Analyst |
| Version | 1.1 |
| Status | Initial Environment Profile – Fictional Scenario |
| Review Participants | IT, QA, Laboratory Operations |
| Approval Authority | To be established |
| Review Trigger | Completion of discovery or material changes to the documented environment |