# LexiLink Core API

LexiLink is a lightweight, high-performance **Vector Data Search Microservice** engineered to parse, index, and query unstructured documents via semantic search.

## 🛠️ Tech Stack & Architecture
* **Core Engine:** FastAPI (Python 3.13)
* **Vector Store:** ChromaDB (Persistent local storage layer)
* **Containerization:** Docker (Hardened Debian-slim base image)

## 🚀 Key Engineering Features
1. **Isolated Data Pipelines:** Separate batch extraction script (`pipeline.py`) structures and chunks raw PDF data cleanly before indexing.
2. **Dynamic Security Patching:** Custom Docker build commands actively upgrade core system OS packages (`apt-get upgrade`) to mitigate open base-image vulnerabilities before application setup.
3. **Automated OpenAPI Specs:** Native Swagger UI implementation handles instant interactive interface debugging on port `8080`.
