
# Hybrid Deployment Architecture Diagram

## 1. Purpose

This document presents the conceptual hybrid deployment architecture for the fictional CornerMarket Grocers organization.

The diagram illustrates how store-level infrastructure, corporate services, customer-facing applications, and Google Cloud-hosted services interact across the enterprise environment.

The architecture uses a hybrid deployment model that combines local store processing and selected corporate or legacy services with centralized cloud-hosted applications, operational data, and enterprise analytics.

This represents a proposed target-state architecture, not a confirmed production deployment.

## 2. Deployment Architecture Overview

The architecture is organized into four deployment areas:

1. **Customer Devices and Channels** — Customer access through the e-commerce web application and separate mobile application.
2. **Store / On-Premises Environment** — Store applications, local processing, transaction buffering, and store-level operational data.
3. **Corporate Environment and Shared Services** — Corporate identity and access governance, selected legacy and shared enterprise services, and the Atlassian engineering toolchain.
4. **Google Cloud Environment** — Digital business services, centralized application services, operational databases, integration services, development and testing environments, and enterprise analytics.

The architecture is designed to support centralized business services while preserving local store operational continuity.

## 3. Hybrid Deployment Architecture Diagram

The following diagram illustrates the logical deployment boundaries and primary information flows between customer channels, store infrastructure, corporate services, external providers, and Google Cloud.

```mermaid
flowchart TB

    subgraph CUSTOMER["Customer Devices and Channels"]
        WEB["APP-02A<br/>E-commerce Web Application"]
        MOBILE["APP-02B<br/>Customer Mobile Application"]
    end

    subgraph STORE["Store / On-Premises Environment"]
        POS["APP-01<br/>POS and Store Applications"]
        STOREOPS["Local Store Processing<br/>Transaction Buffering"]
        LOCALDATA["Store-Level Operational Data"]
    end

    subgraph CORPORATE["Corporate Environment and Shared Services"]
        CORPUSERS["Corporate and Engineering Users"]
        IAM["Identity and Access Governance"]
        LEGACY["Selected Corporate and Legacy<br/>Shared Services"]
        ATLASSIAN["Atlassian Engineering Toolchain<br/>Jira, Confluence, Bitbucket,<br/>Bitbucket Pipelines"]
    end

    subgraph CLOUD["Google Cloud Environment"]
        DIGITAL["Shared Digital Business Services<br/>Catalog, Pricing, Customer,<br/>Loyalty, Cart, Checkout, Orders"]
        INVENTORY["APP-03<br/>Inventory and Supply Chain"]
        API["INT-01<br/>API and Integration Services<br/>Event Messaging"]
        NOTIFY["INT-02<br/>Notification Services"]
        CENTRALDATA["Centralized Operational Data<br/>PostgreSQL"]
        DEVTEST["Development, Testing,<br/>and Staging Environments"]
        INGEST["Data Ingestion and Processing"]
        LAKE["Proposed Data Lakehouse<br/>Google Cloud Storage<br/>Apache Iceberg"]
        BIGQUERY["BigQuery<br/>Enterprise Analytical Platform"]
        REPORTING["APP-05<br/>Enterprise Analytics and Reporting"]
    end

    subgraph EXTERNAL["External Providers and Partners"]
        PAYMENT["External Payment Provider"]
        SUPPLIER["Suppliers and Supplier Systems"]
        DELIVERY["Optional Third-Party<br/>Delivery Partners"]
    end

    %% CUSTOMER AND EMPLOYEE INTERACTIONS
    WEB --> DIGITAL
    MOBILE --> DIGITAL
    POS --> STOREOPS
    CORPUSERS --> ATLASSIAN

    %% INTERNAL BUSINESS INTEGRATIONS
    STOREOPS <--> API
    DIGITAL <--> API
    INVENTORY <--> API
    LEGACY <--> API
    IAM <--> API
    ATLASSIAN --> DEVTEST

    %% EXTERNAL INTEGRATIONS
    API <--> PAYMENT
    API <--> SUPPLIER
    API <--> DELIVERY

    %% STORE AND CLOUD OPERATIONAL DATA FLOWS
    STOREOPS <--> LOCALDATA
    LOCALDATA <--> API
    DIGITAL --> CENTRALDATA
    INVENTORY --> CENTRALDATA
    LEGACY --> CENTRALDATA
    API --> CENTRALDATA

    %% ENTERPRISE DATA AND ANALYTICS FLOWS
    CENTRALDATA --> INGEST
    LOCALDATA --> INGEST
    INGEST --> LAKE
    LAKE --> BIGQUERY
    BIGQUERY --> REPORTING

    %% CUSTOMER NOTIFICATION FLOWS
    API --> NOTIFY
    NOTIFY --> WEB
    NOTIFY --> MOBILE

    %% INFORMATION FLOW COLORS
    %% Blue: User interactions
    linkStyle 0,1,2,3 stroke:#2878C8,stroke-width:2.5px

    %% Green: Internal business integrations
    linkStyle 4,5,6,7,8,9 stroke:#26965B,stroke-width:2.5px

    %% Orange: External integrations
    linkStyle 10,11,12 stroke:#D58A24,stroke-width:2.5px

    %% Purple: Operational and analytical data flows
    linkStyle 13,14,15,16,17,18,19,20,21,22,23 stroke:#8957B5,stroke-width:2.5px

    %% Teal: Notifications
    linkStyle 24,25,26 stroke:#159EAB,stroke-width:2.5px

    %% DEPLOYMENT BOUNDARY STYLING
    style CUSTOMER fill:#EAF3FC,stroke:#2878C8,stroke-width:1.5px
    style STORE fill:#EAF5EE,stroke:#26965B,stroke-width:1.5px
    style CORPORATE fill:#FFF4E5,stroke:#D58A24,stroke-width:1.5px
    style CLOUD fill:#F3ECFA,stroke:#8957B5,stroke-width:1.5px
    style EXTERNAL fill:#FFF4E5,stroke:#D58A24,stroke-width:1.5px
```

### 3.1 Information Flow Legend

| Color | Flow Category | Meaning |
| :--- | :--- | :--- |
| <span style="display:inline-block;width:12px;height:12px;background-color:#2878C8;"></span> Blue | User interactions | Users accessing business applications and capabilities |
| <span style="display:inline-block;width:12px;height:12px;background-color:#26965B;"></span> Green | Internal business integrations | Communication between internal applications and shared services |
| <span style="display:inline-block;width:12px;height:12px;background-color:#D58A24;"></span> Orange | External integrations | Communication with external providers, suppliers, and partners |
| <span style="display:inline-block;width:12px;height:12px;background-color:#8957B5;"></span> Purple | Data and analytics | Operational data movement, ingestion, and analytical processing |
| <span style="display:inline-block;width:12px;height:12px;background-color:#159EAB;"></span> Teal | Notifications | Notification delivery to customer-facing applications |

**Note:** Arrow direction indicates the primary information flow. Bidirectional arrows represent exchanges in both directions.

## 4. Deployment Environment Responsibilities

### 4.1 Customer Devices and Channels

Customers access CornerMarket's digital capabilities through two distinct application channels:

| Component | Identifier | Deployment Considerations |
| :--- | :--- | :--- |
| E-commerce Web Application | APP-02A | Browser-based access to online shopping and customer services. |
| Customer Mobile Application | APP-02B | Separate iOS and Android application channel using shared digital business services. |

Both channels communicate with cloud-hosted digital business services. They do not directly access operational databases.

Mobile-specific capabilities, such as push notifications and digital coupons, remain proposed features rather than confirmed implementation requirements.

### 4.2 Store / On-Premises Environment

The store environment supports essential local retail operations.

Its primary responsibilities include:

- Supporting point-of-sale transactions and store applications.
- Providing local processing capabilities.
- Maintaining store-level operational data.
- Buffering eligible transactions and operational updates during temporary connectivity interruptions.
- Synchronizing appropriate data with centralized services when connectivity is restored.

Store operations should not depend on uninterrupted connectivity to the public cloud for every local transaction.

Transaction synchronization, duplicate prevention, reconciliation, and recovery procedures must account for the consistency requirements of individual business processes.

### 4.3 Corporate Environment and Shared Services

The corporate environment supports enterprise governance, shared services, and engineering activities.

Its conceptual responsibilities include:

- Identity and access governance.
- Selected legacy and shared enterprise services.
- Corporate engineering and collaboration workflows.
- Source control, work management, documentation, and continuous integration activities through the Atlassian toolchain.

The Atlassian services represent the organization's engineering toolchain. Their inclusion in this logical corporate zone does not imply that the services themselves are hosted on corporate premises.

Selected legacy and shared services may remain on-premises or within existing corporate infrastructure where required.

### 4.4 Google Cloud Environment

Google Cloud provides the primary centralized application and data platform.

Its conceptual responsibilities include:

- Hosting shared digital business services used by web and mobile applications.
- Supporting centralized application and inventory services.
- Hosting API and integration services.
- Supporting centralized operational data through PostgreSQL.
- Providing development, testing, and staging environments.
- Supporting enterprise data ingestion and processing.
- Providing analytical storage through the proposed Google Cloud Storage and Apache Iceberg data lakehouse.
- Supporting enterprise analytics and reporting through BigQuery.

The proposed data lakehouse components are architectural recommendations, not confirmed deployed services.

## 5. Hybrid Connectivity and Operational Continuity

### 5.1 Store-to-Cloud Connectivity

Store environments communicate with centralized cloud services through secure network connectivity and defined application integration interfaces.

The conceptual architecture supports:

- Secure communication between store systems and cloud-hosted services.
- Synchronization of eligible operational data.
- Controlled exchange of application and business information.
- Retry and recovery processes for interrupted communications.
- Reconciliation of buffered transactions and updates.

Specific network topology, connectivity providers, and security appliance selections remain outside the scope of this conceptual diagram.

### 5.2 Store Operational Continuity

Local processing and transaction buffering allow stores to continue designated essential operations during temporary cloud or network connectivity interruptions.

Not every business process is necessarily available offline. Payment processing, inventory synchronization, and other operations requiring external or centralized validation may have additional constraints.

Recovery procedures must address transaction ordering, duplicate detection, reconciliation, and consistency.

### 5.3 Centralized Service Availability

Cloud-hosted services provide shared capabilities to customer-facing applications and store environments.

Centralized services support consistency across regions and stores while reducing unnecessary duplication of application functionality.

The architecture does not assume that every store application or legacy system must be migrated to the cloud.

## 6. Data and Analytics Deployment Considerations

Operational and analytical data serve different purposes and are maintained through distinct logical capabilities.

| Data Area | Primary Location | Purpose |
| :--- | :--- | :--- |
| Store-level operational data | Store environment | Supports local transactions and operational continuity. |
| Centralized operational data | Google Cloud | Supports centralized application operations and PostgreSQL-backed services. |
| Enterprise analytical data | Google Cloud | Supports ingestion, analytical storage, BigQuery, and enterprise reporting. |

Store-level and centralized operational data provide source information for enterprise analytics.

The proposed analytical flow consolidates appropriate data without making BigQuery a replacement for operational transaction databases.

Enterprise analytics may combine software quality information with operational and business performance indicators, supporting the integrated reporting scenario established in Project 07.

## 7. Architecture Assumptions and Unresolved Decisions

| Area | Current Direction | Status |
| :--- | :--- | :--- |
| Primary public cloud | Google Cloud | Established scenario direction |
| Store deployment | Local store infrastructure and processing | Established scenario direction |
| Corporate infrastructure | Selected legacy and shared services | Established scenario direction |
| Digital application hosting | Google Cloud | Established scenario direction |
| Operational relational database | PostgreSQL | Established technology direction |
| Enterprise analytical platform | BigQuery | Established technology direction |
| Data lakehouse | Google Cloud Storage and Apache Iceberg | Proposed |
| Integration architecture | APIs and event messaging | Established architecture direction |
| Store-to-cloud connectivity | Secure hybrid connectivity | Established architecture requirement |
| Container orchestration | Not selected | Unresolved |
| Network topology and connectivity provider | Not selected | Unresolved |
| Store synchronization implementation | Not selected | Unresolved |
| Mobile application framework | Not selected | Unresolved |
| Notification provider | Not selected | Unresolved |
| High availability and disaster recovery implementation | Detailed design not established | Unresolved |

All business scenarios, deployment assumptions, and architecture components are fictional or conceptual. This document does not represent a production implementation or detailed network design.

## 8. Related Architecture Documentation

This diagram should be reviewed alongside the following Project 08 documentation:

- `cornermarket-enterprise-systems-architecture-overview.md`
- `system-component-inventory.md`
- `enterprise-system-context-diagram.md`
- `logical-enterprise-architecture-diagram.md`
- `enterprise-data-flow-diagram.md`
- `architecture-decisions-and-considerations.md`

Together, these documents describe the enterprise architecture context, logical application relationships, deployment model, enterprise data movement, and key architecture decisions.
