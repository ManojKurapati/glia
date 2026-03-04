# GLIA (Legal Intelligence Agent)

GLIA is an autonomous legal AI agent designed to review multi-jurisdictional contracts, extract key entities, calendar deadlines, and enforce "Company Playbook" standards via IRAC (Issue, Rule, Application, Conclusion) methodology. 

This repository contains an open-source, locally-hostable implementation utilizing state-of-the-art tools for data sovereignty:
- **Primary Reasoning Model:** LLaMA 3
- **Regional Processing Model:** Jais UAE 
- **Embeddings & Vector DB:** BAAI embeddings via ChromaDB
- **PII Redaction:** Microsoft Presidio & spaCy
- **Identity & RBAC:** Keycloak
- **Backend API:** FastAPI (Python)
- **Frontend Dashboard:** React, Vite & Vanilla CSS

## Repository Structure
```
legal_agent/
├── deploy/                # Dockerfiles and orchestration configs
│   └── docker-compose.yml # Main deployment stack
├── frontend/              # React SPA Dashboard 
├── src/                   # Python Backend logic
│   ├── agent/             # Multi-model routing and metrics
│   ├── guardrails/        # Risk detection and policy enforcers
│   ├── infrastructure/    # Auth and Enterprise IT Connectors
│   ├── processing/        # PII redaction and RAG lookup
│   └── skills/            # Agentic logic (Extract, Redline)
└── tests/                 # Unit testing framework
```

---

## How to Run Locally 

This project requires **Docker** and **Node.js**.

### Step 1: Start the Backend Infrastructure
The backend stack (Agent API, Vector Database, Identity Provider, and the optional vLLM Model Servers) is completely containerized.

1. Navigate to the `deploy/` directory:
   ```bash
   cd deploy
   ```
2. Build and run the containers using Docker Compose. The `-d` flag will run it in the background:
   ```bash
   docker-compose up --build -d
   ```
   *(Note: The `docker-compose.yml` is configured to download LLaMA 3 and Jais models. It currently has GPU requirements disabled for standard CPU environments. To connect it to physical GPUs, modify the `deploy` properties inside `docker-compose.yml`.)*

3. **Verify the backend:** The FastAPI server will be running on port `8080`.
   - Access OpenAPI docs at: `http://localhost:8080/docs`

### Step 2: Start the Frontend Dashboard
The React dashboard provides a premium UI to simulate legal contract review.

1. Open a new terminal window and navigate to the `frontend/` directory:
   ```bash
   cd frontend
   ```
2. Install the necessary dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```
4. **Access the Dashboard:** Open your browser and navigate to the URL provided in the terminal (usually `http://localhost:5173` or `http://localhost:3000`).

---

## API Usage Example

If you wish to test the system programmatically without the UI, you can send HTTP POST requests directly to the agent.

**IRAC Clause Review:**
```bash
curl -X POST http://localhost:8080/review_clause \
     -H "Content-Type: application/json" \
     -d '{
           "clause_text": "The provider accepts unlimited liability.", 
           "context": "MSA Agreement"
         }'
```

**Entity Extraction:**
```bash
curl -X POST http://localhost:8080/extract_entities \
     -H "Content-Type: application/json" \
     -d '{
           "document_text": "This agreement is between LexVanguard and Globex Corp, governed by the laws of New York."
         }'
```
