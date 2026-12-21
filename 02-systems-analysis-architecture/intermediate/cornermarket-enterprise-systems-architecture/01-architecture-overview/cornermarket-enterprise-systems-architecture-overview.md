
# CornerMarket Enterprise Systems Architecture Overview

**Project:** CornerMarket Enterprise Systems Architecture  
**Portfolio category:** Systems Analysis & Architecture  
**Project level:** Intermediate  
**Document type:** Conceptual architecture overview  
**Scenario status:** Fictional and illustrative

---

## 1. Purpose

This document establishes a conceptual enterprise systems architecture for CornerMarket Grocers, a fictional multi-region discount grocery retailer. It describes the major business capabilities, application components, data platforms, integration patterns, and deployment zones needed to support store operations and digital commerce across approximately 400–500 stores.

The architecture builds on the fictional business scenario and technology direction established in the CornerMarket Grocers test-management trade study. It consolidates those decisions into a coherent target-state view without presenting the design as a production implementation.

The intended audience includes business stakeholders, enterprise and solution architects, systems analysts, product teams, and technology decision-makers.

### 1.1 Objectives

- Describe how the major enterprise systems support CornerMarket's retail business.
- Establish clear boundaries between store operations, centralized operational services, and enterprise analytics.
- Explain the relationship between store infrastructure, corporate services, and Google Cloud.
- Identify the principal application, data, and integration components.
- Distinguish the e-commerce web application from the customer mobile application while documenting their shared backend capabilities.
- Provide a consistent foundation for the companion architecture diagrams, component inventory, and architecture decision record.
- Make assumptions, proposals, and unresolved design choices visible rather than implying that they are settled.

## 2. Business and Operating Context

CornerMarket Grocers operates a fictional discount grocery business across multiple regions and approximately 400–500 stores in an estimated 15–25 states. Its consumer-facing brand is **The Corner Market**; **CornerMarket Grocers** is the corporate and business-to-business entity name.

The business operates through physical stores and digital channels. Customers can browse products and place online orders through either a web browser or a dedicated mobile application for store pickup. Third-party delivery providers may be integrated as an optional capability, but CornerMarket does not operate its own delivery fleet.

The enterprise architecture must support:

- Reliable point-of-sale (POS) and in-store operations.
- Digital shopping through separate web and mobile applications.
- Consistent customer experiences across digital channels.
- Inventory visibility and replenishment coordination.
- Online order routing and store-based fulfillment.
- Enterprise applications, shared services, and reporting.
- Consolidated analysis of software quality, store operations, and business performance.
- Continued operation of critical store functions during temporary connectivity interruptions.

### 2.1 Product Team Ownership

The scenario uses four product teams. These team names remain consistent across the project.

| Product team | Primary responsibility |
|---|---|
| POS and Store Applications | Store point-of-sale, checkout, and store-facing applications |
| E-commerce and Mobile | Customer-facing digital commerce, including the e-commerce web application and customer mobile application |
| Inventory and Supply Chain | Inventory management, replenishment, supplier coordination, and stock visibility |
| Enterprise Applications and Data | Shared enterprise applications, data platforms, enterprise reporting, and analytical services |

Ownership in this document is a conceptual responsibility assignment. It does not establish a real organizational structure or staffing model.

## 3. Architecture Principles and Design Direction

The following principles guide the conceptual target-state architecture.

1. **Business capability first.** Organize the architecture around retail capabilities and the interactions required to support them.
2. **Hybrid by necessity.** Retain appropriate store-level and selected corporate or legacy capabilities while using Google Cloud for centralized and digital services.
3. **Store operational continuity.** Design store systems to tolerate temporary loss of connectivity and to reconcile locally buffered activity after connectivity is restored.
4. **Separate operational and analytical workloads.** Use operational databases for transactions and analytical platforms for enterprise reporting and large-scale analysis.
5. **Consistent digital experiences.** Provide separate web and mobile customer channels while reusing shared backend business services wherever practical.
6. **Integrate through defined interfaces.** Prefer documented application programming interfaces (APIs) and event-based integration patterns over tightly coupled point-to-point dependencies.
7. **Use the primary cloud platform deliberately.** Google Cloud is the primary public cloud direction; additional cloud platforms are not assumed without a documented business or technical reason.
8. **Protect sensitive business and customer data.** Apply identity, access, encryption, monitoring, and data-governance controls across store, corporate, and cloud environments.
9. **Avoid premature product selection.** Where a specific framework, messaging product, orchestration platform, or network implementation has not been selected, describe the capability rather than inventing a product decision.
10. **Design for operational support.** Consider observability, failure handling, recovery, reconciliation, and maintainability as architecture concerns rather than afterthoughts.

## 4. High-Level Enterprise Architecture

The conceptual architecture is organized into five cooperating areas:

- **Customer and store channels:** The e-commerce web application, customer mobile application, point-of-sale systems, and store associate applications.
- **Business applications and services:** E-commerce, inventory management, order management and fulfillment coordination, and enterprise applications.
- **Integration capabilities:** APIs, event messaging, data exchange, and synchronization between stores, corporate services, and cloud-hosted systems.
- **Data and analytics:** Operational data stores, data ingestion and storage, enterprise analytics, and reporting.
- **Technology foundation:** Store infrastructure, selected corporate and legacy services, and Google Cloud hosting and platform capabilities.

These areas are logical groupings, not necessarily separate physical systems or independently deployed products.

### 4.1 Major Business Systems

| Component ID | System or capability | Business purpose | Primary team |
|---|---|---|---|
| APP-01 | POS and Store Applications | Support checkout and core store workflows | POS and Store Applications |
| APP-02 | E-commerce and Mobile | Parent capability for customer-facing digital commerce channels | E-commerce and Mobile |
| APP-02A | E-commerce Web Application | Support browser-based digital shopping, customer accounts, and online orders | E-commerce and Mobile |
| APP-02B | Customer Mobile Application | Support mobile digital shopping, customer accounts, and online orders through iOS and Android applications | E-commerce and Mobile |
| APP-03 | Inventory Management | Maintain inventory visibility and coordinate stock activity | Inventory and Supply Chain |
| APP-04 | Store Fulfillment | Coordinate store-based preparation and handoff of online orders | E-commerce and Mobile, with store operations support |
| APP-05 | Enterprise Applications | Support shared corporate and enterprise business processes | Enterprise Applications and Data |
| INT-01 | API and Integration Services | Expose controlled interfaces and coordinate system-to-system exchange | Shared capability; ownership to be confirmed |
| INT-02 | Event and Messaging Capability | Support asynchronous notifications and integration events | Shared capability; product selection unresolved |

The component IDs are provisional portfolio identifiers. They should be reused consistently in the component inventory and architecture diagrams. APP-02 represents the overall digital commerce capability; APP-02A and APP-02B identify its two distinct customer-facing application channels. These identifiers do not imply that each capability is a single deployed application.

### 4.2 Customer-Facing Digital Applications

CornerMarket provides two distinct customer-facing digital channels. Both support digital shopping and online ordering but are designed for their respective access methods and user experiences.

**E-commerce Web Application (APP-02A)**

The browser-based application supports:

- Product browsing, search, and pricing.
- Customer accounts and loyalty capabilities.
- Shopping cart and checkout.
- Online order placement.
- Store selection and pickup scheduling.
- Order-status visibility.

**Customer Mobile Application (APP-02B)**

The mobile application provides corresponding shopping and ordering capabilities through mobile devices running iOS and Android.

Potential capabilities include:

- Product browsing, search, and pricing.
- Customer accounts and loyalty capabilities.
- Shopping cart and checkout.
- Online order placement.
- Store selection and pickup scheduling.
- Push notifications and order-status updates.
- Mobile-specific features such as barcode scanning and digital coupons.

Mobile-specific capabilities beyond the core shopping and ordering experience are proposed features, not confirmed requirements or deployed functionality.

**Shared Backend Services**

Both customer-facing channels use shared backend business capabilities wherever practical. These may include:

- Product catalog and pricing.
- Customer accounts and loyalty.
- Inventory availability.
- Shopping cart and checkout.
- Order management and status.
- Store selection and fulfillment coordination.
- Payment service integration.

This approach supports consistent business rules and customer information across channels while avoiding unnecessary duplication of backend services and business logic.

The mobile implementation approach—native or cross-platform—as well as the specific development framework, notification provider, and device-specific capabilities remain unresolved.

### 4.3 Example Cross-System Business Flow

A representative online pickup order illustrates how the systems cooperate:

1. A customer places an order through the e-commerce web application or customer mobile application.
2. The selected channel communicates with shared e-commerce backend services.
3. The e-commerce capability validates the order and requests current inventory availability.
4. Inventory services provide availability information and coordinate reservation or allocation according to the applicable business rules.
5. The order is routed to an appropriate store for fulfillment.
6. Store personnel use store-facing applications to pick and prepare the order.
7. Order status is updated and made available to the customer through the originating digital channel and relevant enterprise systems.
8. Where enabled, customer notifications communicate order progress or pickup readiness.
9. Operational events and selected business data are made available to enterprise analytics.

This flow is conceptual. Detailed rules for inventory reservation, substitutions, cancellations, payment authorization, notification delivery, and order exception handling remain outside the scope of this overview.

## 5. Application and Technology Direction

The scenario establishes a technology direction while intentionally leaving some implementation choices open.

| Area | Established scenario direction | Notes |
|---|---|---|
| Primary public cloud | Google Cloud | Primary cloud platform for centralized and digital services |
| Operational relational database | PostgreSQL | Supports operational application data; exact deployment topology is unresolved |
| Enterprise analytical platform | BigQuery | Supports analytical queries, reporting, and enterprise data analysis |
| Data object storage | Google Cloud Storage (GCS) | Proposed data-lake storage capability |
| Lakehouse table format | Apache Iceberg | Proposed option for managing analytical datasets; implementation is not established |
| Frontend language | TypeScript | Specific web and mobile frameworks are not selected |
| Backend direction | Java with Spring Boot | Scenario technology direction |
| Data processing | Python | Intended for data engineering and analytical processing |
| Infrastructure | Linux and containers | General infrastructure direction; orchestration product is unresolved |
| Integration | APIs and event messaging | Specific API gateway, broker, and messaging technology are unresolved |
| Source control and work management | Atlassian suite | Jira, Confluence, and Bitbucket are included in the scenario |
| Continuous integration | Bitbucket Pipelines | Included as the scenario's pipeline direction; detailed deployment design is out of scope |

### 5.1 Application Architecture Considerations

The architecture should favor clearly defined service boundaries and documented interfaces. The use of Java with Spring Boot for backend services and TypeScript for frontend development provides a consistent direction without requiring the selection of a specific frontend framework or service decomposition strategy.

The web and mobile applications are separate presentation channels. Their implementation may use different presentation technologies while consuming shared backend services and consistent business interfaces.

The mobile application will require additional design consideration for:

- Secure authentication and session management.
- Secure local storage of any permitted device-side data.
- Protected API communication.
- Application versioning, distribution, and updates.
- Mobile device compatibility and platform-specific behavior.
- Push notification registration, delivery, and user preferences.
- Mobile application security testing and release management.

These are architecture considerations, not finalized mobile implementation requirements.

Python is appropriate for data engineering, transformation, validation, and analytical processing workloads. It should not be treated as a replacement for transactional application services.

The architecture should avoid assuming that every business capability must become a separate microservice. Service boundaries should be justified by business ownership, scaling needs, deployment independence, and operational complexity.

## 6. Data Architecture

The architecture distinguishes three broad data domains.

### 6.1 Store-Level Operational Data

Store systems generate and temporarily maintain operational data required for local business activity. Examples include checkout transactions, local inventory activity, order-picking status, and store operational events.

Where connectivity is unavailable, selected store functions must continue using locally available data and services. Store systems may buffer eligible transactions or events for later synchronization. The exact data retained locally, retention period, and synchronization rules require detailed design.

### 6.2 Centralized Operational Data

Centralized operational services support cross-store and digital business processes. PostgreSQL is the established relational database direction for operational workloads.

Examples include order records, inventory coordination data, customer-facing transaction state, and application service data. Both web and mobile applications may consume the same centralized operational services and underlying business data according to their access permissions.

The actual database topology—such as database-per-service, shared database boundaries, regional deployment, or managed database configuration—has not been selected.

PostgreSQL is intended for operational application workloads. It should not be treated as the enterprise analytical platform.

### 6.3 Enterprise Analytical Data

BigQuery is the enterprise analytical platform direction. It supports consolidated analysis across store operations, digital commerce, inventory, software quality, and business performance.

Google Cloud Storage is a proposed object-storage foundation for data-lake capabilities. Apache Iceberg is a proposed table format for managing selected lakehouse datasets. These are architectural proposals, not confirmed deployed components.

A conceptual analytical flow is:

1. Source systems produce operational records, events, and reference data.
2. Batch or streaming ingestion moves approved data into the analytical environment.
3. Data is validated, standardized, and transformed.
4. Curated datasets are made available for enterprise analysis.
5. BigQuery supports reporting, analytical queries, and downstream business intelligence.
6. Analytical findings inform business decisions and operational improvements.

Potential data sources include:

- Point-of-sale transactions.
- Online orders and customer interactions from web and mobile channels.
- Inventory and replenishment activity.
- Supplier and product reference data.
- Store operational data and selected sensor information, where available.
- Software testing and delivery-quality results.

Data ingestion frequency, data ownership, retention, lineage, quality thresholds, and access policies require further definition.

### 6.4 Analytics Use Cases

The scenario includes an enterprise analytics objective that combines software quality with operational and business performance.

Illustrative use cases include:

- Comparing release quality indicators with post-release store incidents.
- Examining application availability alongside checkout or online-order performance.
- Identifying relationships between inventory accuracy and order substitutions.
- Analyzing demand patterns to support inventory forecasting.
- Evaluating fulfillment performance across stores and regions.
- Exploring customer purchasing patterns to support segmentation and merchandising analysis.

These are proposed analytical use cases. They do not imply that CornerMarket currently collects every required data element or has deployed artificial intelligence (AI) models for these purposes.

## 7. Hybrid Deployment Architecture

The conceptual deployment model includes store environments, selected corporate or legacy environments, and Google Cloud.

### 7.1 Store Environment

Store environments support local retail operations, including point-of-sale activity and store-facing workflows. Selected local processing and data buffering capabilities help maintain critical operations during temporary connectivity interruptions.

Store environments synchronize eligible records and events with centralized services when connectivity is available. Synchronization must account for duplicate delivery, delayed events, conflicting updates, and reconciliation.

Not every transaction can safely use eventual synchronization. Payment-related workflows, financial posting, and inventory reservation require explicit consistency, authorization, and reconciliation rules. These details must be addressed in a more detailed solution design.

### 7.2 Corporate and Legacy Environment

The scenario retains selected on-premises corporate services and legacy systems where required. These may include shared enterprise services, existing applications, and identity or access governance capabilities.

The presence of these systems does not establish that all corporate applications remain on-premises. Placement should be evaluated according to business need, integration dependencies, security, availability, cost, and modernization priorities.

### 7.3 Google Cloud Environment

Google Cloud is the primary public cloud platform for centralized and digital capabilities. The conceptual environment may host:

- Customer-facing digital application services supporting the web and mobile channels.
- Centralized application and integration services.
- Operational database services using PostgreSQL.
- Data ingestion and processing capabilities.
- Google Cloud Storage for proposed data-lake storage.
- BigQuery for enterprise analytics and reporting.
- Development, testing, and staging environments.

The specific Google Cloud products, regional topology, network design, availability configuration, and deployment automation are not fully selected in this conceptual architecture.

### 7.4 Connectivity and Recovery

Store, corporate, and cloud environments require secure connectivity and controlled data exchange. The detailed network architecture—including connectivity providers, network segmentation, firewall policies, routing, and regional failover—is outside this document's scope.

At a conceptual level, the design must address:

- Secure communication between environments.
- Authentication and authorization for system integrations.
- Resilient synchronization and retry behavior.
- Monitoring of connectivity and data-transfer failures.
- Recovery and reconciliation after connectivity restoration.
- Protection of locally buffered data.

## 8. Integration Architecture

Integration is required across store applications, digital commerce, inventory, enterprise applications, external providers, and analytical platforms.

### 8.1 API-Based Integration

Application programming interfaces provide controlled request-and-response interactions between systems. They are appropriate for operations that require a direct response, such as checking inventory availability or retrieving order status.

Both the e-commerce web application and customer mobile application consume appropriate backend interfaces. These interfaces should support consistent business rules while enforcing channel-appropriate authentication, authorization, and data access.

API contracts should define authentication, authorization, validation, error responses, versioning, rate limits, and observability requirements.

### 8.2 Event-Based Integration

Event messaging is a proposed integration pattern for distributing business events without requiring every receiving system to be synchronously available.

Potential events include:

- Order placed.
- Inventory adjusted.
- Order allocated to a store.
- Order ready for pickup.
- Order canceled.
- Store transaction synchronized.
- Customer order-status notification requested.

The specific event broker or messaging product is unresolved. Event schemas, delivery guarantees, ordering, duplicate handling, replay, and dead-letter processing require detailed design.

### 8.3 External Integrations

External integrations may include payment service providers, suppliers, and optional third-party delivery partners. Customer-facing web and mobile channels may both initiate payment-related interactions through approved backend services and payment integrations.

Each external connection requires a defined business purpose, approved interface, security review, data-sharing agreement, and operational support model.

No specific external provider is selected in this overview.

## 9. Security, Governance, and Operational Considerations

Security and governance must apply consistently across store, corporate, cloud, and integration environments.

Key considerations include:

- Centralized identity and access governance where appropriate.
- Role-based access aligned with job responsibilities and least privilege.
- Strong authentication for administrative and privileged access.
- Secure customer authentication across web and mobile channels.
- Protection of mobile application sessions and permitted locally stored data.
- Encryption for data in transit and at rest.
- Protection of payment-related and customer information.
- Secrets and credential management for applications and integrations.
- Logging, monitoring, and auditability for critical systems.
- Vulnerability and configuration management.
- Data classification, retention, and access controls.
- Backup, recovery, and business continuity planning.
- Secure software development and controlled release practices.
- Appropriate security testing for web, mobile, backend, and integration components.

The architecture does not prescribe a complete security control implementation or claim compliance certification. Specific regulatory obligations, control mappings, retention periods, recovery objectives, and evidence requirements must be established through formal security and governance activities.

## 10. Architecture Status: Established, Proposed, and Unresolved

To prevent conceptual decisions from being mistaken for deployed capabilities, this document uses three status categories.

| Status | Meaning |
|---|---|
| **Established scenario direction** | A technology or business direction explicitly established for this fictional portfolio scenario |
| **Proposed architecture** | A reasonable architectural component or pattern proposed for the target-state design but not confirmed as an existing deployment |
| **Unresolved decision** | A choice requiring additional requirements, analysis, validation, or stakeholder approval |

### 10.1 Established Scenario Direction

- CornerMarket Grocers is a fictional multi-region discount grocery retailer with approximately 400–500 stores.
- The four product teams are fixed as identified in Section 2.1.
- The digital commerce capability includes separate e-commerce web and customer mobile application channels.
- Both digital channels are intended to use shared backend business services.
- Google Cloud is the primary public cloud direction.
- PostgreSQL is the operational relational database direction.
- BigQuery is the enterprise analytical platform direction.
- TypeScript is the frontend language direction.
- Java with Spring Boot is the backend direction.
- Python is the data engineering and processing direction.
- Linux and containers are part of the infrastructure direction.
- Jira, Confluence, Bitbucket, and Bitbucket Pipelines are included in the Atlassian tooling direction.
- The operating model is hybrid, retaining selected store-level, corporate, and legacy capabilities.

### 10.2 Proposed Architecture

- Google Cloud Storage as a data-lake object-storage capability.
- Apache Iceberg for selected lakehouse datasets.
- API-based integration between application capabilities.
- Event messaging for asynchronous business events.
- Local store buffering and synchronization for eligible operational activity.
- Centralized analytical ingestion and curated datasets.
- Combined software-quality and business-performance analytics.
- Optional integration with third-party delivery partners.
- Mobile-specific capabilities such as push notifications, barcode scanning, and digital coupons.
- Secure mobile device-side storage and mobile application notification services, subject to detailed requirements.

### 10.3 Unresolved Decisions

- Specific web frontend framework.
- Native versus cross-platform mobile application development approach.
- Specific mobile development framework and supporting libraries.
- Mobile application distribution, update, and notification services.
- API gateway and API management product.
- Event broker or messaging platform.
- Container orchestration platform.
- Exact PostgreSQL hosting and database topology.
- Data ingestion and transformation products.
- Data catalog, lineage, and governance tooling.
- Store hardware and local deployment architecture.
- Network segmentation, connectivity, and failover design.
- Payment authorization and transaction reconciliation design.
- Data retention, recovery time, and recovery point objectives.
- Detailed service boundaries and deployment topology.
- External provider selections and integration contracts.

## 11. Scope and Limitations

This document describes a conceptual enterprise target-state architecture. It is intended to support portfolio demonstration of systems analysis, architecture reasoning, technology evaluation, and documentation practices.

It does not constitute:

- A production-ready solution architecture.
- A detailed network or infrastructure design.
- A final cloud product bill of materials.
- A security authorization package or compliance assessment.
- A database schema or physical data model.
- A detailed application programming interface specification.
- A final implementation plan, delivery estimate, or vendor selection.
- A finalized mobile application design or implementation specification.

All company details, scale estimates, workflows, proposed components, and analytical examples are fictional or illustrative. No real client systems, production configurations, or operational datasets are represented.

## 12. Related Project Artifacts

The following artifacts are intended to complement this overview:

| Artifact | Purpose |
|---|---|
| Enterprise System Context Diagram | Shows users, external parties, major systems, system boundaries, and high-level interactions, including separate web and mobile channels |
| Logical Enterprise Architecture Diagram | Shows major application capabilities, digital channels, integration services, and data platforms |
| Hybrid Deployment Architecture Diagram | Shows conceptual placement across store, corporate, and Google Cloud environments |
| Enterprise Data Flow Diagram | Shows source data, ingestion, storage, processing, analytics, and business outcomes |
| System Component Inventory | Provides a consistent register of component IDs, purpose, ownership, technology direction, hosting, and dependencies |
| Architecture Decisions and Considerations | Records key decisions, rationale, assumptions, trade-offs, and unresolved questions |

---

## Appendix A. Acronyms and Terms

| Term | Meaning |
|---|---|
| AI | Artificial intelligence |
| API | Application programming interface |
| GCS | Google Cloud Storage |
| POS | Point of sale |
| iOS | Apple's mobile operating system |
| Android | Google's mobile operating system |
| Lakehouse | An analytical data architecture combining data-lake flexibility with data-management and analytical capabilities commonly associated with data warehouses |
| Operational data | Data used to run business transactions and day-to-day application workflows |
| Analytical data | Data prepared for reporting, trend analysis, and decision support |
| Event | A record that something meaningful happened in a business or application process |
| Eventual synchronization | A model in which data changes are propagated between systems after a delay rather than being immediately consistent everywhere |
| Target-state architecture | A conceptual description of the intended future architecture, not necessarily the current deployed environment |
