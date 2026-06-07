# MCMC Compliance Case Automation System Architecture

## Overview
A system to automate the ingestion, analysis, and management of compliance-related communications from MCMC.

## System Components

### 1. Ingestion Layer
- **Email Ingestion Service**: Polls IMAP or listens for webhooks to capture incoming compliance emails.
- **Website Monitor**: (Future scope) Periodic scraping/monitoring of official portals for new notices.

### 2. Processing Layer (AI Analysis Engine)
- **Email Parser**: Extracts text and attachments from raw emails.
- **AI Classifier/Extractor**: Uses LLMs to:
    - Classify case type (e.g., WBAS Audit, Non-Compliance (NC), Compound (CD)).
    - Determine priority and deadlines.
    - Extract entities (licensees, dates, specific regulation references).

### 3. Backend API (The "Brain")
- **Framework**: FastAPI (Python).
- **Responsibilities**:
    - Manage the lifecycle of a "Case".
    - Store raw emails and their associations.
    - Serve data to the frontend dashboard.
    - Orchestrate the AI analysis pipeline.
    - Handle distribution logic (who needs to see which case).

### 4. Storage Layer
- **Database**: PostgreSQL. Stores structured case data, extracted metadata, and system configuration.
- **Object Storage**: S3-compatible storage for raw email attachments and PDF documents.

### 5. Frontend Dashboard
- **Framework**: React + TypeScript + Vite.
- **Styling**: Tailwind CSS.
- **Key Features**:
    - Case list with filtering and search.
    - Detailed case view showing AI-extracted data alongside raw source.
    - Status management (Accept, Dispute, Remediated, Closed).
    - Audit trail of changes.

### 6. Notification & Distribution
- **Service**: Integrated within the backend or as a worker.
- **Channels**: Email alerts, Slack integration for high-priority items.

## Data Flow
1. **Receive**: `Email` is received -> `Ingestion Service` stores raw content in DB.
2. **Analyze**: `Backend` triggers `AI Engine` -> `AI Engine` returns structured metadata.
3. **Persist**: `Backend` creates/updates a `Case` record linked to the `Email`.
4. **Notify**: `Backend` triggers notifications based on extracted priority/deadlines.
5. **Action**: `User` reviews via `Frontend Dashboard` and updates case status.

## Tech Stack Decisions
- **Backend**: Python (FastAPI). Fast development, excellent AI library support, type safety with Pydantic.
- **Frontend**: React + TypeScript. Industry standard, component-based, type-safe.
- **Database**: PostgreSQL. Robust, handles relational data well, supports JSONB for semi-structured AI outputs.
- **Task Queue**: Celery with Redis (for long-running AI extraction tasks).
- **Infrastructure**: Containerized using Docker.

## Shared Directory Structure (Proposed)
- `/backend`: FastAPI application code.
- `/frontend`: React application code.
- `/docs`: Architecture and API documentation.
