# MCMC Compliance Case Automation - Test Plan

## 1. Overview
This document outlines the test strategy and plan for the MCMC Compliance Case Automation system. The goal is to ensure reliability in email ingestion, accuracy in AI-driven analysis, and a seamless user experience for managing compliance cases.

## 2. Test Strategy

### 2.1 Testing Levels
- **Unit Testing**: Testing individual functions and components (e.g., email parsers, utility functions).
- **Integration Testing**: Testing API endpoints and their interaction with the database and AI service.
- **End-to-End (E2E) Testing**: Testing the complete workflow from email receipt to dashboard update.
- **Manual QA**: Exploratory testing of the frontend dashboard and verification of AI analysis accuracy.

### 2.2 Environments
- **Local**: Developer machines using Docker Compose.
- **CI/CD**: Automated test suites running on every PR.
- **Staging**: Production-like environment for final verification.

---

## 3. Test Areas & Scenarios

### 3.1 Email Ingestion Edge Cases
| Scenario | Expected Behavior |
| :--- | :--- |
| **Malformed Emails** | System should log an error but not crash; move email to a 'failed' queue or folder. |
| **Missing Attachments** | Case created with metadata indicating no attachments were found. |
| **Encrypted PDFs** | System identifies the attachment is encrypted and flags it for manual review. |
| **Large Attachments** | Graceful handling of files > 25MB (e.g., skip or store link without full processing). |
| **Unicode Subjects** | Subjects with emojis or non-ASCII characters (Arabic, Chinese, etc.) are correctly stored and displayed. |
| **HTML-only Emails** | Parser correctly extracts text content from HTML body without tags. |
| **Empty Body** | System relies on subject and attachments for classification. |

### 3.2 AI Analysis Accuracy
- **Test Fixtures**: A set of 50+ anonymized MCMC emails covering all case types (WBAS Audit, NC, CD).
- **Validation Metrics**:
    - **Precision/Recall**: Accuracy of case type classification.
    - **Entity Extraction**: Correctness of dates, case numbers, and licensee names.
- **Confidence Threshold**:
    - If `confidence_score < 0.7`, the case must be flagged as "Pending Review" in the UI.
    - Compare AI output against a "Gold Standard" dataset created by human experts.

### 3.3 API Integration Tests (FastAPI)
- **Authentication**: Verify that protected endpoints require valid tokens.
- **Case Management**:
    - `GET /cases`: Verify pagination and filtering (status, priority, date range).
    - `POST /cases`: Verify validation logic for new case creation.
    - `PATCH /cases/{id}`: Verify status transitions (e.g., can't move from 'Closed' back to 'New').
- **Error Handling**:
    - `404 Not Found` for invalid IDs.
    - `422 Unprocessable Entity` for malformed JSON bodies.
    - `500 Internal Server Error` should return a clean JSON error response, not a stack trace.

### 3.4 Frontend Component Tests (React)
- **Rendering States**:
    - **Loading**: Spinner shown while fetching data.
    - **Error**: User-friendly error message when API fails.
    - **Empty**: "No cases found" message when filters return no results.
- **Interactions**:
    - **Filters**: Changing a filter updates the list immediately.
    - **Forms**: Status update button triggers a confirmation or immediate feedback.
    - **Search**: Real-time or debounced search by case number/subject.

### 3.5 End-to-End Workflow Tests
1. **Trigger**: Mock an incoming email via the ingestion service.
2. **Process**: Verify `emails`, `attachments`, and `case_metadata` tables are populated.
3. **Analyze**: Verify the `cases` table has a new record with AI-extracted priority/type.
4. **Display**: Open the Frontend Dashboard and verify the new case appears at the top.
5. **Action**: Manually update the case status to 'Resolved' and verify the `audit_logs` table reflects this.

---

## 4. Performance & Reliability

- **Email Volume**: Test with a burst of 100 emails arriving within 1 minute.
- **Polling Frequency**: Ensure the ingestion service doesn't overload the IMAP server or hit API rate limits.
- **Attachment Storage**: Verify S3/Object Storage uploads are resilient to intermittent network failures (retries).

---

## 5. Regression Strategy
- **Automated Suite**: Run on every commit.
- **Critical Path Testing**: Before any release, verify the "Email to Case" flow manually.
- **Bug Fixes**: Every bug report must be accompanied by a failing test case that is later fixed.

---

## 6. Tools
- **Backend**: `pytest`, `httpx` (for API testing).
- **Frontend**: `Vitest`, `React Testing Library`.
- **E2E**: `Playwright` or `Cypress`.
- **Mocking**: `respx` for mocking AI service responses.
