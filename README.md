# Azure Deployment - Krish Course

A compliance audit workflow system that leverages AI and Azure services to conduct comprehensive audits. This project uses FastAPI, LangChain, OpenAI, and Azure integration for intelligent compliance analysis.

You have to create the following services in Azure

1. Storage Account
2. Azure AI Search
3. Azure Open AI
4. Azure AI Video Indexer

Once the above services are created 
1. Provide the Storage Blob Contributor role ( from Storage account ) to Azure Video Indexer service.

![alt text](image-1.png)

2. Also from Azure AI Video Indexer resource ,provide the "Video Indexer Account Contributor" to the user id or the service principal who will be running the job

![alt text](image.png)

---

Now lets talk about the .env file content.

1. AZURE_STORAGE_CONNECTION_STRING

![alt text](image-2.png)


2. Azure Open AI key:

![alt text](image-3.png)

3. Azure AI Search
  a. AZURE_SEARCH_ENDPOINT

  ![alt text](image-4.png)

  b.AZURE_SEARCH_API_KEY

  ![alt text](image-5.png)

  c. AZURE_SEARCH_INDEX_NAME  ---> You can put any name

4. Azure Video Indexer
   a. AZURE_VI_NAME
   b. Account Id
   c. Subscription


![alt text](image-7.png)


5. APPLICATIONINSIGHTS_CONNECTION_STRING

![alt text](image-8.png)




   
## Project Structure

```
Azure_deployment_Krish_Course/
│
├── main.py                    # Main entry point - starts the compliance audit workflow
├── pyproject.toml             # Project dependencies and configuration
├── README.md                  # This file
│
└── backend/                   # Backend application code
    ├── data/                  # Data storage directory for documents and processed files
    │
    ├── scripts/               # Utility scripts for one-off operations
    │   └── index_documents.py # Script to index documents for search/retrieval
    │
    ├── src/                   # Source code (main application logic)
    │   ├── api/               # API server and telemetry
    │   │   ├── server.py      # FastAPI server - handles HTTP requests and responses
    │   │   ├── telemetry.py   # Azure monitoring and telemetry integration
    │   │   └── __pycache__/   # Python bytecode cache
    │   │
    │   ├── graph/             # Workflow graph - core AI logic (using LangGraph)
    │   │   ├── __init__.py    # Package initialization
    │   │   ├── state.py       # State management and data structures
    │   │   ├── nodes.py       # Individual workflow nodes (processing steps)
    │   │   ├── workflow.py    # Main workflow composition and orchestration
    │   │   └── __pycache__/   # Python bytecode cache
    │   │
    │   ├── services/          # Business logic and external integrations
    │   │   ├── __init__.py    # Package initialization
    │   │   ├── video_indexer.py # Azure Video Indexer integration
    │   │   └── __pycache__/   # Python bytecode cache
    │   │
    │   └── __pycache__/       # Python bytecode cache
    │
    └── tests/                 # Test suite
        └── test.py            # Unit and integration tests
```

---

## Directory Descriptions

### Root Level

- **main.py** - Entry point for the application. Sets up environment variables, initializes the workflow, and orchestrates the compliance audit process.

- **pyproject.toml** - Project configuration file specifying Python version (>=3.12), dependencies (FastAPI, LangChain, OpenAI, Azure SDKs), and project metadata.

### Backend/

Main application folder containing all backend logic.

#### backend/data/

Storage directory for:
- Raw documents to be analyzed
- Indexed documents for quick retrieval
- Processed/output files from the workflow

#### backend/scripts/

Standalone utility scripts for administrative tasks:
- **index_documents.py** - Script to automatically index and process documents for the compliance system

You have to run this script first to vectorize the pdf documents.....

#### backend/src/

Core application source code.

##### backend/src/api/

FastAPI REST API server and monitoring:
- **server.py** - FastAPI application, endpoints for triggering audits, retrieving results, health checks
- **telemetry.py** - Azure Monitor integration for logging, tracing, and performance monitoring

##### backend/src/graph/

LangGraph-based workflow orchestration (the "brain" of the compliance system):
- **state.py** - Data model/state structure that flows through the workflow
- **nodes.py** - Individual processing nodes (steps) in the workflow graph
- **workflow.py** - Graph composition that chains nodes together into a complete workflow

##### backend/src/services/

Business logic and third-party integrations:
- **video_indexer.py** - Integration with Azure Video Indexer service for video analysis and indexing

#### backend/tests/

Testing suite:
- **test.py** - Unit and integration tests for the application

---

## Key Technologies

- **FastAPI** - Modern web framework for building APIs
- **LangChain & LangGraph** - Framework for building AI-powered workflows
- **OpenAI** - Language model integration for AI analysis
- **Azure Services** - Cloud infrastructure (identity, search, video indexing, monitoring)
- **Python 3.12+** - Programming language

---

## Getting Started

1. Install dependencies:
   ```bash
   pip install -e .
   ```

2. Set up environment variables in a `.env` file with your Azure and OpenAI credentials

3. Run the main application:
   ```bash
   python main.py
   ```

4. Or start the API server:
   ```bash
   uvicorn backend.src.api.server:app --reload
   ```

---

## Project Purpose

This project implements a brand/compliance guardian system that uses AI to:
- Analyze documents and multimedia content
- Conduct compliance audits
- Generate comprehensive reports
- Integrate with Azure services for scalability and monitoring
