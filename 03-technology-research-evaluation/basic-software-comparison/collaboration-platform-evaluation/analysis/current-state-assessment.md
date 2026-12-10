# Current-State Environment Assessment

## Enterprise Collaboration Platform Evaluation

**Organization:** Meridian Technology Group  
**Project:** Enterprise Collaboration Platform Evaluation  
**Document Type:** Current-State Assessment  
**Version:** 1.0  
**Status:** Initial Draft  
**Reference Documents:**
- Business Requirements Document
- Functional and Nonfunctional Requirements
- Evaluation Criteria and Priorities

---

## 1. Purpose

This document provides a current-state assessment of Meridian Technology Group's organizational structure, enterprise technology environment, departmental responsibilities, and collaboration challenges.

The assessment establishes a baseline for evaluating enterprise collaboration platforms and identifying opportunities to improve organizational knowledge sharing and cross-functional coordination.

The assessment is based on the fictional company scenario established for this portfolio project.

## 2. Organizational Overview

Meridian Technology Group is a mid-sized engineering and manufacturing organization specializing in industrial automation, connected equipment, and IoT-enabled operational systems.

The organization operates across three locations:

- Corporate headquarters.
- Production facility 1.
- Production facility 2.

The organization employs approximately 300 personnel distributed across eight primary departments.

### 2.1 Departmental Structure

| Department | Employees | Primary Responsibilities |
|---|---:|---|
| Engineering & Systems Development | 65 | Product engineering, systems development, technical design, and engineering projects. |
| Manufacturing & Operations | 100 | Production activities, operational processes, equipment, and manufacturing coordination. |
| Quality Assurance | 35 | Quality processes, inspections, documentation, and compliance activities. |
| Supply Chain & Procurement | 25 | Supplier relationships, procurement, inventory coordination, and purchasing activities. |
| IT & Infrastructure | 25 | Enterprise applications, infrastructure, user support, and technology operations. |
| Finance & Administration | 20 | Financial operations, administrative processes, and business reporting. |
| Human Resources | 10 | Employee administration, workforce policies, and training coordination. |
| Executive Management | 20 | Organizational leadership, strategic planning, and business oversight. |
| **Total** | **300** | |

## 3. Existing Technology Environment

Meridian maintains a diverse enterprise technology environment supporting specialized departmental and operational requirements.

### 3.1 Departmental Technology Inventory

| Department / Function | Representative Technology | Primary Purpose |
|---|---|---|
| Engineering | Autodesk AutoCAD | Engineering drawings and technical design. |
| Systems Engineering | IBM DOORS Next | Requirements management and systems engineering information. |
| Manufacturing | Manufacturing Execution System (MES) | Production execution and manufacturing operations. |
| Quality Assurance | Quality Management System (QMS) | Quality processes and controlled quality information. |
| Supply Chain | ERP / Procurement Platform | Procurement, inventory, and supplier-related processes. |
| IT & Infrastructure | ServiceNow | IT service management and operational workflows. |
| Data & Reporting | Microsoft Power BI / SQL | Business intelligence, reporting, and data analysis. |
| Finance | Workday Financial Management or equivalent | Financial management and business operations. |
| Human Resources | Workday HCM | Human capital management and employee administration. |
| Productivity | Microsoft 365 | Productivity, communication, and document collaboration. |
| Identity Management | Microsoft Entra ID | Identity and access management. |
| Software Development | GitHub / Azure DevOps | Source control, development collaboration, and project workflows. |
| Industrial Operations | IoT Devices / Specialized Platforms | Connected equipment and operational technology environments. |

**Technology inventory note:** These products represent plausible technologies for the fictional organization. They are scenario assumptions, not verified deployments or confirmed integrations.

### 3.2 Technology Environment Characteristics

The current environment has several defining characteristics:

- Specialized applications support individual business functions.
- Engineering and manufacturing rely on dedicated technical and operational systems.
- Corporate functions use enterprise applications for financial, human resources, and administrative activities.
- Microsoft 365 provides an existing productivity and collaboration foundation.
- Identity management and access control are supported through an assumed enterprise identity environment.
- Data and reporting activities rely on databases, analytical tools, and departmental reporting resources.

The environment is not intended to operate as one consolidated application ecosystem. Specialized systems retain their individual business purposes and operational responsibilities.

## 4. Departmental Information and Collaboration Needs

Although departments maintain distinct responsibilities and technology environments, their activities frequently require access to shared organizational information.

| Department | Information and Collaboration Needs |
|---|---|
| Engineering | Technical documentation, drawing references, design reviews, and project coordination. |
| Systems Engineering | Requirements documentation, engineering knowledge, and project records. |
| Manufacturing & Operations | Work instructions, operational reference materials, reporting resources, and departmental communications. |
| Quality Assurance | Quality documentation, controlled procedures, audit preparation, and corrective action coordination. |
| Supply Chain & Procurement | Supplier documentation, procurement coordination, and shared business records. |
| IT & Infrastructure | Technical knowledge bases, infrastructure documentation, and change coordination. |
| Finance & Administration | Financial procedures, departmental reporting, and restricted business documentation. |
| Human Resources | Employee policies, training materials, and internal communications. |
| Executive Management | Strategic documentation, organizational communications, and cross-department visibility. |

## 5. Current-State Challenges

The fictional organization presents several opportunities for improvement in its existing collaboration practices.

### 5.1 Distributed Organizational Knowledge

Technical documentation, departmental procedures, project information, and business resources may be maintained across multiple applications and departmental repositories.

This can make it difficult for employees to identify the appropriate location for organizational information.

### 5.2 Inconsistent Collaboration Practices

Different departments may use different approaches to storing, organizing, and sharing information.

Without consistent collaboration practices, information accessibility and knowledge-sharing experiences may vary across the organization.

### 5.3 Cross-Department Coordination

Engineering, manufacturing, quality assurance, supply chain, and corporate functions often depend on information maintained by other departments.

Improved collaboration capabilities could reduce the effort required to coordinate activities and locate relevant information.

### 5.4 Information Access and Ownership

Departments require the ability to maintain ownership of their information while enabling appropriate sharing across organizational boundaries.

Any new collaboration capability must preserve access restrictions and administrative oversight.

### 5.5 Existing Technology Dependencies

Meridian relies on specialized applications and industrial systems to support essential business operations.

Introducing an enterprise collaboration platform must not create unnecessary dependencies, disrupt operational environments, or require replacement of existing systems.

## 6. Current-State Architecture Overview

Meridian's existing technology environment can be understood through four broad functional areas.

| Functional Area | Representative Systems | Primary Responsibility |
|---|---|---|
| Engineering & Development | AutoCAD, IBM DOORS Next, GitHub, Azure DevOps | Engineering design, requirements, and software development. |
| Manufacturing & Operations | MES, QMS, IoT platforms, ERP | Production, quality, and operational activities. |
| Corporate Business Functions | Workday, ServiceNow, Microsoft 365 | Enterprise administration, HR, finance, and IT services. |
| Data & Reporting | SQL, Power BI, Excel | Business reporting, analytics, and information analysis. |

These functional areas represent distinct technology responsibilities within the organization.

The proposed collaboration platform will be evaluated as an additional enterprise capability that complements these existing environments.

### 6.1 Conceptual Current-State Relationship

```text
                 MERIDIAN TECHNOLOGY GROUP
                           |
          +----------------+----------------+
          |                |                |
      Engineering      Operations       Corporate
      & Development    & Manufacturing   Functions
          |                |                |
       AutoCAD            MES              Workday
       DOORS Next         QMS              ServiceNow
       GitHub             ERP              Microsoft 365
       Azure DevOps       IoT Platforms
          |                |                |
          +----------------+----------------+
                           |
                  Enterprise Data
                   & Reporting
                           |
                    SQL / Power BI
```

**Diagram note:** This is a simplified conceptual representation of departmental technology relationships. It does not represent a verified network topology, application integration architecture, or data-flow design.

## 7. Business and Technical Constraints

The following constraints influence the evaluation of a potential collaboration platform:

1. Specialized departmental applications must remain independently managed.
2. Manufacturing and industrial systems must not be unnecessarily disrupted.
3. Departmental information ownership must be preserved.
4. Cross-department information sharing must remain appropriately controlled.
5. Existing identity and access management capabilities should be leveraged where supported.
6. The organization prefers to minimize additional licensing and administrative overhead.
7. The collaboration platform must complement existing enterprise applications.

## 8. Opportunities for Improvement

Based on the current-state assessment, Meridian has opportunities to improve its enterprise collaboration environment through:

- More consistent departmental knowledge repositories.
- Improved access to technical and business documentation.
- Structured collaboration spaces for departments and projects.
- Improved cross-functional information sharing.
- More consistent information ownership and organization.
- Reduced reliance on fragmented departmental collaboration practices.

These opportunities will guide the comparative evaluation of the candidate platforms.

## 9. Future-State Considerations

The future collaboration environment should introduce enterprise-wide collaboration capabilities without requiring the consolidation or replacement of specialized operational systems.

The selected platform should provide an organizational layer for knowledge sharing, documentation, communication, and project coordination.

Potential integration and information-sharing opportunities should be evaluated based on business value, security, technical feasibility, and administrative complexity.

Detailed solution architecture and implementation planning are outside the scope of this Basic portfolio project.

## 10. Assessment Summary

Meridian Technology Group operates a diverse enterprise environment supporting engineering, manufacturing, quality assurance, corporate administration, and business reporting.

Its existing applications provide specialized capabilities, but the organization has opportunities to improve how information is organized, maintained, accessed, and shared across departments.

An enterprise collaboration platform could address these needs while preserving the operational independence of existing systems.

This assessment establishes the organizational and technical baseline for the next phase of the project: comparative technology research and evaluation.

---

**Document End**