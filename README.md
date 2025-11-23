# The Aegis Agent 🛡️
**GDPR Compliance Orchestrator built with IBM watsonx Orchestrate**

## 💡 The Problem
Companies face massive fines for mishandling "Right to be Forgotten" requests. Deleting data manually is slow, prone to error, and destroys business analytics (e.g., "We can't calculate average salary if we delete the record").

## 🤖 The Solution
The Aegis Agent is an AI compliance orchestrator that allows HR staff to anonymize employees via natural language. It uses a **Smart Scrubbing Algorithm** to:
1.  **Identify PII:** Detects Name, Email, NID, and Address.
2.  **Redact Sensitivity:** Replaces identity fields with "REDACTED".
3.  **Preserve Utility:** Converts raw salary (e.g., `$165,000`) into a statistical range (`$160k - $170k`) so analytics remain valid without exposing identity.
4.  **Orchestrate Across Systems:** Simultaneously scrubs data from a modern Enterprise Dashboard (JSON) and a legacy database (CSV).

## ⚙️ Architecture
* **Frontend:** IBM watsonx Orchestrate Agent (Chat Interface)
* **Backend:** Custom Python API (FastAPI) hosted locally via Ngrok.
* **Integration:** OpenAPI Specification (`openapi.json`).
* **Safety:** Implements a "Human-in-the-Loop" governance protocol.

## 🚀 How to Run
1.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
2.  **Generate Data:**
    ```bash
    python generate_data.py
    ```
3.  **Start the API Server:**
    ```bash
    uvicorn main:app --reload
    ```
4.  **Expose via Ngrok:**
    ```bash
    ngrok http 8000
    ```
5.  **Import to Watsonx:** Upload the `openapi.json` file (updated with your Ngrok URL) into the IBM watsonx Agent Builder.
