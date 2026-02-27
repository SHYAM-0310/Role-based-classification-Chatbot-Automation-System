# SYSTEM ARCHITECTURE DIAGRAMS
## Role-Based Lead Classification and Chatbot Automation System

---

## 📐 DIAGRAM 1: High-Level System Architecture 

```
╔══════════════════════════════════════════════════════════════════════════════╗
║                          USER INTERACTION LAYER                               ║
║                                                                               ║
║   ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐  ║
║   │   Web   │    │ Mobile  │    │WhatsApp │    │   SMS   │    │  Voice  │  ║
║   │   App   │    │   App   │    │   Bot   │    │   Bot   │    │   Bot   │  ║
║   └────┬────┘    └────┬────┘    └────┬────┘    └────┬────┘    └────┬────┘  ║
║        │              │              │              │              │         ║
╚════════╪══════════════╪══════════════╪══════════════╪══════════════╪═════════╝
         │              │              │              │              │
         └──────────────┴──────────────┴──────────────┴──────────────┘
                                       │
                                       ▼
╔══════════════════════════════════════════════════════════════════════════════╗
║                            API GATEWAY LAYER                                  ║
║  ┌────────────────────────────────────────────────────────────────────────┐  ║
║  │  • Authentication & Authorization    • Rate Limiting & Throttling      │  ║
║  │  • Request Validation                • Load Balancing                  │  ║
║  └────────────────────────────────────────────────────────────────────────┘  ║
╚═══════════════════════════════════════╪══════════════════════════════════════╝
                                        │
                                        ▼
╔══════════════════════════════════════════════════════════════════════════════╗
║                      ROLE CLASSIFICATION ENGINE                               ║
║                                                                               ║
║  ┌──────────────────────────────────────────────────────────────────────┐   ║
║  │                        Lead Intake Service                            │   ║
║  │   ┌──────────┐      ┌──────────┐      ┌──────────┐                  │   ║
║  │   │   CSV    │      │   Web    │      │   API    │                  │   ║
║  │   │  Import  │      │   Form   │      │  Input   │                  │   ║
║  │   └─────┬────┘      └─────┬────┘      └─────┬────┘                  │   ║
║  │         └──────────────────┴──────────────────┘                       │   ║
║  │                            │                                          │   ║
║  │                            ▼                                          │   ║
║  │                 ┌──────────────────────┐                              │   ║
║  │                 │  Lead_Type Extractor │                              │   ║
║  │                 └──────────┬───────────┘                              │   ║
║  │                            │                                          │   ║
║  │                            ▼                                          │   ║
║  │                 ┌──────────────────────┐                              │   ║
║  │                 │   Role Classifier    │                              │   ║
║  │                 │                      │                              │   ║
║  │                 │  Buyer → BUYER       │                              │   ║
║  │                 │  Channel Partner →   │                              │   ║
║  │                 │    CHANNEL_PARTNER   │                              │   ║
║  │                 │  Site Visit →        │                              │   ║
║  │                 │    SITE_VISIT        │                              │   ║
║  │                 │  Enquiry → UNKNOWN   │                              │   ║
║  │                 └──────────┬───────────┘                              │   ║
║  │                            │                                          │   ║
║  │                            ▼                                          │   ║
║  │                 ┌──────────────────────┐                              │   ║
║  │                 │  Validation & Error  │                              │   ║
║  │                 │   Handling Layer     │                              │   ║
║  │                 └──────────┬───────────┘                              │   ║
║  └────────────────────────────┼──────────────────────────────────────────┘   ║
╚═══════════════════════════════╪══════════════════════════════════════════════╝
                                │
                                ▼
╔══════════════════════════════════════════════════════════════════════════════╗
║                          DATA STORAGE LAYER                                   ║
║                                                                               ║
║  ┌──────────────────┐    ┌──────────────────┐    ┌──────────────────┐       ║
║  │    PostgreSQL    │    │      Redis       │    │  Google Sheets   │       ║
║  │  Primary Database│    │   Cache Layer    │    │   (Demo/Backup)  │       ║
║  │                  │    │                  │    │                  │       ║
║  │  • Leads         │    │  • Sessions      │    │  • Name          │       ║
║  │  • Conversations │    │  • Role Cache    │    │  • Phone         │       ║
║  │  • Audit Logs    │    │  • Temp Data     │    │  • Lead_Type     │       ║
║  │  • Violations    │    │  • TTL: 1 hour   │    │  • Role          │       ║
║  └──────────────────┘    └──────────────────┘    └──────────────────┘       ║
╚═══════════════════════════════╪══════════════════════════════════════════════╝
                                │
                                ▼
╔══════════════════════════════════════════════════════════════════════════════╗
║                           ROUTING ENGINE                                      ║
║  ┌────────────────────────────────────────────────────────────────────────┐  ║
║  │                      ChatbotRouter Service                              │  ║
║  │                                                                         │  ║
║  │  1. Resolve User Role (from cache/database)                            │  ║
║  │  2. Load Role-Specific Configuration                                   │  ║
║  │  3. Select Appropriate Chatbot Instance                                │  ║
║  │  4. Apply Access Control Policies                                      │  ║
║  │  5. Route Message to Chatbot                                           │  ║
║  └────────────────────────────────────────────────────────────────────────┘  ║
╚═══════════════════════════════╪══════════════════════════════════════════════╝
                                │
                                ▼
╔══════════════════════════════════════════════════════════════════════════════╗
║                        CHATBOT SERVICE LAYER                                  ║
║                                                                               ║
║  ┌─────────────────┐   ┌─────────────────┐   ┌─────────────────┐            ║
║  │  BUYER CHATBOT  │   │ CHANNEL_PARTNER │   │  SITE_VISIT     │            ║
║  │                 │   │    CHATBOT      │   │   CHATBOT       │            ║
║  │  ┌───────────┐  │   │  ┌───────────┐  │   │  ┌───────────┐  │            ║
║  │  │  Prompt   │  │   │  │  Prompt   │  │   │  │  Prompt   │  │            ║
║  │  │ Template  │  │   │  │ Template  │  │   │  │ Template  │  │            ║
║  │  └───────────┘  │   │  └───────────┘  │   │  └───────────┘  │            ║
║  │  ┌───────────┐  │   │  ┌───────────┐  │   │  ┌───────────┐  │            ║
║  │  │  Intent   │  │   │  │  Intent   │  │   │  │  Intent   │  │            ║
║  │  │Classifier │  │   │  │Classifier │  │   │  │Classifier │  │            ║
║  │  └───────────┘  │   │  └───────────┘  │   │  └───────────┘  │            ║
║  │  ┌───────────┐  │   │  ┌───────────┐  │   │  ┌───────────┐  │            ║
║  │  │Knowledge  │  │   │  │Knowledge  │  │   │  │Knowledge  │  │            ║
║  │  │Base Access│  │   │  │Base Access│  │   │  │Base Access│  │            ║
║  │  └───────────┘  │   │  └───────────┘  │   │  └───────────┘  │            ║
║  │  ┌───────────┐  │   │  ┌───────────┐  │   │  ┌───────────┐  │            ║
║  │  │ Response  │  │   │  │ Response  │  │   │  │ Response  │  │            ║
║  │  │Generator  │  │   │  │Generator  │  │   │  │Generator  │  │            ║
║  │  └───────────┘  │   │  └───────────┘  │   │  └───────────┘  │            ║
║  └─────────────────┘   └─────────────────┘   └─────────────────┘            ║
║                                                                               ║
║  ┌────────────────────────────────────────────────────────────────────────┐  ║
║  │                        SHARED SERVICES                                  │  ║
║  │   ┌──────────┐      ┌──────────┐      ┌──────────┐                    │  ║
║  │   │  Intent  │      │ Response │      │ Content  │                    │  ║
║  │   │  Filter  │      │Validator │      │Sanitizer │                    │  ║
║  │   └──────────┘      └──────────┘      └──────────┘                    │  ║
║  └────────────────────────────────────────────────────────────────────────┘  ║
╚═══════════════════════════════╪══════════════════════════════════════════════╝
                                │
                                ▼
╔══════════════════════════════════════════════════════════════════════════════╗
║                       KNOWLEDGE BASE LAYER                                    ║
║                                                                               ║
║  ┌─────────────────┐   ┌─────────────────┐   ┌─────────────────┐            ║
║  │  KB_BUYER_      │   │  KB_PARTNER_    │   │ KB_SITEVISIT_   │            ║
║  │  PROPERTIES     │   │  COMMISSION     │   │   BOOKING       │            ║
║  └─────────────────┘   └─────────────────┘   └─────────────────┘            ║
║  ┌─────────────────┐   ┌─────────────────┐   ┌─────────────────┐            ║
║  │  KB_BUYER_      │   │  KB_PARTNER_    │   │ KB_SITEVISIT_   │            ║
║  │  FINANCING      │   │  INVENTORY      │   │  PROPERTIES     │            ║
║  └─────────────────┘   └─────────────────┘   └─────────────────┘            ║
║                                                                               ║
║  ┌────────────────────────────────────────────────────────────────────────┐  ║
║  │              Knowledge Base Access Control Layer                        │  ║
║  │  • Role-based KB filtering  • Query validation  • Result sanitization  │  ║
║  └────────────────────────────────────────────────────────────────────────┘  ║
╚═══════════════════════════════╪══════════════════════════════════════════════╝
                                │
                                ▼
╔══════════════════════════════════════════════════════════════════════════════╗
║                     MONITORING & AUDIT SYSTEM                                 ║
║                                                                               ║
║  ┌─────────────────┐   ┌─────────────────┐   ┌─────────────────┐            ║
║  │ Logging Service │   │    Metrics      │   │  Alert System   │            ║
║  │                 │   │   Collection    │   │                 │            ║
║  │ • Conversations │   │ • Request count │   │ • Violations    │            ║
║  │ • Classifications│   │ • Response time │   │ • System errors │            ║
║  │ • Access logs   │   │ • Error rate    │   │ • Anomalies     │            ║
║  │ • Violations    │   │ • Role stats    │   │ • Escalation    │            ║
║  └─────────────────┘   └─────────────────┘   └─────────────────┘            ║
║                                                                               ║
║  ┌────────────────────────────────────────────────────────────────────────┐  ║
║  │                      Compliance Dashboard                               │  ║
║  │  • Real-time monitoring  • Violation tracking  • Performance metrics   │  ║
║  └────────────────────────────────────────────────────────────────────────┘  ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

---

## 📊 DIAGRAM 2: Data Flow Diagram 

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│                         USER SENDS MESSAGE                              │
│                    "I'm looking for a 2BHK apartment"                   │
│                                                                         │
└────────────────────────────────┬────────────────────────────────────────┘
                                 │
                                 ▼
                    ┌────────────────────────┐
                    │     API GATEWAY        │
                    │  • Authenticate        │
                    │  • Validate Request    │
                    └────────┬───────────────┘
                             │
                             ▼
                    ┌────────────────────────┐
                    │   ROLE RESOLVER        │
                    │  • Check Cache         │
                    │  • Query Database      │
                    │  • Return: "BUYER"     │
                    └────────┬───────────────┘
                             │
                             ▼
                    ┌────────────────────────┐
                    │   CHATBOT ROUTER       │
                    │  • Load BUYER config   │
                    │  • Select BUYER bot    │
                    └────────┬───────────────┘
                             │
                             ▼
                    ┌────────────────────────┐
                    │    BUYER CHATBOT       │
                    │  • Classify Intent     │
                    │  • Query KB_BUYER      │
                    │  • Generate Response   │
                    └────────┬───────────────┘
                             │
                             ▼
                    ┌────────────────────────┐
                    │  RESPONSE VALIDATOR    │
                    │  • Check keywords      │
                    │  • Verify boundaries   │
                    │  • Sanitize content    │
                    └────────┬───────────────┘
                             │
                             ▼
┌────────────────────────────────────────────────────────────────────────┐
│                                                                        │
│                    RESPONSE TO USER                                    │
│  "I found 3 properties: Titan Heights, Green Valley, Skyline..."      │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 🔄 DIAGRAM 3: Role Classification Flow 

```
┌──────────────────────────────────────────────────────────────────────────┐
│                         LEAD ENTERS SYSTEM                               │
│                  Name: "Siddharth Tripathi"                              │
│                  Phone: "7564209312"                                     │
│                  Lead_Type: "Buyer"                                      │
└────────────────────────────────┬─────────────────────────────────────────┘
                                 │
                                 ▼
                    ╔════════════════════════╗
                    ║  CLASSIFICATION ENGINE ║
                    ╚════════════╤═══════════╝
                                 │
                    ┌────────────┴────────────┐
                    │   Read Lead_Type        │
                    │   Value: "Buyer"        │
                    └────────────┬────────────┘
                                 │
                                 ▼
                    ┌────────────────────────┐
                    │   Apply Mapping Rules  │
                    │                        │
                    │   IF "Buyer"           │
                    │     → "BUYER" ✓        │
                    │   IF "Channel Partner" │
                    │     → "CHANNEL_PARTNER"│
                    │   IF "Site Visit"      │
                    │     → "SITE_VISIT"     │
                    │   ELSE                 │
                    │     → "UNKNOWN"        │
                    └────────────┬───────────┘
                                 │
                                 ▼
                    ┌────────────────────────┐
                    │   Assign Role          │
                    │   Role: "BUYER"        │
                    │   Status: "SUCCESS"    │
                    └────────────┬───────────┘
                                 │
                                 ▼
                    ┌────────────────────────┐
                    │   Store in Database    │
                    │   + Cache in Redis     │
                    └────────────┬───────────┘
                                 │
                                 ▼
┌────────────────────────────────────────────────────────────────────────┐
│                    LEAD CLASSIFIED AS "BUYER"                          │
│              Ready for routing to BUYER Chatbot                        │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 🛡️ DIAGRAM 4: Security & Knowledge Isolation (6-Layer Defense)

```
┌──────────────────────────────────────────────────────────────────────────┐
│                          USER REQUEST                                    │
│              "What's the commission structure?"                          │
│                     User Role: BUYER                                     │
└────────────────────────────────┬─────────────────────────────────────────┘
                                 │
                                 ▼
                    ┌────────────────────────────┐
                    │  LAYER 1: Role Token       │
                    │  • Verify session token    │
                    │  • Check role binding      │
                    │  • Validate expiration     │
                    │  ✓ Token valid for BUYER   │
                    └────────────┬───────────────┘
                                 │
                                 ▼
                    ┌────────────────────────────┐
                    │  LAYER 2: Permission Filter│
                    │  • Check role permissions  │
                    │  • BUYER can't access      │
                    │    commission data         │
                    │  ✗ BLOCKED                 │
                    └────────────┬───────────────┘
                                 │
                                 ▼
                    ┌────────────────────────────┐
                    │  LAYER 3: Prompt Guard     │
                    │  • Detect injection        │
                    │  • Check role-switching    │
                    │  • Sanitize input          │
                    │  ✓ Input safe              │
                    └────────────┬───────────────┘
                                 │
                                 ▼
                    ┌────────────────────────────┐
                    │  LAYER 4: KB Segmentation  │
                    │  • Query only KB_BUYER     │
                    │  • Block KB_PARTNER access │
                    │  ✓ Isolated query          │
                    └────────────┬───────────────┘
                                 │
                                 ▼
                    ┌────────────────────────────┐
                    │  LAYER 5: Response Validator│
                    │  • Check for leakage       │
                    │  • Detect restricted words │
                    │  • Verify boundaries       │
                    │  ✓ Response clean          │
                    └────────────┬───────────────┘
                                 │
                                 ▼
                    ┌────────────────────────────┐
                    │  LAYER 6: Audit Logger     │
                    │  • Log blocked attempt     │
                    │  • Track violation         │
                    │  • Alert if threshold      │
                    │  ✓ Logged                  │
                    └────────────┬───────────────┘
                                 │
                                 ▼
┌────────────────────────────────────────────────────────────────────────┐
│                    SAFE RESPONSE TO USER                               │
│  "I specialize in helping buyers. For partnership inquiries,          │
│   please contact partners@titanproperties.com"                        │
│                    ✓ NO DATA LEAKAGE                                  │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 🎨 DIAGRAM 5: Component Interaction 

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│  🔵 USER LAYER          Web, Mobile, WhatsApp, SMS, Voice              │
│                                    │                                    │
│                                    ▼                                    │
│  🟢 API LAYER           Authentication, Validation, Load Balancing     │
│                                    │                                    │
│                                    ▼                                    │
│  🟡 CLASSIFICATION      Lead Intake → Extract → Classify → Validate    │
│                                    │                                    │
│                                    ▼                                    │
│  🟠 STORAGE             PostgreSQL ◄─► Redis ◄─► Google Sheets        │
│                                    │                                    │
│                                    ▼                                    │
│  🔴 ROUTING             Resolve Role → Load Config → Select Chatbot    │
│                                    │                                    │
│                         ┌──────────┼──────────┐                        │
│                         ▼          ▼          ▼                        │
│  🟣 CHATBOTS       BUYER    CHANNEL_PARTNER    SITE_VISIT              │
│                         │          │          │                        │
│                         └──────────┼──────────┘                        │
│                                    ▼                                    │
│  🟤 KNOWLEDGE      KB_BUYER  KB_PARTNER  KB_SITEVISIT                  │
│                                    │                                    │
│                                    ▼                                    │
│  ⚫ MONITORING      Logging, Metrics, Alerts, Dashboard                │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘

Legend:
🔵 User Interaction    🟢 Gateway Services    🟡 Classification Engine
🟠 Data Storage        🔴 Routing Logic       🟣 Chatbot Services
🟤 Knowledge Bases     ⚫ Monitoring System
```

---

## 📋 DIAGRAM 6: Technology Stack Visualization

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        TECHNOLOGY STACK                                 │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  FRONTEND LAYER                                                         │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │  React.js  │  Vue.js  │  Mobile Apps  │  WhatsApp API           │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                                                                         │
│  API LAYER                                                              │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │  FastAPI  │  Flask  │  API Gateway  │  Load Balancer            │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                                                                         │
│  APPLICATION LAYER                                                      │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │  Python 3.7+  │  LangChain  │  GPT-4  │  Custom Logic           │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                                                                         │
│  DATA LAYER                                                             │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │  PostgreSQL  │  Redis  │  Pinecone  │  Google Sheets            │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                                                                         │
│  MONITORING LAYER                                                       │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │  ELK Stack  │  Prometheus  │  Grafana  │  PagerDuty             │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                                                                         │
│  INFRASTRUCTURE LAYER                                                   │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │  Docker  │  Kubernetes  │  AWS/Azure  │  CI/CD Pipeline         │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

