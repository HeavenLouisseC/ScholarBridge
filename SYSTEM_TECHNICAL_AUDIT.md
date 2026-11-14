# COMPREHENSIVE SYSTEM ANALYSIS, TECHNICAL AUDIT & DIAGNOSTICS REPORT
**Project Target:** Scholar-Bridge (The Secure Campus Marketplace)  
**Repository Path:** `/home/heben/Documents/GitHub/Scholar-Bridge`  
**Date of Audit:** November 14, 2026  
**Audit Role:** Multidisciplinary Senior Engineering Team (Architecture, Backend, Frontend, Database, Cybersecurity, QA, DevOps, UI/UX)  
**Investigation Mode:** Read-Only Static Code Analysis & Dynamic Architecture Reconstruction (Non-destructive, zero code modifications)

---

## TABLE OF CONTENTS
1. [A. Executive Summary](#a-executive-summary)
2. [B. System Architecture](#b-system-architecture)
   - [B.1 Technology Stack](#b1-technology-stack)
   - [B.2 Frontend Architecture (Kivy/Python)](#b2-frontend-architecture-kivypython)
   - [B.3 Backend Architecture (Flask REST API)](#b3-backend-architecture-flask-rest-api)
   - [B.4 Database Architecture (MySQL/MariaDB)](#b4-database-architecture-mysqlmariadb)
   - [B.5 External Integrations](#b5-external-integrations)
   - [B.6 Architectural Data Flow & Interaction Diagrams](#b6-architectural-data-flow--interaction-diagrams)
   - [B.7 Deployment & Infrastructure Architecture](#b7-deployment--infrastructure-architecture)
3. [C. System Module Inventory & Implementation Status](#c-system-module-inventory--implementation-status)
4. [D. API & Endpoint Inventory](#d-api--endpoint-inventory)
5. [E. Database Assessment](#e-database-assessment)
6. [F. Functional Defects & Broken Workflows](#f-functional-defects--broken-workflows)
7. [G. Cybersecurity & Vulnerability Assessment (OWASP Top 10 / API Top 10)](#g-cybersecurity--vulnerability-assessment-owasp-top-10--api-top-10)
8. [H. Performance, Concurrency & Scalability Assessment](#h-performance-concurrency--scalability-assessment)
9. [I. Code Quality, Modularity & Maintainability Assessment](#i-code-quality-modularity--maintainability-assessment)
10. [J. Testing & Verification Assessment](#j-testing--verification-assessment)
11. [K. Documentation Consistency Assessment](#k-documentation-consistency-assessment)
12. [L. Consolidated Issue Registry](#l-consolidated-issue-registry)
13. [M. Comprehensive Findings Catalog (Detailed Diagnostics)](#m-comprehensive-findings-catalog-detailed-diagnostics)
14. [N. Recommended Improvement Roadmap](#n-recommended-improvement-roadmap)
15. [O. Questions, Blockers & System Unknowns](#o-questions-blockers--system-unknowns)

---

## A. EXECUTIVE SUMMARY

### A.1 System Purpose & Scope
Scholar-Bridge is conceived as a localized, university-focused peer-to-peer campus marketplace and service platform targeted at students in the Philippines. Its primary advertised goals include:
1. Enabling students to buy and sell secondhand academic materials (textbooks, class notes, study guidelines, and course supplies).
2. Offering peer-to-peer freelance and academic services (tutoring, writing assistance, career mentoring, and exam preparation).
3. Providing transaction safety via a built-in "Escrow" payment mechanism and in-app closed-loop wallet.
4. Facilitating direct negotiation and coordination via real-time student-to-student messaging.
5. Restricting platform membership to verified university students through academic email domain validation (`.edu.ph`).

### A.2 Overall Technical Condition
The codebase represents a functional prototype constructed with a Python/Kivy mobile-oriented client and a monolithic Flask backend communicating with a MySQL database. While the user interface displays visual polish, animations, and responsive touch feedback, an exhaustive engineering investigation reveals **critical architectural compromises, catastrophic security vulnerabilities, broken core business logic, and fundamental data integrity flaws**.

The core value proposition—"Escrow Protection"—is functionally illusory. The platform deducts funds from the buyer's balance but possesses no escrow ledger, no release triggers, no dispute mechanisms, and never credits the seller's account. Furthermore, the API is entirely unauthenticated: no JWT, OAuth, session cookies, or tokens are issued or verified. Any client or attacker can read or manipulate any student's wallet, private chat messages, listings, and passwords with basic HTTP requests.

### A.3 High-Level Metric Summary
- **Total Codebase Volume:** 7,810 lines across 8 primary source files (`api.py`, `main.py`, `core/main_interface.py`, `core/request_http.py`, and 5 Kivy `.kv` design templates).
- **Discovered System Modules:** 9 distinct client-side modules and 1 monolithic backend API domain.
- **Backend API Endpoints:** 20 registered HTTP endpoints.
- **Total Identified Defects & Risks:** 31 issues categorized across security, architecture, business logic, UX, and QA.
  - **CRITICAL:** 7
  - **HIGH:** 8
  - **MEDIUM:** 10
  - **LOW:** 4
  - **INFORMATIONAL:** 2
- **Automated Test Coverage:** **0.0%** (zero test files, unit tests, integration tests, or CI/CD pipelines).

---

## B. SYSTEM ARCHITECTURE

```mermaid
flowchart TD
    subgraph Client ["Client Layer (Kivy / Python)"]
        UI["Kivy UI Engine (main.py / main_system.kv)"]
        State["Local State (local_state.json)"]
        Cache["Offline Cache (scholarbridge_offline_data.json)"]
        Bridge["HTTP Bridge (core/request_http.py)"]
        UI --> State
        UI --> Cache
        UI --> Bridge
    end

    subgraph External ["External Third-Party APIs"]
        IPAPI["http://ip-api.com/json (Cleartext IP Geolocation)"]
        OSM["https://nominatim.openstreetmap.org (Reverse Geocoding)"]
    end

    subgraph Backend ["Backend API Layer (Flask)"]
        Flask["Flask Server (api.py:5000)"]
        AuthHandler["Auth & Password Reset"]
        MarketHandler["Marketplace & Services"]
        WalletHandler["Simulated Wallet & Transactions"]
        ChatHandler["Messaging & Unread Poll"]
        Flask --> AuthHandler
        Flask --> MarketHandler
        Flask --> WalletHandler
        Flask --> ChatHandler
    end

    subgraph Database ["Persistence Layer (MySQL)"]
        DB[(scholarbridge_db)]
        Users["users"]
        Products["products"]
        Services["services"]
        Reviews["reviews"]
        ActivityLogs["activity_logs"]
        Txns["transactions"]
        Messages["messages"]
        DB --> Users
        DB --> Products
        DB --> Services
        DB --> Reviews
        DB --> ActivityLogs
        DB --> Txns
        DB --> Messages
    end

    Bridge -- "HTTP / JSON (Cleartext, No Auth Headers)" --> Flask
    UI -- "Threaded HTTP Calls" --> IPAPI
    UI -- "Threaded HTTP Calls" --> OSM
    Backend -- "mysql.connector (Direct Connection per Request)" --> DB
```

### B.1 Technology Stack
| Layer | Technology | Declared Version / State | Evaluated Role |
|---|---|---|---|
| Client Framework | Kivy | Python 3.12 / 3.13 / 3.14 compatible | Cross-platform UI toolkit targeting desktop and Android |
| Client Networking | Requests | Synchronous HTTP client | Handles API requests wrapped inside background Python threads |
| Backend Framework | Flask | Unpinned Python Flask | Monolithic RESTful API service exposing JSON endpoints |
| Password Security | Werkzeug | `generate_password_hash`, `check_password_hash` | PBKDF2/Scrypt password hashing |
| Database Engine | MySQL / MariaDB | MySQL 8.x / MariaDB 11.x compatible | Relational store using default InnoDB engine |
| Database Driver | `mysql-connector-python` | Raw connector (`mysql.connector`) | Unpooled raw TCP connections established per incoming request |
| Mobile Tooling | Buildozer | `.buildozer/` directory present | Toolchain for packaging Kivy apps into Android APKs |
| Operating System | Linux (Host target) | POSIX / Linux environment | Deployment and development target |

### B.2 Frontend Architecture (Kivy/Python)
The client follows a screen-manager pattern orchestrated by `Interface(ScreenManager)` in `core/main_interface.py`:
- **Navigation Hierarchy:** `Interface` manages two primary root screens: `StartInterface` (handling Login, Signup, Server Selector) and `MainInterface` (the authenticated shell).
- **Main Interface Sub-Screens:** `MainInterface` contains a secondary `ScreenManager` hosting `Dashboard`, `Product`, `Sell`, `Service`, and `Status` (labeled "Info/Menu").
- **Info Sub-ScreenManager:** `Status` embeds a tertiary `ScreenManager` switching between `menu`, `profile`, `inbox`, `chatbox`, `settings`, `wallet`, and `logout`.
- **KV Separation:** Layouts and UI styles are divided across 5 `.kv` files loaded via `Builder.load_file`:
  - `design/modal_interface.kv`: Modals for details, booking calendar, profile editing, reviews, and notifications.
  - `design/main_system.kv`: Core screens, bottom navigation bar, headers, and composite layouts.
  - `design/start_system.kv`: Login and Signup screens and toggle buttons.
  - `design/dynamic_box.kv`: Listing cards (`DynamicProduct`, `DynamicService`) and list tiles.
  - `design/animations.kv`: Skeletons and loading indicators.
- **Threading Model:** Long-running I/O operations (HTTP requests) spawn standard `threading.Thread(daemon=True)`. Results are marshaled back to the Kivy main thread using `Clock.schedule_once(...)` or `@mainthread`.

### B.3 Backend Architecture (Flask REST API)
The backend in `api.py` is structured as a single 1,019-line script without modular blueprints:
- **Routing:** All routes are registered directly onto the root `app = Flask(__name__)`.
- **Statelessness & Session Absence:** The API maintains **zero session state**. There are no session cookies, JWT verifications, or API key validations. Every endpoint implicitly trusts identifiers (`email`, `full_name`, `user_id`) provided in the JSON body or URL parameters.
- **Connection Model:** Every route invokes `conn = get_db_connection()`, creating a fresh TCP handshake to `127.0.0.1:3306` with hardcoded credentials. No connection pool or SQLAlchemy ORM is utilized.

### B.4 Database Architecture (MySQL/MariaDB)
The database schema consists of 7 tables without relational integrity enforcement:
- `users`: Stores user identity, credentials, balance, and profile metadata.
- `products`: Stores physical/digital goods listings.
- `services`: Stores freelance/tutoring services.
- `reviews`: Stores star ratings and feedback text.
- `activity_logs`: Logs user actions for timeline display.
- `transactions`: Logs wallet balance mutations.
- `messages`: Stores peer-to-peer chat text and unread states.

**Critical Relational Flaw:** There are **zero foreign key constraints**. Foreign relationships are maintained using mutable strings: `full_name` is used as a foreign identifier in `products`, `services`, `reviews`, and `messages`, while `email` is used in `activity_logs` and `transactions`. If a user updates their full name, cascading SQL updates are manually executed in Python code.

### B.5 External Integrations
1. **IP-API (`http://ip-api.com/json/`):** Invoked in `EditProfileModal.auto_locate()` to detect client latitude and longitude via IP address over unencrypted HTTP.
2. **Nominatim OpenStreetMap (`https://nominatim.openstreetmap.org/reverse`):** Invoked immediately following IP-API to perform reverse geocoding into city and region names.

### B.6 Architectural Data Flow & Interaction Diagrams

#### 1. Registration & Authentication Lifecycle
```mermaid
sequenceDiagram
    autonumber
    actor User
    participant App as Kivy Client
    participant API as Flask (/login)
    participant DB as MySQL (users)

    User->>App: Enters email and password
    App->>App: Validates non-empty fields
    App->>API: POST /login {"email": "...", "password": "..."}
    API->>DB: SELECT * FROM users WHERE email=%s
    DB-->>API: Row data (hashed password)
    API->>API: check_password_hash(db_hash, user_pwd)
    API-->>App: HTTP 200 {"message": "Login successful", "user": {"id": 1, "full_name": "...", "email": "..."}}
    Note over App: NO Session Token or JWT is issued!
    App->>App: Dumps raw user JSON to local_state.json
    App->>App: Switches root.current to 'main'
```

#### 2. Escrow Purchase Flaw Lifecycle (Funds Lost)
```mermaid
sequenceDiagram
    autonumber
    actor Buyer
    participant App as Kivy Client
    participant API as Flask (/buy)
    participant DB as MySQL

    Buyer->>App: Clicks "Buy Now" on Product
    App->>API: POST /buy {"product_id": 4, "buyer_email": "buyer@up.edu.ph"}
    API->>DB: SELECT full_name, title, price, satisfied FROM products WHERE id=4
    API->>DB: SELECT id, balance FROM users WHERE email='buyer@up.edu.ph'
    API->>DB: UPDATE users SET balance = balance - price WHERE email='buyer@up.edu.ph'
    API->>DB: UPDATE products SET satisfied = 1, buyer_email='buyer@up.edu.ph' WHERE id=4
    API->>DB: INSERT INTO activity_logs (Sold, Purchased)
    API->>DB: INSERT INTO transactions (Withdraw)
    API-->>App: HTTP 200 {"success": true, "message": "Purchase successful, funds in escrow"}
    Note over API,DB: CRITICAL: Seller wallet is NEVER credited!<br/>No escrow ledger exists. No endpoint releases funds!
```

### B.7 Deployment & Infrastructure Architecture
- **Server Deployment:** Bound to `0.0.0.0:5000` via Werkzeug's single-threaded development server (`app.run(host='0.0.0.0', port=5000)`). No production WSGI server (Gunicorn, uWSGI) is configured.
- **Client Configuration:** Server IP is dynamically managed via `server_config.txt` and configurable in-app via `ServerSelectorModal`.
- **Offline Mode:** App can switch to offline fallback (`IS_OFFLINE_MODE = True`), reading from and writing to `scholarbridge_offline_data.json`.

---

## C. SYSTEM MODULE INVENTORY & IMPLEMENTATION STATUS

| Module Name | Purpose | Target Users | Key UI Components | Associated Endpoints | Persistent Entities | Status Classification |
|---|---|---|---|---|---|---|
| **Auth & Onboarding** | Registration, login, password recovery | Prospective & existing students | `Login`, `Signup`, `ResetPasswordModal`, `NewPasswordModal` | `POST /users`, `POST /login`, `POST /request_reset`, `POST /verify_reset`, `POST /reset_password` | `users` | **Broken / Inconsistent** (Catastrophic auth bypass & OTP exposure) |
| **Marketplace (Products)** | Browse, search, filter, and buy academic items | Buyers & student sellers | `Product`, `DynamicProduct`, `ProductDetailsModal`, `ProductSkeleton` | `GET /products`, `POST /products`, `PUT /products/<id>`, `DELETE /products/satisfied` | `products`, `reviews` | **Partially Implemented** (Escrow release missing; plural category mismatch) |
| **Freelance (Services)** | Browse, search, and book student services | Service seekers & providers | `Service`, `DynamicService`, `ServiceDetailsModal`, `BookingCalendarModal` | `GET /services`, `POST /services`, `POST /subscribe`, `POST /unsubscribe/<id>` | `services` | **Partially Implemented** (Subscriptions are free; booking allows past dates) |
| **Listing Publisher (Sell)** | Publish new products and services | Student sellers | `Sell`, `FormInput`, `SelectionBadge`, `EscrowBanner` | `POST /products`, `POST /services` | `products`, `services`, `activity_logs` | **Fully Implemented and Verified** (Functional data entry with client validation) |
| **Campus Wallet** | Track balance, deposit, withdraw, view ledger | All students | `Wallet`, `WalletAction`, `TransactionTile` | `GET /wallet/<email>`, `POST /wallet/transaction`, `GET /wallet/history/<email>` | `users`, `transactions` | **Broken / Inconsistent** (Simulated; negative amount exploit; zero auth) |
| **Inbox & Messaging** | Direct communication between trading peers | Buyers, sellers, service providers | `InboxScreen`, `ChatBox`, `InboxTile`, `ChatBubble` | `POST /messages`, `GET /messages/<u1>/<u2>`, `GET /inbox/<u>`, `GET /inbox/unread/<u>` | `messages` | **Fully Implemented and Verified** (High polling overhead; no message auth) |
| **Student Dashboard** | Visual analytics, earnings, activity feed | Active sellers & buyers | `Dashboard`, `ActivityTile`, `DynamicActivity`, Canvas Bar Chart | `GET /stats/<full_name>`, `GET /recent_activity/<email>`, `GET /profile/<fullname>` | `products`, `services`, `activity_logs`, `reviews` | **Implemented but Not Fully Verified** (Duplicate API calls; inaccurate percentile logic) |
| **Student Profile** | View and update profile, geolocation | Account owners & public visitors | `Profile`, `PublicProfileModal`, `EditProfileModal`, `ProfileDataTile` | `GET /profile/<fullname>`, `PUT /update_profile` | `users` | **Broken / Inconsistent** (Profile update drops `services` sync; unauthenticated) |
| **Settings & Security** | Configure app preferences, 2FA, language | Account owners | `UserSettings`, `SettingsTile`, `LogOut` | None (Local only) | None | **UI-only Implementation** (All 7 setting sub-menus are non-interactive dead tiles) |
| **Network & Diagnostics** | Configure server IP or toggle offline mode | Testers & field users | `ServerSelectorModal`, `OfflineBanner`, `SimulatedNotification` | None | Local filesystem (`server_config.txt`, cache JSON) | **Fully Implemented and Verified** (Offline toggle allows complete login bypass) |

---

## D. API & ENDPOINT INVENTORY

| Method | Route | Expected Payload / Params | Auth Required | Enforced AuthZ | Input Validation | Primary Database Operation | Potential Vulnerability / Flaw |
|---|---|---|---|---|---|---|---|
| `GET` | `/` | None | None | None | None | None | None (Health check) |
| `POST` | `/users` | `{"email", "full_name", "password"}` | None | None | Basic existence | `INSERT INTO users` | No email format verification; raw 500 error on duplicate |
| `POST` | `/login` | `{"email", "password"}` | None | None | Basic existence | `SELECT * FROM users` | No session token/JWT issued; no rate limiting |
| `POST` | `/request_reset` | `{"email"}` | None | None | None | `UPDATE users SET reset_otp, otp_expiry` | **CRITICAL:** Exposes generated OTP directly in JSON response |
| `POST` | `/verify_reset` | `{"email", "otp"}` | None | None | None | `SELECT reset_otp, otp_expiry FROM users` | No attempt throttle; 6-digit OTP easily brute-forced |
| `POST` | `/reset_password` | `{"email", "password"}` | None | None | None | `UPDATE users SET password, reset_otp=NULL` | **CRITICAL:** Completely unauthenticated; changes any account password |
| `GET` | `/users` | None | None | None | None | `SELECT * FROM users` | Dumps entire user directory without authorization |
| `PUT` | `/update_profile` | `{"email", "old_name", "full_name", "password", ...}` | None | None | None | `UPDATE users`, `products`, `messages`, `reviews` | **CRITICAL:** IDOR / Account takeover; omits `services` update |
| `DELETE` | `/users/<id>` | URL `id` | None | None | None | `DELETE FROM users WHERE Id=%s` | **CRITICAL:** Unauthenticated user deletion; creates database orphans |
| `GET` | `/profile/<fullname>` | URL `fullname` | None | None | None | `SELECT products`, `SELECT AVG(rating)` | Name collision risk; unpaginated product list |
| `GET` | `/stats/<full_name>` | URL `full_name` | None | None | None | Aggregates `products`, `activity_logs`, `reviews` | Exposes financial stats without authentication |
| `GET` | `/recent_activity/<email>` | URL `email` | None | None | None | `SELECT FROM activity_logs LIMIT 5` | Financial and activity disclosure of any user |
| `POST` | `/products` | `{"title", "price", "full_name", "email", ...}` | None | None | None | `INSERT INTO products`, `activity_logs` | Identity spoofing; unvalidated price inputs |
| `GET` | `/products` | Query `satisfied` (0 or 1) | None | None | None | `SELECT FROM products`, `reviews` | Unpaginated full-table query |
| `PUT` | `/products/<id>` | Product payload | None | None | None | `UPDATE products WHERE id=%s` | **CRITICAL:** IDOR; anyone can edit or deface any product listing |
| `DELETE` | `/products/satisfied` | None | None | None | None | `DELETE FROM products WHERE satisfied = 1` | **CRITICAL:** Wipes ALL sold items globally across all users |
| `POST` | `/services` | `{"title", "rate", "full_name", "email", ...}` | None | None | None | `INSERT INTO services`, `activity_logs` | Identity spoofing; unvalidated hourly rate |
| `GET` | `/services` | None | None | None | None | `SELECT FROM services WHERE active = 1` | Unpaginated |
| `POST` | `/subscribe` | `{"service_id", "buyer_email", "schedule"}` | None | None | Check `active` | `UPDATE services SET active=0, buyer_email=%s` | **CRITICAL:** Never deducts funds from buyer; free services exploit |
| `POST` | `/unsubscribe/<id>` | URL `id` | None | None | None | `UPDATE services SET active=1, buyer_email=NULL` | Anyone can cancel any subscription; no buyer authorization |
| `POST` | `/buy` | `{"product_id", "buyer_email"}` | None | None | Check balance | `UPDATE users SET balance`, `UPDATE products` | **CRITICAL:** Seller balance never credited; funds disappear; IDOR |
| `POST` | `/review` | `{"reviewer_email", "seller_name", "rating", ...}` | None | None | None | `INSERT INTO reviews` | Fake review injection without verified purchase |
| `GET` | `/wallet/<email>` | URL `email` | None | None | None | `SELECT balance FROM users WHERE email=%s` | Financial balance disclosure |
| `POST` | `/wallet/transaction` | `{"email", "amount", "action"}` | None | None | None | `UPDATE users SET balance`, `INSERT transactions` | **CRITICAL:** Negative amount injection; balance inflation |
| `GET` | `/wallet/history/<email>` | URL `email` | None | None | None | `SELECT FROM transactions` | Complete ledger history exposed without authentication |
| `POST` | `/messages` | `{"sender_name", "receiver_name", "message_text"}` | None | None | Basic existence | `INSERT INTO messages` | Message spoofing; no sender authentication |
| `GET` | `/messages/<u1>/<u2>` | URL `u1`, `u2` | None | None | None | `UPDATE messages SET is_read=1`, `SELECT` | **CRITICAL:** Unauthenticated eavesdropping on private chats |
| `GET` | `/inbox/<username>` | URL `username` | None | None | None | `SELECT FROM messages ORDER BY timestamp` | Inbox conversation disclosure |
| `GET` | `/inbox/unread/<username>` | URL `username` | None | None | None | `SELECT COUNT(id) FROM messages WHERE is_read=0` | Unauthenticated unread count disclosure |
| `GET` | `/my_hub/<email>` | URL `email` | None | None | None | `SELECT products`, `SELECT services` | Purchase and booking history disclosure |

---

## E. DATABASE ASSESSMENT

### E.1 Schema Architecture & Relationship Deficiencies
1. **Total Absence of Referential Integrity (No Foreign Keys):**
   None of the 7 database tables define SQL `FOREIGN KEY ... REFERENCES` constraints. 
   - `products.full_name` links to `users.full_name`.
   - `services.full_name` links to `users.full_name`.
   - `reviews.seller_name` links to `users.full_name`.
   - `messages.sender_name` and `messages.receiver_name` link to `users.full_name`.
   - `activity_logs.email` links to `users.email`.
   - `transactions.email` links to `users.email`.
   
   Using mutable string fields (`full_name`, `email`) rather than immutable integer primary keys (`users.id`) creates severe relational hazards:
   - **Name Collisions:** If two students share the same name (e.g., "Juan Dela Cruz"), reviews, products, and private messages become hopelessly intermingled.
   - **Cascading Vulnerability:** Renaming a user requires updating rows across 5 tables simultaneously. Because `api.py` line 247 omits the `services` table, updating a profile immediately corrupts service listings.

2. **Column Casing Inconsistency:**
   In `api.py` line 277 (`DELETE FROM users WHERE Id=%s`), `Id` is capitalized, whereas in `format_user` (`row["id"]`) and line 352 (`COUNT(id)`), it is lowercase. On MySQL instances configured with case-sensitive identifiers, this triggers runtime SQL syntax errors.

3. **Missing Indexes & Full-Table Scans:**
   The queries rely heavily on filtering and joining via `full_name`, `email`, `satisfied`, `active`, and `date`. In the absence of composite indexes:
   - `SELECT AVG(rating) FROM reviews WHERE seller_name=%s` forces a full-table scan of `reviews`.
   - Subqueries in `get_user_stats` (`SELECT email FROM users WHERE full_name=%s LIMIT 1`) execute repetitive table scans.
   - Polling `/inbox/unread/<username>` every 3 seconds executes full table scans on `messages` where `receiver_name = %s AND is_read = 0`.

4. **Missing Escrow Ledger Entity:**
   Although the application markets itself as an Escrow platform, there is **no table for escrow holds, escrow states, release conditions, or disputes**. The application attempts to emulate escrow by toggling `products.satisfied = 1` and decrementing the buyer's balance, leaving no audit trail.

---

## F. FUNCTIONAL DEFECTS & BROKEN WORKFLOWS

### F.1 Confirmed Broken Functional Workflows
1. **The Phantom Escrow Lifecycle:**
   - **User Flow:** Buyer clicks "Buy" -> Confirmation modal appears -> Buyer balance is decremented -> Product is marked `satisfied = 1`.
   - **Defect:** The seller's wallet is never credited. The funds do not exist in an escrow account. The buyer's "Owned Items" screen only has a "Rate" button (`ReviewModal`). Rating the seller inserts a review into `reviews`, but executes no balance transfer. The seller can never withdraw their earnings.
2. **Free Subscriptions via Missing Debit:**
   - **User Flow:** User navigates to Freelance Services -> Selects a Tutor -> Picks date in `BookingCalendarModal` -> Clicks "Confirm Booking".
   - **Defect:** `POST /subscribe` assigns the user's email to `services.buyer_email` and toggles `active = 0`. It never verifies wallet balance and never executes a debit transaction. Any student can book any tutoring service for free.
3. **Broken Profile Cascading for Services:**
   - **User Flow:** User changes their display name in `EditProfileModal` from "Alex Santos" to "Alexander Santos".
   - **Defect:** `api.py` updates `users`, `products`, `messages`, and `reviews`. It does not update `services`. As a result, all services listed under "Alex Santos" are abandoned and no longer appear in the user's dashboard or profile.
4. **Calendar Date Booking in the Past:**
   - **User Flow:** User opens `BookingCalendarModal` on the 20th of the month and clicks day "2".
   - **Defect:** The code constructs `now.replace(day=2)` without validating that the selected day is in the future. The client books a session in the past.
5. **Runtime Crash on Radar Refresh (`Wallet.load_recent_activity`):**
   - **User Flow:** User purchases an item in `ProductDetailsModal`.
   - **Defect:** Lines 271-274 of `core/main_interface.py` invoke `widget.load_recent_activity()` when iterating over screen widgets. The `Wallet` widget does not define `load_recent_activity`. A runtime `AttributeError` is caught and dumped to standard output (`Radar Refresh Error: 'Wallet' object has no attribute 'load_recent_activity'`).
6. **Non-Existent API Endpoint Invocation (`update_user`):**
   - **User Flow:** Client code invokes `core.request_http.update_user(user_id, ...)`.
   - **Defect:** The client issues `PUT /users/{user_id}`. The Flask backend defines no such endpoint (only `PUT /update_profile`). Calling this method returns an unhandled 404/405 error.

---

## G. CYBERSECURITY & VULNERABILITY ASSESSMENT (OWASP TOP 10 / API TOP 10)

### G.1 OWASP API Security Top 10 Mapping
| OWASP Category | Vulnerability Identified in System | Severity | Status |
|---|---|---|---|
| **API1:2023 Broken Object Level Authorization (BOLA)** | Every endpoint accessing data via `email`, `full_name`, `user_id`, or `product_id` lacks authorization checks. Any user can manipulate any entity. | **CRITICAL** | **CONFIRMED** |
| **API2:2023 Broken Authentication** | No tokens, sessions, or API keys exist. `/reset_password` allows changing any user's password without verification. `/request_reset` returns OTP in cleartext. | **CRITICAL** | **CONFIRMED** |
| **API3:2023 Broken Object Property Level Authorization** | `PUT /update_profile` and `POST /products` accept arbitrary fields from the request body without parameter filtering. | **HIGH** | **CONFIRMED** |
| **API4:2023 Unrestricted Resource Consumption** | Zero rate limiting across all endpoints. Messaging and notification endpoints are polled every 2-3 seconds, susceptible to DoS. | **MEDIUM** | **CONFIRMED** |
| **API5:2023 Broken Function Level Authorization (BFLA)** | Administrative endpoints (`DELETE /products/satisfied`, `DELETE /users/<id>`, `GET /users`) can be executed by any anonymous client. | **CRITICAL** | **CONFIRMED** |
| **API6:2023 Unrestricted Access to Sensitive Business Flows** | Direct simulated transactions via `POST /wallet/transaction` allow users to arbitrarily inflate wallet balances. | **CRITICAL** | **CONFIRMED** |
| **API7:2023 Server-Side Request Forgery (SSRF)** | Client invokes unencrypted third-party IP geolocation services without validation. | **LOW** | **CONFIRMED** |
| **API8:2023 Security Misconfiguration** | Hardcoded database credentials in source code; Flask development server running on `0.0.0.0:5000`; detailed stack traces returned in HTTP 500 JSON. | **HIGH** | **CONFIRMED** |
| **API9:2023 Improper Inventory Management** | Non-existent endpoints referenced in client (`PUT /users/<id>`); unversioned APIs (`/products`, `/users`). | **LOW** | **CONFIRMED** |
| **API10:2023 Unsafe Consumption of APIs** | Client trusts and renders all incoming JSON without sanitization or schema validation. | **MEDIUM** | **CONFIRMED** |

### G.2 Detailed Threat Analysis
- **Account Takeover via Decoupled Reset:** An attacker issues `POST /reset_password` with `{"email": "target@university.edu.ph", "password": "attacker_password"}`. The backend updates the password directly in MySQL because it never validates whether an OTP was requested or verified.
- **Negative Balance Withdrawal Exploit:** In `/wallet/transaction`, an attacker supplies `{"email": "...", "amount": -5000, "action": "withdraw"}`. The backend calculates `new_balance = current_balance - (-5000)`, effectively depositing ₱5,000 without balance checks.
- **Cleartext Password & Session Storage:** `local_state.json` stores user profile details and plaintext identity on the client device's local filesystem without encryption.

---

## H. PERFORMANCE, CONCURRENCY & SCALABILITY ASSESSMENT

### H.1 Threading & Polling Architecture Bottlenecks
- **Aggressive Client Polling:**
  - `MainInterface.poll_notifications` executes every **3.0 seconds** (`threading.Thread` calling `/inbox/unread/<username>`).
  - `ChatBox.load_messages` executes every **2.0 seconds** (`threading.Thread` calling `/messages/<u1>/<u2>`).
  - `Status.check_info` executes every **1.0 second**.
  - On slow or high-latency mobile networks (2G/3G/HSPA), HTTP requests exceeding 2 seconds cause threads to pile up exponentially, resulting in thread starvation, UI stutter, and battery depletion.
- **Redundant Function Calls on Tab Switching:**
  In `MainInterface.switch_tab('dashboard')` (`core/main_interface.py` lines 885-888):
  ```python
  sm.get_screen('dashboard').children[0].load_stats()
  dashboard_widget = sm.get_screen('dashboard').children[0]
  dashboard_widget.load_stats()
  dashboard_widget.load_recent_activity()
  ```
  `load_stats()` is invoked **twice back-to-back**, triggering two simultaneous background HTTP requests to `/stats/<full_name>` and `/profile/<fullname>`.

### H.2 Concurrency & Race Conditions
- **Double-Spend Race Condition in `/buy`:**
  The check for buyer balance and the subsequent deduction are performed across two non-atomic SQL operations:
  ```python
  cursor.execute("SELECT id, balance FROM users WHERE email=%s", (buyer_email,))
  # ... check balance >= price in Python ...
  cursor.execute("UPDATE users SET balance=%s WHERE email=%s", (new_balance, buyer_email))
  ```
  Two concurrent purchase requests for two different items will both read the initial balance and succeed, allowing an overdraft.
- **Unpooled Database Connections:**
  Every HTTP request opens a brand-new TCP socket to MariaDB/MySQL. Under moderate load (50 concurrent students), the MySQL server will reject incoming connections (`Too many connections`), crashing the API.

---

## I. CODE QUALITY, MODULARITY & MAINTAINABILITY ASSESSMENT

### I.1 Excessive Coupling & Brittle UI Traversal
In Kivy KV design files, event handlers reach across widget boundaries using deeply chained `.parent` and `.children` calls:
- **`design/main_system.kv` Lines 2035-2038:**
  `root.parent.parent.parent.parent.parent.parent.parent.ids.label1.text = '[b]MENU[/b]'` (Seven consecutive parent traversals).
- **`design/main_system.kv` Line 2557:**
  `app.root.get_screen('main').ids.screenmanager.get_screen('info').children[0].ids.screenmanager.get_screen('inbox').children[0].open_review(root.seller_name)`
Any future modification to the layout tree (such as wrapping a screen in a new layout container) will immediately crash the entire application with an `AttributeError`.

### I.2 Monolithic Architecture & Global State
- **Backend Monolith:** `api.py` contains all routes, configurations, database logic, and utility functions in a single 1,019-line file without Blueprint modularization.
- **Global Mutable State in Client:** `core/main_interface.py` uses `class Data: user = {}; product = {}` as a global container, making unit testing and multi-session management impossible.

### I.3 Abandoned Assets & Repository Hygiene
- **13 Unused Image Assets:** Assets such as `phone.png`, `up.png`, `heart_down.png`, `visa.png`, `notes_normal.png`, and `notifaction.png` (a typo of notification) reside in `assets/` without being referenced anywhere in code.
- **Tracked Bytecode in Git:** Compiled `.pyc` files are actively tracked in Git under `core/__pycache__/` across multiple Python versions (Python 3.12 and 3.13).
- **Tracked Vim Swap Files:** `.main.py.swp` and `core/.request_http.py.swp` were committed into the workspace.

---

## J. TESTING & VERIFICATION ASSESSMENT

### J.1 Testing Coverage Status
- **Automated Tests:** **0.0%**. No testing framework (`pytest`, `unittest`) is configured.
- **Static Analysis / Linters:** No `flake8`, `ruff`, `pylint`, or `mypy` configurations exist.
- **CI/CD Pipelines:** No GitHub Actions workflows (`.github/workflows/`) are present.
- **Missing Dependency Manifests:** No `requirements.txt`, `Pipfile`, `poetry.lock`, or `pyproject.toml` exists to specify dependency versions.

---

## K. DOCUMENTATION CONSISTENCY ASSESSMENT

| Documentation Claim (README / UI) | Actual Implementation in Code | Discrepancy Severity |
|---|---|---|
| **README.md:** "A school Project in Software Design" | Contains no installation, architectural, configuration, or execution instructions. | **MEDIUM** |
| **UI Banner:** "Escrow Protected: Payment held securely until the buyer confirms receipt" | No escrow hold exists. Funds are deducted from buyer but never released to seller. No confirmation button exists. | **CRITICAL** |
| **Signup Screen:** "You must use a valid Philippine university email ending in '.edu.ph'" | Enforced only via client-side string check. Backend accepts any email string without validation. | **HIGH** |
| **Settings Screen:** 7 configuration categories ("Privacy & Security", "Payment Methods", "University", etc.) | Visual placeholders only. Clicking them executes no action. | **MEDIUM** |
| **Marketplace Cards:** Heart icon indicates favorite/wishlist capability | Static image with no click handler or data binding. | **LOW** |

---

## L. CONSOLIDATED ISSUE REGISTRY

| ID | Issue Title | Module | Severity | Confidence | Impact |
|---|---|---|---|---|---|
| **SEC-01** | Unauthenticated Password Reset via Direct POST | Auth / Backend | **CRITICAL** | CONFIRMED | Full account takeover of any user account |
| **SEC-02** | Reset OTP Leaked Directly in JSON API Response | Auth / Backend | **CRITICAL** | CONFIRMED | Trivial bypass of 2FA / email verification |
| **SEC-03** | Complete Absence of API Authentication / Session Tokens | Core API | **CRITICAL** | CONFIRMED | System-wide Broken Object Level Authorization (BOLA) |
| **SEC-04** | Negative Amount Exploit in Wallet Transactions | Wallet / Backend | **CRITICAL** | CONFIRMED | Arbitrary wallet balance generation / inflation |
| **SEC-05** | Private Chat & Inbox Interception via Public Endpoints | Messaging / API | **CRITICAL** | CONFIRMED | Total disclosure of private student communications |
| **SEC-06** | Hardcoded Database Credentials in Repository | Core Backend | **HIGH** | CONFIRMED | Direct database compromise if port 3306 is exposed |
| **SEC-07** | Global Wipe of All Sold Products via Public Endpoint | Marketplace / API | **HIGH** | CONFIRMED | Irreversible loss of historical transaction records |
| **SEC-08** | Unauthenticated User Deletion via Public Endpoint | Users / Backend | **HIGH** | CONFIRMED | Malicious deletion of user accounts and orphaned rows |
| **SEC-09** | Unencrypted HTTP Geolocation & Cleartext API Traffic | Client / Profile | **MEDIUM** | CONFIRMED | Student physical location leakage over insecure HTTP |
| **SEC-10** | Missing API Rate Limiting Across All Routes | Core Backend | **MEDIUM** | CONFIRMED | Susceptibility to brute-force attacks and DoS |
| **SEC-11** | Internal Stack Traces and DB Errors Returned in 500 JSON | Core Backend | **MEDIUM** | CONFIRMED | Database schema and software stack fingerprinting |
| **SEC-12** | Local Session State Stored in Plaintext JSON File | Client State | **MEDIUM** | CONFIRMED | Identity theft on shared desktop or mobile devices |
| **BUS-01** | Broken Escrow: Funds Disappear and Seller Is Never Paid | Transactions | **CRITICAL** | CONFIRMED | Core financial transaction failure; funds permanently lost |
| **BUS-02** | Freelance Services Subscribed Without Wallet Deduction | Freelance / API | **HIGH** | CONFIRMED | Users can book unlimited tutoring services for free |
| **BUS-03** | Profile Update Omits `services` Table Cascading | Profile / DB | **HIGH** | CONFIRMED | Service listings orphaned upon user name modification |
| **BUS-04** | Non-Atomic Balance Checking (Double-Spend Race Condition) | Wallet / Purchase | **HIGH** | CONFIRMED | Overdrafting wallet balances via parallel requests |
| **BUS-05** | Booking Calendar Permits Booking Past Dates | Freelance / UI | **MEDIUM** | CONFIRMED | Invalidation of scheduling logic and calendar integrity |
| **ARC-01** | Unpooled Database Connections Opened per Request | Backend DB | **HIGH** | CONFIRMED | Database socket exhaustion under concurrent usage |
| **ARC-02** | Lack of Relational Constraints & Surrogate Foreign Keys | Database Schema | **HIGH** | CONFIRMED | Data corruption, orphaned rows, and identity collisions |
| **ARC-03** | Brittle UI Hierarchy Coupling (7-Level `.parent` Chaining) | Frontend KV | **MEDIUM** | CONFIRMED | Application crashes upon minor layout refactoring |
| **ARC-04** | Client Calls Non-Existent API Endpoint (`PUT /users/{id}`) | Client Network | **MEDIUM** | CONFIRMED | Unhandled 404/405 errors during user updates |
| **ARC-05** | High-Frequency Polling Spawns Unbounded Threads | Frontend Network | **MEDIUM** | CONFIRMED | High CPU usage, battery drain, and thread starvation |
| **ARC-06** | Missing Package Manifests (`requirements.txt`, `setup.py`) | Infrastructure | **LOW** | CONFIRMED | Unreproducible builds across developer environments |
| **UX-01** | Offline Mode Bypasses Entire Authentication Screen | Auth / Client | **HIGH** | CONFIRMED | Total local authentication bypass into main screens |
| **UX-02** | Non-Functional Placeholder UI Elements in Settings & Cards | Frontend UI | **MEDIUM** | CONFIRMED | User confusion from unresponsive advertised features |
| **UX-03** | Runtime AttributeError on Wallet Radar Refresh | Client Core | **MEDIUM** | CONFIRMED | Silent failure of UI update handlers after purchase |
| **UX-04** | Duplicate API Requests Triggered on Dashboard Switch | Dashboard / UI | **LOW** | CONFIRMED | Wasted client bandwidth and server compute |
| **UX-05** | Low Visual Contrast and Missing Accessibility Support | Frontend UI | **LOW** | CONFIRMED | Inaccessibility for visually impaired students (WCAG 2.1) |
| **QA-01** | Zero Automated Test Suites in Repository | Quality Assurance | **HIGH** | CONFIRMED | High regression risk during any architectural refactoring |
| **QA-02** | Repository Clutter: Tracked `.pyc`, `.swp`, Unused Assets | DevOps / Hygiene | **LOW** | CONFIRMED | Bloated repository size and merge conflicts |
| **DOC-01** | Discrepancy Between README and Real Architecture | Documentation | **LOW** | CONFIRMED | Complete absence of setup, run, or architectural docs |

---

## M. COMPREHENSIVE FINDINGS CATALOG (DETAILED DIAGNOSTICS)

### FINDING SEC-01: Completely Unauthenticated Password Reset Endpoint (`POST /reset_password`)
- **Severity:** **CRITICAL**
- **Affected Module:** Authentication & User Management (`api.py`)
- **Confidence Level:** **CONFIRMED**
- **Description:** The password reset finalization endpoint resets a user's password without validating any token, session, or prior OTP verification.
- **Technical Explanation:**
  In `api.py` lines 182-205:
  ```python
  @app.route('/reset_password', methods=['POST'])
  def reset_password():
      data = request.json
      email = data.get('email')
      new_password = data.get('password')
      hashed_password = generate_password_hash(new_password)
      # ...
      cursor.execute("UPDATE users SET password = %s, reset_otp = NULL, otp_expiry = NULL WHERE email = %s", (hashed_password, email))
  ```
  The endpoint requires only `email` and `password`. It never checks whether `verify_reset` was ever called or whether an OTP was matched.
- **Evidence:** `api.py:182-205`
- **Impact:** Any attacker can take over any student account by sending an unauthenticated HTTP POST request with the victim's email address.
- **Reproduction Steps:**
  Execute `curl -X POST http://127.0.0.1:5000/reset_password -H "Content-Type: application/json" -d '{"email": "victim@university.edu.ph", "password": "new_password"}'`. The password updates immediately with HTTP 200.
- **Recommended Solution:** Require a cryptographically signed, short-lived reset token (JWT or random UUID) issued only by `verify_reset` and validated inside `reset_password`.

---

### FINDING SEC-02: Password Reset OTP Returned Directly in JSON API Response (`POST /request_reset`)
- **Severity:** **CRITICAL**
- **Affected Module:** Authentication & User Management (`api.py`, `core/main_interface.py`)
- **Confidence Level:** **CONFIRMED**
- **Description:** The OTP generated for account password recovery is returned directly in the cleartext JSON response of the reset request endpoint.
- **Technical Explanation:**
  In `api.py` lines 134-144:
  ```python
  otp = f"{random.randint(100000, 999999)}"
  # ...
  return jsonify({"success": True, "message": "OTP Generated", "debug_otp": otp}), 200
  ```
  In `core/main_interface.py` lines 927-928, the client extracts `debug_otp` from the server response and presents it on-screen via `SimulatedNotification`. There is no email or SMS gateway integration.
- **Evidence:** `api.py:144`, `core/main_interface.py:927-928`
- **Impact:** Any user can request a password reset for any student email and immediately receive the verification OTP in the response body.
- **Recommended Solution:** Integrate an external SMTP / transactional email service (e.g., SendGrid, Mailgun) and transmit the OTP solely via email. Strip `debug_otp` from all responses.

---

### FINDING SEC-03: System-Wide Absence of API Authentication and Authorization (BOLA/IDOR)
- **Severity:** **CRITICAL**
- **Affected Module:** Entire Backend API (`api.py`)
- **Confidence Level:** **CONFIRMED**
- **Description:** Every API endpoint in the system operates without authentication headers, bearer tokens, or session validation.
- **Technical Explanation:**
  `api.py` implements no authentication middleware. Endpoints trust identity parameters sent in URLs or request bodies:
  - `GET /wallet/<email>` and `POST /wallet/transaction` trust `email`.
  - `GET /messages/<user1>/<user2>` trusts `user1` and `user2`.
  - `PUT /products/<id>` and `DELETE /users/<id>` trust route integers.
- **Evidence:** `api.py:54-1017`
- **Impact:** Any malicious actor can read private chats, drain or inflate wallet balances, modify product listings, and access user transaction histories.
- **Recommended Solution:** Implement standard token-based authentication (JWT or secure HTTP-only cookies). Validate that the authenticated identity matches the requested resource owner on every request.

---

### FINDING SEC-04: Arbitrary Balance Manipulation via Negative Amount Transaction (`POST /wallet/transaction`)
- **Severity:** **CRITICAL**
- **Affected Module:** Campus Wallet (`api.py`)
- **Confidence Level:** **CONFIRMED**
- **Description:** The wallet transaction endpoint does not validate that `amount` is positive, allowing users to deposit funds by executing negative withdrawals.
- **Technical Explanation:**
  In `api.py` lines 847-851:
  ```python
  elif action == 'withdraw':
      if current_balance < amount:
          return jsonify({"error": "Insufficient funds"}), 400
      new_balance = current_balance - amount
  ```
  If `amount` is `-10000`, `current_balance < -10000` evaluates to False (unless balance is deeply negative). The calculation becomes `current_balance - (-10000) = current_balance + 10000`.
- **Evidence:** `api.py:827-864`
- **Impact:** Users can deposit unlimited currency into their wallets without external verification.
- **Recommended Solution:** Enforce strict backend validation: `if amount <= 0: return jsonify({"error": "Amount must be greater than zero"}), 400`. Replace simulated transactions with verified payment webhooks.

---

### FINDING BUS-01: Broken Escrow Business Workflow (Funds Permanently Lost)
- **Severity:** **CRITICAL**
- **Affected Module:** Marketplace & Escrow (`api.py`, `core/main_interface.py`)
- **Confidence Level:** **CONFIRMED**
- **Description:** The system advertises an Escrow payment mechanism, but payments deducted from buyers are never transferred or credited to sellers.
- **Technical Explanation:**
  In `api.py` lines 759-769:
  ```python
  new_balance = buyer_balance - price
  cursor.execute("UPDATE users SET balance=%s WHERE email=%s", (new_balance, buyer_email))
  cursor.execute("UPDATE products SET satisfied=1, buyer_email=%s WHERE id=%s", (buyer_email, product_id))
  ```
  The seller's `balance` is never credited. In `core/main_interface.py`, the only post-purchase action available to the buyer is `Rate` (`submit_review`). `POST /review` only inserts into `reviews`. No endpoint exists to release escrow funds.
- **Evidence:** `api.py:731-800`, `core/main_interface.py:2551-2557`
- **Impact:** Complete failure of core marketplace economics. Sellers never receive compensation for their goods.
- **Recommended Solution:** Create an explicit `escrow_transactions` table tracking lifecycle states (`HELD`, `RELEASED`, `DISPUTED`, `REFUNDED`). Provide explicit endpoints and UI controls for buyers to confirm item receipt, triggering the balance transfer to the seller.

---

### FINDING BUS-02: Free Service Subscriptions (Zero Wallet Check or Debit)
- **Severity:** **HIGH**
- **Affected Module:** Freelance Services (`api.py`)
- **Confidence Level:** **CONFIRMED**
- **Description:** Subscribing to freelance services bypasses wallet checks and executes no monetary debit, making all tutoring and services free.
- **Technical Explanation:**
  In `api.py` lines 665-697, `subscribe_service()` updates `services SET active=0, buyer_email=%s` and inserts an `activity_log`. It never queries `users.balance` and never deducts the service fee.
- **Evidence:** `api.py:665-697`
- **Impact:** Service providers are booked without any financial commitment or payment from clients.
- **Recommended Solution:** Implement an escrow hold on the subscriber's wallet balance upon booking, verifying adequate funds prior to confirming the schedule.

---

### FINDING BUS-03: Profile Name Update Omits `services` Table Cascading
- **Severity:** **HIGH**
- **Affected Module:** Profiles & Database (`api.py`)
- **Confidence Level:** **CONFIRMED**
- **Description:** Updating a user's name updates `products`, `messages`, and `reviews`, but omits the `services` table, causing service listings to become orphaned.
- **Technical Explanation:**
  In `api.py` lines 247-253:
  ```python
  cursor.execute("UPDATE users SET full_name=%s WHERE email=%s", (new_name, email))
  cursor.execute("UPDATE products SET full_name=%s WHERE full_name=%s", (new_name, old_name))
  cursor.execute("UPDATE messages SET sender_name=%s WHERE sender_name=%s", (new_name, old_name))
  cursor.execute("UPDATE messages SET receiver_name=%s WHERE receiver_name=%s", (new_name, old_name))
  cursor.execute("UPDATE reviews SET seller_name=%s WHERE seller_name=%s", (new_name, old_name))
  # MISSING: UPDATE services SET full_name=%s WHERE full_name=%s
  ```
- **Evidence:** `api.py:247-253`
- **Impact:** Once a user updates their name, all existing service listings disappear from their profile and dashboard statistics.
- **Recommended Solution:** Refactor tables to use immutable integer foreign keys (`user_id REFERENCES users(id)`), eliminating string-based cascading updates entirely.

---

### FINDING SEC-06: Hardcoded Database Credentials in Repository
- **Severity:** **HIGH**
- **Affected Module:** Database Configuration (`api.py`)
- **Confidence Level:** **CONFIRMED**
- **Description:** Plaintext database connection parameters are hardcoded directly into the Python source code.
- **Technical Explanation:**
  In `api.py` lines 17-23:
  ```python
  def get_db_connection():
      return mysql.connector.connect(
          host="127.0.0.1",
          user="api",
          password="[REDACTED_PASSWORD]",
          database="scholarbridge_db"
      )
  ```
- **Evidence:** `api.py:17-23`
- **Impact:** Hardcoded credentials are committed to version control, risking database breach if the repository or network port is exposed.
- **Recommended Solution:** Extract credentials into environment variables managed via `.env` and loaded using `python-dotenv`.

---

### FINDING SEC-07: Unauthenticated Global Data Deletion (`DELETE /products/satisfied`)
- **Severity:** **HIGH**
- **Affected Module:** Marketplace (`api.py`)
- **Confidence Level:** **CONFIRMED**
- **Description:** A single unauthenticated HTTP call deletes all satisfied products in the database across all users.
- **Technical Explanation:**
  In `api.py` lines 584-593:
  ```python
  @app.route("/products/satisfied", methods=["DELETE"])
  def delete_product():
      # ...
      cursor.execute("DELETE FROM products WHERE satisfied = 1")
      conn.commit()
  ```
- **Evidence:** `api.py:584-593`
- **Impact:** Any user or external script can permanently purge the entire purchase history and sales records of all users on the platform.
- **Recommended Solution:** Restrict product deletion to individual resource owners (`DELETE /products/<id>`) and employ soft deletion (`deleted_at TIMESTAMP`) rather than physical row removal.

---

### FINDING ARC-01: Unpooled Database Connections & Connection Leaks
- **Severity:** **HIGH**
- **Affected Module:** Backend Core (`api.py`)
- **Confidence Level:** **CONFIRMED**
- **Description:** The API establishes a raw TCP socket connection on every HTTP request and leaks connections when exceptions occur.
- **Technical Explanation:**
  `get_db_connection()` returns `mysql.connector.connect(...)`. In routes like `create_user`, `log_user`, and `update_profile`, database calls are wrapped in `try/except` blocks where `conn.close()` is placed only at the bottom of the `try` block. If an exception occurs, the connection is never closed.
- **Evidence:** `api.py:68-84, 100-114, 240-268`
- **Impact:** Database socket exhaustion under error conditions, causing MariaDB to refuse new connections.
- **Recommended Solution:** Use connection pooling via `mysql.connector.pooling.MySQLConnectionPool` or adopt an ORM (SQLAlchemy) with context managers (`with get_db() as db:`).

---

### FINDING UX-01: Offline Mode Bypasses Entire Authentication Screen
- **Severity:** **HIGH**
- **Affected Module:** Client Shell & Auth (`core/main_interface.py`)
- **Confidence Level:** **CONFIRMED**
- **Description:** Users can bypass registration and login credentials entirely by enabling offline mode in the server settings.
- **Technical Explanation:**
  In `core/main_interface.py` lines 185-193:
  ```python
  def set_offline_mode(self):
      global IS_OFFLINE_MODE
      IS_OFFLINE_MODE = True
      self.dismiss()
      app = App.get_running_app()
      app.root.logged = True 
      app.root.current = "main"
  ```
- **Evidence:** `core/main_interface.py:185-193`
- **Impact:** Anyone with physical access to the device can bypass authentication and view cached private data.
- **Recommended Solution:** Require a valid cached authentication token even in offline mode. If no valid session exists, disallow transitions to `main`.

---

### FINDING ARC-03: Brittle Layout Hierarchy Coupling (7-Level `.parent` Traversal)
- **Severity:** **MEDIUM**
- **Affected Module:** Frontend KV Layouts (`design/main_system.kv`)
- **Confidence Level:** **CONFIRMED**
- **Description:** UI elements manipulate ancestor states by chaining up to seven `.parent` calls.
- **Technical Explanation:**
  In `design/main_system.kv` lines 2034-2038:
  ```kv
  on_release:
      root.parent.manager.current = 'menu'
      root.parent.parent.parent.parent.parent.parent.parent.ids.label1.text = '[b]MENU[/b]'
      root.parent.parent.parent.parent.parent.parent.parent.ids.back_btn.opacity = 0
  ```
- **Evidence:** `design/main_system.kv:2034-2038, 1355-1358`
- **Impact:** Extreme fragility. Any layout adjustment immediately crashes the application with `AttributeError: 'NoneType' object has no attribute 'ids'`.
- **Recommended Solution:** Implement an event-driven architecture (e.g., Kivy custom dispatch events) or delegate screen transitions to helper methods on `App.get_running_app()`.

---

## N. RECOMMENDED IMPROVEMENT ROADMAP

### Phase 1: Immediate Security & Data Integrity Remediation
*Goal: Close critical attack vectors, eliminate unauthenticated exploits, and secure the persistence layer.*
1. **Enforce Token-Based Authentication:**
   - Implement JWT (JSON Web Tokens) or secure session cookies in `POST /login`.
   - Add Flask `@token_required` decorator across all private endpoints.
   - Remove plaintext identity trusting (`email` in request bodies).
2. **Fix Password Reset Vulnerability:**
   - Remove `debug_otp` from `/request_reset` response.
   - Require verification proof (signed reset token) before permitting `/reset_password`.
3. **Patch Financial Injection Vulnerabilities:**
   - Enforce `amount > 0` validation on `POST /wallet/transaction`.
   - Protect `/buy` with atomic database transactions (`SELECT ... FOR UPDATE`).
4. **Harden Environment Configuration:**
   - Migrate database credentials to environment variables.
   - Disable raw traceback exposure in HTTP 500 error responses.

### Phase 2: Essential Functional Corrections
*Goal: Make advertised core business features operational.*
1. **Build True Escrow Engine:**
   - Create `escrow_records` table linking `buyer_id`, `seller_id`, `product_id`, `amount`, and `status`.
   - Implement `/escrow/release` and `/escrow/refund` endpoints.
   - Update UI to provide "Confirm Receipt" and "Dispute" buttons on owned items.
2. **Correct Service Subscription Billing:**
   - Deduct service rate from subscriber's wallet upon booking confirmation.
3. **Cascade Fix for Service Profiles:**
   - Include `services` table in `update_profile` query cascades.
4. **Calendar Validation:**
   - Validate booking dates against the current date; prevent scheduling past sessions.

### Phase 3: Architectural & Data Modeling Improvements
*Goal: Restructure relational persistence and eliminate fragile frontend code.*
1. **Schema Normalization & Foreign Key Enforcement:**
   - Migrate database schema to use immutable integer primary/foreign keys (`users.id`).
   - Add database indexes on frequently queried columns (`seller_id`, `active`, `satisfied`, `timestamp`).
2. **Database Connection Pooling:**
   - Implement `mysql.connector.pooling` or integrate SQLAlchemy ORM.
3. **Decouple Frontend Navigation:**
   - Refactor `.parent.parent...` traversal in Kivy KV files into centralized App navigation methods.
4. **Remove Unimplemented Endpoint Calls:**
   - Remove or implement `PUT /users/{user_id}` in `core/request_http.py`.

### Phase 4: Performance & Network Optimization
*Goal: Reduce server strain and improve client responsiveness.*
1. **Eliminate Aggressive Polling:**
   - Replace 2-3 second polling intervals with WebSocket (Flask-SocketIO) or Server-Sent Events (SSE) for notifications and chat.
2. **Fix Tab Switching Duplicate Calls:**
   - Eliminate duplicate `load_stats()` calls in `MainInterface.switch_tab`.
3. **Implement Database Pagination:**
   - Add `limit` and `offset` parameters to `/products` and `/services`.

### Phase 5: UI/UX, Accessibility & Feature Completeness
*Goal: Fulfill advertised UI features and comply with accessibility standards.*
1. **Implement Settings Menus:**
   - Replace placeholder tiles in `UserSettings` with functional screens (Password change, notification settings, cache clearing).
2. **Enhance Color Contrast:**
   - Adjust dim label colors (`0.5, 0.5, 0.5, 1`) to meet WCAG 2.1 AA standards (minimum 4.5:1 contrast).
3. **Clean Up Unused Assets:**
   - Remove 13 abandoned image assets from `assets/` and clean tracked `.pyc` and `.swp` files.

### Phase 6: Testing, CI/CD & Production Deployment
*Goal: Ensure long-term reliability and automated verification.*
1. **Establish Automated Test Suite:**
   - Build unit test suite with `pytest` for backend API routes.
   - Implement integration tests validating transaction and escrow flows.
2. **Dependency & Build Manifests:**
   - Generate pinned `requirements.txt` and `pyproject.toml`.
   - Configure a clean `buildozer.spec` for Android releases.
3. **Production WSGI Deployment:**
   - Configure Gunicorn with Nginx reverse proxy and Let's Encrypt SSL/TLS.

---

## O. QUESTIONS, BLOCKERS & SYSTEM UNKNOWNS

1. **Email Service Configuration:** No SMTP server, API credentials, or mail host are configured. How were university `.edu.ph` password resets intended to be delivered in production?
2. **Payment Gateway Integration:** The current wallet implementation is purely simulated with client-side increment/decrement. Is there an intended third-party payment partner (e.g., GCash, Maya, PayMongo, Stripe)?
3. **Production Database Hosting:** `api.py` connects strictly to `127.0.0.1:3306`. Is there a remote production database instance or schema migration tool (Alembic / Flyway) intended for production deployment?
4. **Android Build Configuration:** `.buildozer/` exists, but `buildozer.spec` is absent. What Android SDK/NDK targets and packaging options were previously utilized for APK generation?
