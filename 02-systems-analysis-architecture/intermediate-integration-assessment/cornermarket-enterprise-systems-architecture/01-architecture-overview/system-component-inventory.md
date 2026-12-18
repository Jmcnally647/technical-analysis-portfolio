
# CornerMarket Grocers — System Component Inventory

**Project:** CornerMarket Enterprise Systems Architecture  
**Portfolio category:** Systems Analysis & Architecture  
**Project level:** Intermediate  
**Document type:** Enterprise system component inventory  
**Scenario status:** Fictional and illustrative  
**Related document:** `cornermarket-enterprise-systems-architecture-overview.md`

---

## 1. Purpose

This inventory identifies the major logical systems, application capabilities, data platforms, integration services, infrastructure components, development tools, and external dependencies within the proposed CornerMarket Grocers enterprise architecture.

It provides a common reference for the architecture diagrams and supporting documentation.

The inventory establishes:

- Consistent component identifiers and names.
- Business purpose and functional responsibility.
- Conceptual product team ownership.
- Technology and platform direction.
- Proposed hosting environments.
- Major data dependencies and integrations.
- Architectural status and unresolved decisions.

This is a conceptual architecture inventory, not a production configuration register or a complete infrastructure asset inventory.

## 2. Component Status Definitions

Each component is assigned a status to distinguish established scenario decisions from architectural proposals.

| Status | Definition |
|---|---|
| Established | Explicitly established business or technology direction within the fictional CornerMarket scenario. |
| Proposed | A recommended architectural component or capability that has not been confirmed as an existing deployment. |
| Unresolved | A technology, implementation, ownership, or deployment decision requiring further analysis. |
| External | An external organization or system with which CornerMarket may exchange information. |

A component may have an established business purpose while its specific implementation remains unresolved.

## 3. Application Components

Application components represent the primary business capabilities supporting CornerMarket's retail operations.

| Component ID | Component name | Business purpose | Primary product team | Status |
|---|---|---|---|---|
| APP-01 | POS and Store Applications | Support checkout, sales transactions, and core store workflows. | POS and Store Applications | Established capability |
| APP-02 | E-commerce and Mobile | Represent the overall customer-facing digital commerce capability and its application channels. | E-commerce and Mobile | Established capability |
| APP-02A | E-commerce Web Application | Support browser-based product browsing, customer accounts, and online ordering. | E-commerce and Mobile | Established channel |
| APP-02B | Customer Mobile Application | Support mobile product browsing, customer accounts, and online ordering through iOS and Android applications. | E-commerce and Mobile | Established channel |
| APP-03 | Inventory Management | Maintain inventory visibility, stock movement, replenishment coordination, and availability information. | Inventory and Supply Chain | Established capability |
| APP-04 | Store Fulfillment | Coordinate store-based preparation, picking, staging, and customer pickup of online orders. | E-commerce and Mobile, with store operations support | Proposed capability |
| APP-05 | Enterprise Applications | Support shared corporate applications and enterprise business processes. | Enterprise Applications and Data | Established capability |

APP-02 is the parent logical capability. APP-02A and APP-02B identify the two distinct customer-facing application channels within that capability. They are separate architecture components for documentation and design purposes, but they may share backend services and business logic.

### 3.1 Application Component Notes

**APP-01 — POS and Store Applications**

Supports daily store operations, including checkout and transaction processing.

Architectural considerations:

- Store operations must tolerate temporary network interruptions.
- Selected transaction data may require local buffering.
- Transaction synchronization must support recovery and reconciliation.
- Payment-related workflows require explicit authorization and consistency rules.
- Store systems must exchange appropriate operational information with centralized services.

**APP-02 — E-commerce and Mobile**

Represents CornerMarket's overall digital commerce capability. It includes the web and mobile application channels described below.

Architectural considerations:

- Both channels support digital shopping and online ordering.
- Both channels use shared backend business services wherever practical.
- Customer, product, pricing, inventory, and order information should remain consistent across channels.
- Backend services provide controlled access to inventory, checkout, payment, and fulfillment capabilities.
- Channel-specific presentation and interaction requirements may differ without duplicating core business logic.

**APP-02A — E-commerce Web Application**

Provides the browser-based customer shopping and ordering experience.

Architectural considerations:

- Supports product browsing, search, and pricing.
- Provides customer account and loyalty capabilities.
- Supports shopping cart and checkout workflows.
- Enables online order placement.
- Supports store selection and pickup scheduling.
- Provides order-status visibility.
- Communicates with shared backend services through defined application interfaces.

The specific frontend framework and deployment implementation remain unresolved.

**APP-02B — Customer Mobile Application**

Provides the customer shopping and ordering experience through mobile devices running iOS and Android.

Architectural considerations:

- Provides product browsing, search, and pricing.
- Supports customer accounts and loyalty capabilities.
- Supports shopping cart, checkout, and online order placement.
- Enables store selection and pickup scheduling.
- Provides order-status visibility.
- May use push notifications for order updates and customer communications.
- May introduce mobile-specific features such as barcode scanning and digital coupons.
- Uses shared backend business services wherever practical.
- Requires appropriate mobile application authentication, secure local storage, protected API communication, and application update management.

Mobile-specific features beyond the core shopping and ordering experience are proposed capabilities, not confirmed requirements.

The mobile implementation approach—native or cross-platform—and the development framework have not been selected.

**Shared Digital Backend Considerations**

The web and mobile applications are separate customer-facing channels, not necessarily separate backend systems.

Shared backend capabilities may include:

- Product catalog and pricing.
- Customer accounts and loyalty.
- Inventory availability.
- Shopping cart and checkout.
- Order management and order status.
- Store selection and fulfillment coordination.
- Payment service integration.

This approach reduces duplicated business logic and supports consistent customer experiences.

**APP-03 — Inventory Management**

Coordinates inventory information across stores and enterprise operations.

Architectural considerations:

- Maintains inventory visibility across locations.
- Supports stock adjustments and replenishment processes.
- Provides availability information to both digital application channels.
- Coordinates inventory allocation for online orders.
- Exchanges inventory information with enterprise reporting and analytics.

**APP-04 — Store Fulfillment**

Coordinates the physical preparation and handoff of online orders.

Architectural considerations:

- Receives orders assigned to individual stores.
- Supports picking and preparation workflows.
- Communicates fulfillment status to digital commerce.
- Coordinates substitutions and exceptions according to business rules.
- Supports customer pickup and optional third-party delivery handoff.
- Provides fulfillment status for customer-facing web and mobile experiences.

This is a proposed logical capability. It does not establish a particular commercial fulfillment product or separate application deployment.

**APP-05 — Enterprise Applications**

Represents shared corporate and enterprise business applications.

Architectural considerations:

- Supports enterprise business processes.
- Exchanges information with operational systems.
- May include selected legacy applications.
- Supports corporate reporting and business operations.
- Integrates with enterprise identity and access governance capabilities where applicable.

Specific enterprise application products and system boundaries remain unresolved.

## 4. Integration Components

Integration components provide controlled communication and data exchange between enterprise systems.

| Component ID | Component name | Business purpose | Ownership | Status |
|---|---|---|---|---|
| INT-01 | API and Integration Services | Provide controlled application interfaces and coordinate system-to-system communication. | Shared capability; ownership to be confirmed | Proposed |
| INT-02 | Event and Messaging Capability | Distribute business events and support asynchronous system integration. | Shared capability; ownership to be confirmed | Proposed |

### 4.1 INT-01 — API and Integration Services

Application programming interfaces (APIs) provide structured communication between application capabilities.

Potential interactions include:

- The e-commerce web application requesting inventory availability.
- The customer mobile application requesting inventory availability.
- Both digital channels submitting online orders through shared backend services.
- Inventory services receiving stock adjustments.
- Store fulfillment updating order status.
- Enterprise applications exchanging business information.
- External providers exchanging approved transaction or status information.
- Mobile applications registering for approved notification-related services where required.

Technology direction:

- APIs are an established integration pattern.
- A specific API gateway or management product has not been selected.
- Interface contracts, authentication, authorization, versioning, and error handling require detailed design.
- Mobile and web clients must use appropriately secured interfaces and must not rely on trusted device-side enforcement of business rules.

### 4.2 INT-02 — Event and Messaging Capability

Event messaging supports asynchronous communication between systems.

Potential business events include:

- Order placed.
- Inventory adjusted.
- Order allocated to a store.
- Order ready for pickup.
- Order canceled.
- Store transaction synchronized.
- Customer order-status notification requested.

Technology direction:

- Event-based integration is a proposed architecture pattern.
- The messaging platform or broker is unresolved.
- Event delivery, ordering, duplicate handling, replay, and failure recovery require further design.
- Customer notifications may use events generated by backend services, with delivery handled through an appropriate notification capability.

The specific mobile push notification provider and delivery implementation are unresolved.

## 5. Data Components

Data components support operational transactions, enterprise analytics, and analytical data management.

| Component ID | Component name | Business purpose | Technology direction | Hosting direction | Status |
|---|---|---|---|---|---|
| DATA-01 | Operational Relational Database | Store and manage application transaction data. | PostgreSQL | Centralized Google Cloud services; exact topology unresolved | Established technology direction |
| DATA-02 | Enterprise Analytical Platform | Support enterprise reporting, analytical queries, and business intelligence. | BigQuery | Google Cloud | Established technology direction |
| DATA-03 | Data Lake Object Storage | Store source, raw, and intermediate analytical datasets. | Google Cloud Storage (GCS) | Google Cloud | Proposed |
| DATA-04 | Lakehouse Table Management | Provide structured table management for selected analytical datasets. | Apache Iceberg | Proposed integration with the cloud data platform | Proposed |

### 5.1 DATA-01 — Operational Relational Database

PostgreSQL is the established relational database technology direction for operational application workloads.

Potential data domains include:

- Online order records.
- Inventory coordination data.
- Application service data.
- Customer-facing transaction state.
- Selected operational reference information.
- Digital commerce data accessed by both web and mobile channels.

Architectural considerations:

- Supports transactional application workloads.
- Must maintain appropriate data integrity and consistency.
- Requires backup, recovery, and access controls.
- Database boundaries and ownership must align with application responsibilities.
- The exact deployment model remains unresolved.
- Customer-facing applications should access approved business services rather than directly connecting to operational databases.

PostgreSQL is not intended to replace the enterprise analytical platform.

### 5.2 DATA-02 — Enterprise Analytical Platform

BigQuery provides the enterprise analytical platform direction.

Potential analytical domains include:

- Point-of-sale transactions.
- Digital commerce activity from web and mobile channels.
- Inventory and supply chain performance.
- Store operations.
- Software quality and release performance.
- Enterprise business performance.

Architectural considerations:

- Supports analytical queries and enterprise reporting.
- Consolidates approved data from multiple source systems.
- Supports historical and cross-domain analysis.
- Must incorporate appropriate data governance and access controls.
- Should remain separate from operational transaction processing.

### 5.3 DATA-03 — Data Lake Object Storage

Google Cloud Storage is proposed as the object-storage foundation for data-lake capabilities.

Potential uses include:

- Retaining approved source datasets.
- Storing intermediate data-processing outputs.
- Supporting analytical ingestion workflows.
- Maintaining selected historical datasets.

This is a proposed architecture component, not a confirmed deployed service.

### 5.4 DATA-04 — Lakehouse Table Management

Apache Iceberg is proposed as a table format for selected analytical datasets.

Potential benefits include:

- Structured management of analytical tables.
- Support for large analytical datasets.
- Schema evolution capabilities.
- Table metadata and snapshot management.

The final use of Apache Iceberg requires compatibility, operational, governance, and cost evaluation.

## 6. Cloud and Infrastructure Components

| Component ID | Component name | Business purpose | Technology or platform | Hosting direction | Status |
|---|---|---|---|---|---|
| CLOUD-01 | Primary Public Cloud Platform | Provide centralized application, data, and digital service hosting. | Google Cloud | Public cloud | Established |
| INFRA-01 | Store Infrastructure | Support local store applications, transaction processing, and operational continuity. | Linux and selected local infrastructure | Individual store environments | Established operating requirement; implementation unresolved |
| INFRA-02 | Corporate and Legacy Infrastructure | Support selected corporate services and retained legacy applications. | Existing and selected on-premises technologies | Corporate environment | Established hybrid requirement; implementation unresolved |

### 6.1 CLOUD-01 — Google Cloud

Google Cloud is the primary public cloud direction for CornerMarket.

Potential hosted capabilities include:

- Digital application backend services supporting the web and mobile channels.
- Centralized application services.
- Integration services.
- PostgreSQL operational database services.
- BigQuery analytical services.
- Proposed Google Cloud Storage data-lake capabilities.
- Development, testing, and staging environments.

The specific cloud services, deployment regions, availability configuration, and network architecture remain subject to detailed design.

### 6.2 INFRA-01 — Store Infrastructure

Store infrastructure supports local business operations.

Potential responsibilities include:

- Local POS operations.
- Store-facing applications.
- Selected local transaction processing.
- Temporary data buffering.
- Secure synchronization with centralized services.

Store infrastructure must support critical operations during temporary connectivity interruptions.

Specific hardware, operating configurations, and local database technologies have not been selected.

### 6.3 INFRA-02 — Corporate and Legacy Infrastructure

The architecture retains selected corporate and legacy systems where required.

Potential responsibilities include:

- Shared corporate applications.
- Existing enterprise services.
- Identity and access governance.
- Legacy application integration.

The architecture does not assume that all corporate applications remain on-premises.

## 7. Development and Delivery Tooling

| Component ID | Component name | Business purpose | Technology | Status |
|---|---|---|---|---|
| DEV-01 | Source Control and Collaboration | Manage source repositories, work items, and technical collaboration. | Atlassian suite, including Bitbucket, Jira, and Confluence | Established scenario direction |
| DEV-02 | Continuous Integration Pipeline | Support automated build and integration workflows. | Bitbucket Pipelines | Established scenario direction |

### 7.1 DEV-01 — Source Control and Collaboration

The Atlassian toolchain supports development collaboration and source management.

Included capabilities:

- Bitbucket for source code repositories.
- Jira for work and issue tracking.
- Confluence for technical documentation and collaboration.

### 7.2 DEV-02 — Continuous Integration Pipeline

Bitbucket Pipelines is the established continuous integration direction.

Potential responsibilities include:

- Automated build execution.
- Unit and integration test execution.
- Code quality checks.
- Build artifact generation.
- Controlled integration with deployment workflows.
- Appropriate validation and release controls for web and mobile application changes.

The detailed continuous delivery and deployment architecture is outside this inventory's scope.

## 8. External Systems and Dependencies

External systems represent organizations or services that may exchange information with CornerMarket.

| Component ID | External system or party | Business purpose | Integration direction | Status |
|---|---|---|---|---|
| EXT-01 | Payment Service Provider | Support payment authorization and related payment processing. | Secure integration with digital and store transaction workflows | External dependency |
| EXT-02 | Supplier Systems | Exchange product, supplier, purchase, and replenishment information. | Approved enterprise and supply chain interfaces | External dependency |
| EXT-03 | Third-Party Delivery Provider | Optionally support delivery handoff for eligible online orders. | Integration with e-commerce and store fulfillment capabilities | Optional external dependency |

### 8.1 External Integration Considerations

External integrations require:

- Defined business ownership.
- Approved interface contracts.
- Authentication and authorization.
- Secure transmission and protection of sensitive data.
- Error handling and retry mechanisms.
- Monitoring and operational support.
- Data-sharing and contractual review.

No specific payment provider, supplier platform, or delivery partner has been selected.

CornerMarket does not operate its own delivery fleet.

## 9. Major Component Dependencies

The following table identifies important logical relationships between components.

| Source component | Target component | Interaction or dependency |
|---|---|---|
| APP-02A E-commerce Web Application | APP-02 Shared Digital Backend Capability | Uses shared backend business services. |
| APP-02B Customer Mobile Application | APP-02 Shared Digital Backend Capability | Uses shared backend business services. |
| APP-02 Shared Digital Backend Capability | APP-03 Inventory Management | Requests product availability and inventory information. |
| APP-02 Shared Digital Backend Capability | APP-04 Store Fulfillment | Submits online orders for store-based fulfillment. |
| APP-04 Store Fulfillment | APP-01 POS and Store Applications | Exchanges relevant store operational and fulfillment information. |
| APP-03 Inventory Management | DATA-01 PostgreSQL | Uses operational data storage where applicable. |
| APP-02 Shared Digital Backend Capability | DATA-01 PostgreSQL | Uses operational data storage where applicable. |
| APP-01 POS and Store Applications | INT-01 API and Integration Services | Exchanges approved operational information with centralized services. |
| APP-02A E-commerce Web Application | INT-01 API and Integration Services | Uses defined interfaces to access shared backend capabilities. |
| APP-02B Customer Mobile Application | INT-01 API and Integration Services | Uses secured interfaces to access shared backend capabilities. |
| APP-03 Inventory Management | INT-02 Event and Messaging Capability | May publish or consume inventory-related events. |
| APP-04 Store Fulfillment | INT-02 Event and Messaging Capability | May publish or consume order and fulfillment events. |
| APP-01 through APP-05 | DATA-02 BigQuery | Provide approved source data for enterprise analytics through ingestion processes. |
| DATA-03 Data Lake Object Storage | DATA-04 Lakehouse Table Management | Proposed relationship for structured analytical datasets. |
| DATA-03 and DATA-04 | DATA-02 BigQuery | Proposed analytical data integration; detailed implementation unresolved. |
| CLOUD-01 Google Cloud | DATA-01 and DATA-02 | Provides the primary cloud hosting direction for centralized data services. |
| DEV-01 Bitbucket | DEV-02 Bitbucket Pipelines | Supports source-controlled automated build workflows. |
| APP-02 Shared Digital Backend Capability | EXT-01 Payment Service Provider | Supports approved payment-related interactions. |
| APP-03 Inventory Management | EXT-02 Supplier Systems | Supports approved supply chain data exchange. |
| APP-04 Store Fulfillment | EXT-03 Third-Party Delivery Provider | Optional delivery handoff integration. |
| APP-02 Shared Digital Backend Capability | INT-02 Event and Messaging Capability | May generate order-status events for customer notification workflows. |

These relationships describe logical dependencies. They do not prescribe synchronous communication, physical network paths, or specific deployment topology.

The APP-02 parent capability is used to describe shared backend dependencies. APP-02A and APP-02B identify the separate presentation channels consuming those services.

## 10. Ownership and Governance Considerations

Component ownership should be aligned with business responsibility and technical accountability.

The four product teams remain:

1. POS and Store Applications.
2. E-commerce and Mobile.
3. Inventory and Supply Chain.
4. Enterprise Applications and Data.

The E-commerce and Mobile product team is responsible for the customer-facing web and mobile application channels and their coordination with shared digital backend capabilities.

Some capabilities, particularly integration, infrastructure, security, and enterprise data governance, may require shared ownership or coordination across teams.

The inventory intentionally avoids assigning an unconfirmed dedicated platform or infrastructure team.

Future refinement should identify:

- Business owner.
- Technical owner.
- Operational support responsibility.
- Data owner and steward.
- Security responsibility.
- Change and release accountability.

## 11. Unresolved Architecture Decisions

The following decisions require additional analysis before the architecture can be considered implementation-ready.

| Area | Unresolved decision | Why it matters |
|---|---|---|
| Web frontend | Specific TypeScript frontend framework | Affects development standards and web application architecture. |
| Mobile application | Native versus cross-platform development approach | Affects development, testing, platform compatibility, and maintenance. |
| Mobile framework | Specific development framework and supporting libraries | Affects implementation standards and technology dependencies. |
| Mobile services | Push notification provider and mobile application distribution approach | Affects customer communications, application updates, and operational support. |
| API management | API gateway or management product | Affects security, routing, governance, and observability. |
| Event messaging | Messaging platform or broker | Affects asynchronous integration and operational support. |
| Containers | Container orchestration platform | Affects deployment, scaling, and infrastructure management. |
| PostgreSQL | Database hosting and topology | Affects availability, resilience, performance, and cost. |
| Store systems | Local infrastructure and buffering implementation | Affects store continuity and recovery. |
| Data engineering | Ingestion and transformation tooling | Affects analytical data reliability and maintainability. |
| Lakehouse | Final Apache Iceberg adoption decision | Requires compatibility and operational evaluation. |
| Network | Connectivity, segmentation, and failover design | Affects security and hybrid operations. |
| Security | Detailed control implementation and governance | Affects risk management and regulatory obligations. |
| Data governance | Retention, lineage, classification, and ownership | Affects data quality, compliance, and usability. |

## 12. Inventory Scope and Limitations

This inventory represents a conceptual logical architecture.

It does not represent:

- A verified production asset inventory.
- A complete list of deployed applications.
- A physical infrastructure inventory.
- A finalized cloud service configuration.
- A complete network or security architecture.
- A database schema or detailed data dictionary.
- Confirmed vendor or product selections beyond the established scenario direction.

All components, ownership assignments, relationships, and proposed capabilities are fictional or illustrative.

The inventory should be updated when architecture decisions change so that the companion diagrams and documentation remain consistent.

---

## Appendix A. Acronyms and Terms

| Term | Meaning |
|---|---|
| API | Application programming interface |
| GCS | Google Cloud Storage |
| POS | Point of sale |
| AI | Artificial intelligence |
| CI | Continuous integration |
| CI/CD | Continuous integration and continuous delivery or deployment |
| iOS | Apple's mobile operating system |
| Android | Google's mobile operating system |
| Lakehouse | Analytical architecture combining data-lake flexibility with data-management capabilities commonly associated with data warehouses |
| Operational database | Database supporting business transactions and application workflows |
| Analytical platform | Platform supporting reporting, large-scale queries, and decision support |
| Component ID | Unique identifier used to reference a logical architecture component |
| External dependency | A system or service operated outside the organization's direct application environment |
