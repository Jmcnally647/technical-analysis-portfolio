
# Enterprise System Context Diagram

## 1. Purpose

This diagram provides a high-level view of the CornerMarket Grocers enterprise technology environment. It identifies the primary users, internal applications, shared backend capabilities, external organizations, and major integration pathways.

The diagram establishes the enterprise system boundary and illustrates how customer-facing channels, store operations, enterprise applications, and analytical platforms interact.

## 2. Scope and Architecture Context

CornerMarket Grocers operates a hybrid retail environment consisting of physical stores, customer-facing digital channels, corporate systems, and cloud-hosted services.

The architecture includes two distinct customer-facing applications:

- **E-commerce Web Application (APP-02A):** Browser-based access to online shopping and customer services.
- **Customer Mobile Application (APP-02B):** Mobile access to online shopping and customer services through supported mobile devices.

Both channels use shared backend business services wherever practical. They are separate presentation channels, not separate business-service architectures.

The diagram represents a conceptual target-state architecture. It does not imply that every proposed component has already been deployed.

## 3. Enterprise System Context Diagram


```mermaid
flowchart TB

    subgraph USERS["Users and Business Stakeholders"]
        CUSTOMER["Customers"]
        STORE["Store Associates and Managers"]
        CORPORATE["Corporate and Business Teams"]
        SUPPLIERS["Suppliers and Supply Chain Partners"]
    end

    subgraph EXTERNAL["External Systems and Service Providers"]
        PAYMENT["External Payment Provider"]
        DELIVERY["Optional Third-Party Delivery Partners"]
        SUPPLIER_SYS["Supplier Systems and Data Exchanges"]
    end

    subgraph ENTERPRISE["CornerMarket Grocers — Enterprise System Boundary"]

        subgraph FRONTEND["Customer-Facing and Store Applications"]
            WEB["APP-02A<br/>E-commerce Web Application"]
            MOBILE["APP-02B<br/>Customer Mobile Application"]
            POS["APP-01<br/>Point-of-Sale and Store Applications"]
        end

        subgraph BACKEND["Shared Backend Business Capabilities"]
            DIGITAL["Shared Digital Business Services<br/>Catalog, Pricing, Customer, Loyalty,<br/>Cart, Checkout, Orders and Fulfillment"]
            INVENTORY["APP-03<br/>Inventory and Supply Chain"]
            ENTERPRISE_APP["APP-04<br/>Enterprise Applications"]
        end

        subgraph INTEGRATION["Integration and Communication"]
            API["INT-01<br/>Application Programming Interfaces<br/>and Integration Services"]
            NOTIFY["INT-02<br/>Notification Services"]
        end

        subgraph DATA["Enterprise Data and Analytics"]
            OPDATA["Operational Data Stores<br/>PostgreSQL and Other Operational Data"]
            ANALYTICS["APP-05<br/>Enterprise Analytics"]
            LAKE["Proposed Data Lakehouse<br/>Google Cloud Storage and Apache Iceberg"]
            BI["Business Intelligence and Reporting<br/>BigQuery and Reporting Tools"]
        end
    end

    %% User interactions — BLUE
    CUSTOMER --> WEB
    CUSTOMER --> MOBILE
    STORE --> POS
    STORE --> INVENTORY
    CORPORATE --> ENTERPRISE_APP
    CORPORATE --> ANALYTICS

    %% External supplier interaction — ORANGE
    SUPPLIERS --> SUPPLIER_SYS

    %% Internal business integrations — GREEN
    WEB --> DIGITAL
    MOBILE --> DIGITAL
    POS --> API
    DIGITAL --> API
    INVENTORY --> API
    ENTERPRISE_APP --> API
    API <--> INVENTORY
    API <--> ENTERPRISE_APP
    API <--> POS

    %% External service integrations — ORANGE
    API <--> PAYMENT
    API <--> DELIVERY
    API <--> SUPPLIER_SYS

    %% Operational and analytical data flows — PURPLE
    DIGITAL --> OPDATA
    POS --> OPDATA
    INVENTORY --> OPDATA
    ENTERPRISE_APP --> OPDATA
    OPDATA --> LAKE
    LAKE --> ANALYTICS
    ANALYTICS --> BI

    %% Notification flows — TEAL
    API --> NOTIFY
    NOTIFY --> WEB
    NOTIFY --> MOBILE

    %% Connection styling
    linkStyle 0,1,2,3,4,5 stroke:#2878C8,stroke-width:2.5px
    linkStyle 6,16,17,18 stroke:#D58A24,stroke-width:2.5px
    linkStyle 7,8,9,10,11,12,13,14,15 stroke:#26965B,stroke-width:2.5px
    linkStyle 19,20,21,22,23,24,25 stroke:#8957B5,stroke-width:2.5px
    linkStyle 26,27,28 stroke:#159EAB,stroke-width:2.5px

    %% Architecture boundary and component styling
    style ENTERPRISE fill:#eef4ff,stroke:#315b96,stroke-width:2px
    style FRONTEND fill:#e8f3ff,stroke:#4682b4
    style BACKEND fill:#e9f5eb,stroke:#4b8b57
    style INTEGRATION fill:#fff4df,stroke:#c18a28
    style DATA fill:#f2ecfa,stroke:#8662a8
    style EXTERNAL fill:#fff0ed,stroke:#b96b5c
    style USERS fill:#f4f4f4,stroke:#777777
```

### 3.1 Information Flow Legend

| Color | Flow Category | Meaning |
|---|---|---|
| <span style="color:#2878C8">■ Blue</span> | User interactions | Users accessing business applications and capabilities |
| <span style="color:#26965B">■ Green</span> | Internal business integrations | Communication between internal applications and shared services |
| <span style="color:#D58A24">■ Orange</span> | External integrations | Communication with external providers, suppliers, and partners |
| <span style="color:#8957B5">■ Purple</span> | Data and analytics | Operational data movement, ingestion, and analytical processing |
| <span style="color:#159EAB">■ Teal</span> | Notifications | Notification delivery to customer-facing applications |

**Note:** Arrow direction indicates the primary information flow. Bidirectional arrows represent exchanges in both directions.


## 4. Primary Information Exchanges

| Source | Destination | Information Exchange |
|---|---|---|
| Customers | Web and Mobile Applications | Product browsing, account access, orders, checkout, and order status |
| Store Associates | Point-of-Sale and Store Applications | Sales transactions, returns, store operations, and customer assistance |
| Web and Mobile Applications | Shared Digital Business Services | Customer requests, catalog access, pricing, carts, checkout, and order management |
| Shared Digital Business Services | Inventory and Supply Chain | Inventory availability, reservation requests, and order fulfillment coordination |
| Point-of-Sale and Store Applications | Operational Data and Integration Services | Sales transactions, store activity, and inventory-related updates |
| Inventory and Supply Chain | Enterprise Applications | Inventory, replenishment, procurement, and supply chain information |
| Enterprise Applications | Enterprise Analytics | Business and operational data for enterprise reporting |
| Internal Applications | External Payment Provider | Payment authorization and transaction processing through approved integrations |
| Internal Applications | Third-Party Delivery Partners | Optional delivery coordination and order handoff |
| Internal Applications | Supplier Systems | Supplier information, purchasing, inventory, and supply chain exchanges |
| Operational Data Sources | Enterprise Data and Analytics | Data ingestion, transformation, analytical processing, and reporting |
| Notification Services | Web and Mobile Applications | Order updates, customer notifications, and other supported alerts |

## 5. Architecture Considerations

### 5.1 Separate Customer-Facing Channels

The E-commerce Web Application and Customer Mobile Application are distinct applications with separate presentation layers and release considerations.

Both use shared backend business capabilities to maintain consistent business rules, customer experiences, pricing, inventory availability, and order processing.

The mobile application may support additional capabilities such as push notifications, barcode scanning, and digital coupons. These are proposed capabilities rather than confirmed implementation requirements.

### 5.2 Shared Backend Services

Shared backend capabilities reduce unnecessary duplication between the web and mobile channels.

Business functions such as catalog management, customer accounts, loyalty, pricing, cart management, checkout, order management, and fulfillment coordination should be provided through reusable services and controlled application interfaces.

### 5.3 Hybrid Store and Cloud Operations

Store applications must support appropriate local operational continuity during network interruptions.

Store transaction processing, local buffering, synchronization, and reconciliation must account for differences in transaction consistency requirements. Payment-related processes require particular attention.

### 5.4 Operational and Analytical Data Separation

Operational databases support business transactions and application processing. Enterprise analytical platforms support reporting, historical analysis, and business intelligence.

PostgreSQL is positioned as an operational relational database technology. BigQuery is positioned as the enterprise analytical platform.

Google Cloud Storage and Apache Iceberg are proposed components of the target-state data lakehouse architecture.

### 5.5 External Integrations

External payment providers, supplier systems, and optional third-party delivery partners interact with CornerMarket through controlled integration services.

External integrations should use documented interfaces, appropriate authentication, secure data exchange, monitoring, and error handling.

## 6. Diagram Interpretation and Limitations

This is an enterprise context diagram, not a detailed application deployment or network topology.

It intentionally does not define:

- Specific network segments, Internet Protocol (IP) addresses, or firewall rules.
- Individual application programming interface (API) endpoints.
- Specific event brokers, messaging products, or orchestration platforms.
- Detailed database schemas or physical data storage configurations.
- Specific mobile development frameworks or application distribution platforms.
- Detailed payment processing architecture or payment card data handling.

Those details are outside the scope of this conceptual architecture overview and may be addressed through later design decisions if needed.

## 7. Assumptions and Status

The CornerMarket Grocers scenario is fictional and all architecture details are illustrative.

| Item | Status |
|---|---|
| Separate web and mobile customer channels | Established architecture direction |
| Shared digital backend business capabilities | Established architecture direction |
| Four enterprise product teams | Established scenario decision |
| Google Cloud as primary public cloud | Established technology direction |
| PostgreSQL for operational relational data | Established technology direction |
| BigQuery for enterprise analytics | Established technology direction |
| Google Cloud Storage and Apache Iceberg | Proposed data lakehouse components |
| External payment integration | Required architecture capability; provider selection unresolved |
| Third-party delivery integration | Optional capability |
| Mobile framework and push notification provider | Unresolved design decisions |

## 8. Related Architecture Documents

- `cornermarket-enterprise-systems-architecture-overview.md`
- `system-component-inventory.md`
- `logical-enterprise-architecture-diagram.md`
- `hybrid-deployment-architecture-diagram.md`
- `enterprise-data-flow-diagram.md`
