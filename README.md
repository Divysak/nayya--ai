# Nayya AI — starter MVP

India-focused legal intelligence platform. Tagline: **Making Justice Understandable, Accessible and Actionable.**

## Included in this first build
- React + TypeScript dashboard with assistant, legal search, document library, Case Decoder and Case Similarity sections.
- FastAPI backend with health, upload, document listing, search, ask, decode and similarity endpoints.
- PDF/TXT/MD/HTML text extraction and chunking.
- PostgreSQL persistence with a pgvector-ready database image.
- Grounded answer behavior: when no indexed material is found, the system says so instead of inventing citations.

## Run locally
Requirements: Docker Desktop with Compose.

```bash
docker compose up --build
```

- Frontend: http://localhost:5173
- API: http://localhost:8000
- API docs: http://localhost:8000/docs

## Important current limitations
This is a runnable foundation, not a production-ready legal product. Search currently uses a transparent keyword baseline, not embeddings or hybrid semantic retrieval. The answer endpoint returns retrieved evidence and limitations; it does not yet use an LLM to generate legal conclusions. Case Decoder and case similarity are scaffolded, not complete. The database currently stores uploaded documents only; ingestion from official government repositories, deduplication, version tracking, document provenance verification and legal editorial review remain to be implemented.

Never ingest or rely on unverified scraped material as authoritative law. Before production, add source allowlists, provenance metadata, amendment/effective-date tracking, citation validation, human review, authentication, authorization, audit logs, malware scanning, rate limits, encryption, backups, monitoring and security testing. Do not expose personal or confidential case documents without appropriate consent and safeguards.

## Suggested next engineering milestones
1. Official-source ingestion pipeline and legal-document metadata model.
2. Embeddings + pgvector, hybrid BM25/vector retrieval and reranking.
3. LLM provider adapter with strict source-grounding and citation verification.
4. Structured Case Decoder and precedent similarity with legal issue/fact weighting.
5. Authentication, user workspaces, multilingual UX and Gnani voice integration.
6. Evaluation dataset, lawyer review workflow and deployment hardening.


## VS Code on Windows (local)

1. Install **VS Code**, **Docker Desktop**, and the VS Code **Python** and **ESLint** extensions.
2. Extract this folder and open the `nayya-ai` folder in VS Code (`File → Open Folder`).
3. Start Docker Desktop and wait until it says the engine is running.
4. Open VS Code Terminal → New Terminal, then run:

   ```powershell
   docker compose up --build
   ```

5. Open:
   - Frontend: http://localhost:5173
   - API: http://localhost:8000
   - API docs: http://localhost:8000/docs

Stop the app with `Ctrl+C`, then run `docker compose down`. To also erase the local database volume, run `docker compose down -v` (this permanently deletes its stored data).

## Deploy to Render

1. Push the complete `nayya-ai` folder (including `render.yaml`) to a GitHub repository.
2. In Render, choose **New → Blueprint**, connect that repository, and select the repository containing `render.yaml`.
3. Review and apply the Blueprint. It creates the API, static frontend, and PostgreSQL database.
4. Wait for both services to finish deploying. Open the frontend's `onrender.com` URL.
5. The frontend gets the backend URL from Render automatically. The API health endpoint is `/api/v1/health`; API docs are at `/docs`.

The Blueprint uses Render's `basic-256mb` PostgreSQL plan and a Starter web service; these are paid resources. Check current Render pricing before applying. The local Docker setup remains free apart from your computer's resources.

## Notes

- `MODEL_PROVIDER=mock` is intentional in this starter; no LLM provider is configured yet.
- The API currently allows cross-origin requests from any origin so the Render static frontend can call it. Restrict this to your deployed frontend domain before production.
- Case Decoder and true semantic case similarity are scaffolded, not complete. The current search baseline is keyword-based.
