
# Logical Enterprise Architecture Diagram

## 1. Purpose

This document presents the logical enterprise architecture for the fictional CornerMarket Grocers organization.

The diagram illustrates how customer-facing applications, store systems, business applications, integration services, operational data platforms, and enterprise analytics capabilities relate to one another.

It represents a conceptual target-state architecture rather than a confirmed production deployment. Proposed technologies and capabilities are identified accordingly.

## 2. Architecture Overview

The architecture is organized into five logical layers:

1. **Presentation and User Applications** — Customer-facing web and mobile applications, point-of-sale (POS) systems, and store applications.
2. **Business Applications and Shared Services** — Core retail business capabilities, including digital commerce, inventory, supply chain, and enterprise applications.
3. **Integration and Communication** — Application programming interfaces (APIs), event messaging, external integration interfaces, and notification services.
4. **Operational Data Management** — Store-level operational data and centralized operational data management.
5. **Enterprise Data and Analytics** — Data ingestion, processing, the proposed data lakehouse, enterprise analytics, and reporting.

The architecture uses Google Cloud as its primary public cloud platform. PostgreSQL supports operational relational data, while BigQuery supports enterprise analytics.

The e-commerce web application and customer mobile application are separate presentation channels that use shared digital business services wherever practical.

## 3. Logical Enterprise Architecture Diagram

The following diagram illustrates the relationships and primary information flows between the five logical architecture layers.

```mermaid
flowchart TB

    subgraph PRESENTATION["1. Presentation and User Applications"]
        WEB["APP-02A<br/>E-commerce Web Application"]
        MOBILE["APP-02B<br/>Customer Mobile Application"]
        POS["APP-01<br/>POS and Store Applications"]
    end

    subgraph BUSINESS["2. Business Applications and Shared Services"]
        DIGITAL["Shared Digital Business Services<br/>Catalog, Pricing, Customer, Loyalty,<br/>Cart, Checkout, Orders, Fulfillment"]
        INVENTORY["APP-03<br/>Inventory and Supply Chain"]
        ENTERPRISE["APP-04<br/>Enterprise Applications"]
        STOREOPS["Store Operational Capabilities<br/>Local Processing and Transaction Buffering"]
    end

    subgraph INTEGRATION["3. Integration and Communication"]
        API["INT-01<br/>API and Integration Services<br/>Event Messaging"]
        NOTIFY["INT-02<br/>Notification Services"]
        EXTERNAL["External Integration Interfaces<br/>Payment, Suppliers, Delivery Partners"]
    end

    subgraph OPERATIONAL["4. Operational Data Management"]
        LOCALDATA["Store-Level Operational Data"]
        CENTRALDATA["Centralized Operational Data<br/>PostgreSQL"]
    end

    subgraph ANALYTICS["5. Enterprise Data and Analytics"]
        INGEST["Data Ingestion and Processing"]
        LAKE["Proposed Data Lakehouse<br/>Google Cloud Storage and Apache Iceberg"]
        BIGQUERY["BigQuery<br/>Enterprise Analytical Platform"]
        REPORTING["APP-05<br/>Enterprise Analytics and Reporting"]
    end

    %% Customer and store interactions
    WEB --> DIGITAL
    MOBILE --> DIGITAL
    POS --> STOREOPS

    %% Internal business integrations
    DIGITAL <--> API
    STOREOPS <--> API
    INVENTORY <--> API
    ENTERPRISE <--> API

    %% External integrations
    API <--> EXTERNAL

    %% Operational data flows
    STOREOPS --> LOCALDATA
    LOCALDATA <--> API
    DIGITAL --> CENTRALDATA
    INVENTORY --> CENTRALDATA
    ENTERPRISE --> CENTRALDATA
    API --> CENTRALDATA

    %% Enterprise data and analytics flows
    CENTRALDATA --> INGEST
    LOCALDATA --> INGEST
    INGEST --> LAKE
    LAKE --> BIGQUERY
    BIGQUERY --> REPORTING

    %% Notification flows
    API --> NOTIFY
    NOTIFY --> WEB
    NOTIFY --> MOBILE

    %% Information flow colors
    linkStyle 0,1,2 stroke:#2878C8,stroke-width:2.5px
    linkStyle 3,4,5,6 stroke:#26965B,stroke-width:2.5px
    linkStyle 7 stroke:#D58A24,stroke-width:2.5px
    linkStyle 8,9,10,11,12,13,14,15,16,17,18 stroke:#8957B5,stroke-width:2.5px
    linkStyle 19,20,21 stroke:#159EAB,stroke-width:2.5px

    %% Logical layer styling
    style PRESENTATION fill:#EAF3FC,stroke:#2878C8,stroke-width:1.5px
    style BUSINESS fill:#EAF5EE,stroke:#26965B,stroke-width:1.5px
    style INTEGRATION fill:#FFF4E5,stroke:#D58A24,stroke-width:1.5px
    style OPERATIONAL fill:#F3ECFA,stroke:#8957B5,stroke-width:1.5px
    style ANALYTICS fill:#F3ECFA,stroke:#8957B5,stroke-width:1.5px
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

## 4. Logical Architecture Components

### 4.1 Presentation and User Applications

The presentation layer provides the primary interfaces through which customers and employees interact with CornerMarket systems.

| Component | Identifier | Description |
| :--- | :--- | :--- |
| POS and Store Applications | APP-01 | Supports in-store transactions and store operations. |
| E-commerce Web Application | APP-02A | Provides browser-based product discovery, customer accounts, shopping carts, online ordering, and pickup scheduling. |
| Customer Mobile Application | APP-02B | Provides equivalent core digital shopping capabilities through separate iOS and Android applications. |

The web and mobile applications use shared digital business services rather than maintaining separate implementations of core business processes.

### 4.2 Business Applications and Shared Services

The business application layer supports the organization's primary retail and enterprise functions.

| Component | Identifier | Description |
| :--- | :--- | :--- |
| Shared Digital Business Services | Logical capability | Supports catalog, pricing, customer, loyalty, cart, checkout, order management, and fulfillment functions. |
| Inventory and Supply Chain | APP-03 | Supports inventory visibility, replenishment, and supply chain operations. |
| Enterprise Applications | APP-04 | Supports corporate and shared enterprise business functions. |
| Store Operational Capabilities | Logical capability | Supports local store processing, transaction buffering, and operational continuity. |

### 4.3 Integration and Communication

The integration layer enables communication between internal applications and external services.

| Component | Identifier | Description |
| :--- | :--- | :--- |
| API and Integration Services | INT-01 | Provides application interfaces and integration capabilities between internal systems and external services. |
| Notification Services | INT-02 | Supports delivery of customer-facing notifications, including order status updates. |
| External Integration Interfaces | Logical capability | Provides controlled integration with payment providers, suppliers, and optional third-party delivery partners. |

Specific API management, event messaging, and notification products have not been selected.

### 4.4 Operational Data Management

The operational data layer supports day-to-day business transactions and operational processing.

| Data Component | Description |
| :--- | :--- |
| Store-Level Operational Data | Supports local store transactions and operational processing, including buffering when connectivity is interrupted. |
| Centralized Operational Data | Supports centralized application data and operational processing. PostgreSQL is the established relational database direction. |

Operational systems remain responsible for their respective transaction records and business processes. BigQuery is not intended to replace operational transaction databases.

### 4.5 Enterprise Data and Analytics

The enterprise data and analytics layer supports consolidated reporting and cross-functional analysis.

| Component | Description |
| :--- | :--- |
| Data Ingestion and Processing | Collects and prepares data from operational and enterprise sources for analytical use. |
| Proposed Data Lakehouse | Google Cloud Storage and Apache Iceberg are proposed components for managing analytical data. |
| BigQuery | Provides centralized enterprise analytical capabilities. |
| Enterprise Analytics and Reporting (APP-05) | Supports business intelligence, operational reporting, and combined software quality and business performance analysis. |

The analytical architecture is intended to support both traditional business reporting and Scenario B from the Project 07 trade study: combining software quality information with operational and business performance data.

## 5. Key Architecture Considerations

### 5.1 Web and Mobile Application Separation

The e-commerce web application and customer mobile application are distinct presentation channels.

Both use shared digital business services wherever practical. This avoids unnecessary duplication of business logic while allowing each channel to support its own user experience and release lifecycle.

Mobile-specific implementation decisions, including development framework, push notification provider, and application distribution approach, remain unresolved.

### 5.2 Hybrid Store Operations

Store systems must support essential local operations during temporary network interruptions.

Local transaction processing and buffering support operational continuity. Synchronization and reconciliation with centralized services occur when connectivity is restored.

Payment-related transactions and other operations requiring stronger consistency controls must follow appropriate validation and reconciliation processes.

### 5.3 Integration and External Services

Internal applications communicate through defined integration capabilities rather than relying on uncontrolled direct connections.

External integrations may include payment providers, suppliers, and optional third-party delivery partners. No owned delivery fleet is assumed.

### 5.4 Operational and Analytical Data Separation

Operational databases support transaction processing and application operations.

The enterprise analytical platform consolidates data for reporting and analysis. Analytical processing should not directly modify operational transaction records unless a separately governed business workflow explicitly authorizes that interaction.

### 5.5 Enterprise Analytics

The analytical architecture supports a combined view of business and technology performance, including:

- Sales and store operations.
- Inventory availability and replenishment.
- Customer and loyalty activity.
- Software quality and application performance.
- Relationships between software quality indicators and business outcomes.

## 6. Architecture Assumptions and Unresolved Decisions

The following distinctions prevent conceptual architecture decisions from being mistaken for confirmed implementation details.

| Area | Current Direction | Status |
| :--- | :--- | :--- |
| Primary public cloud | Google Cloud | Established scenario direction |
| Operational relational database | PostgreSQL | Established scenario direction |
| Enterprise analytical platform | BigQuery | Established scenario direction |
| Data lakehouse storage | Google Cloud Storage and Apache Iceberg | Proposed |
| Frontend language | TypeScript | Established technology direction |
| Backend technology | Java and Spring Boot | Established technology direction |
| Data processing | Python | Established technology direction |
| Mobile development framework | Not selected | Unresolved |
| API management product | Not selected | Unresolved |
| Event messaging technology | Not selected | Unresolved |
| Container orchestration platform | Not selected | Unresolved |
| Mobile push notification provider | Not selected | Unresolved |
| Data ingestion technology | Not selected | Unresolved |

All architecture components and business scenarios in this document are conceptual and based on the fictional CornerMarket Grocers environment.

## 7. Related Architecture Documentation

This diagram should be reviewed alongside the following Project 08 documentation:

- `cornermarket-enterprise-systems-architecture-overview.md`
- `system-component-inventory.md`
- `enterprise-system-context-diagram.md`
- `hybrid-deployment-architecture-diagram.md`
- `enterprise-data-flow-diagram.md`
- `architecture-decisions-and-considerations.md`

Together, these documents describe the enterprise architecture context, logical components, deployment model, data movement, and key architecture decisions.
