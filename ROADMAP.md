# Roadmap Belajar AI Engineer

Disalin dari `Roadmap_Belajar_AI_Engineer.xlsx` (sheet Panduan, Roadmap, Rencana 24 Minggu).
Update kolom **Status** di tabel 24 minggu setiap kali selesai belajar.

## Panduan

- **Target:** transisi dari Software Engineer ke Applied AI / LLM Engineer.
- **Estimasi:** 24 minggu (sekitar 6 bulan), dengan komitmen 10-15 jam per minggu.
- **Prinsip belajar:** utamakan praktik. Setiap topik sebaiknya menghasilkan kode, eksperimen, atau deliverable yang bisa dimasukkan ke GitHub.
- **Prioritas:** Python/backend -> ML dasar -> LLM -> RAG -> Agents -> Production -> Portfolio.
- **Catatan:** durasi adalah estimasi. Sesuaikan dengan pengalaman, kecepatan belajar, dan waktu yang tersedia.

## Modul

| No | Modul | Durasi | Topik yang dipelajari | Output / target |
|---|---|---|---|---|
| 1 | Python for AI Engineering | 4 minggu | Python intermediate-advanced; OOP; decorators; generators; async; type hints; Pydantic; NumPy; Pandas; FastAPI; Pytest | Mampu membuat REST API Python yang teruji dan siap diintegrasikan dengan AI |
| 2 | Machine Learning Fundamentals | 2 minggu | Supervised & unsupervised learning; regression; classification; train/test split; overfitting; evaluasi model; Scikit-learn | Membuat model ML sederhana dan mengevaluasi performanya |
| 3 | LLM Engineering | 4 minggu | LLM & Transformer; API model; prompt engineering; structured output; function/tool calling; token & context window | Membangun aplikasi berbasis LLM dengan output terstruktur dan tool calling |
| 4 | RAG Engineering | 4 minggu | Embeddings; chunking; indexing; vector search; retrieval; reranking; PostgreSQL + pgvector / Qdrant | Membangun chatbot dokumen dengan RAG dan sumber jawaban |
| 5 | AI Agent Engineering | 4 minggu | Agent fundamentals; tools; workflow; LangGraph; memory; state; multi-agent basics | Membangun agent yang dapat menggunakan tools dan menjalankan workflow |
| 6 | Production AI & MLOps | 3 minggu | Docker; Redis; background jobs; CI/CD; cloud deployment; logging; monitoring; evaluation; cost & latency | Deploy aplikasi AI dengan monitoring dan evaluasi dasar |
| 7 | Portfolio & Interview | 3 minggu | End-to-end project; GitHub; README; demo; AI system design; technical interview | Memiliki 2-3 project yang terdokumentasi dan siap dipresentasikan |

## Rencana 24 Minggu

Status: `Belum mulai` -> `Sedang jalan` -> `Selesai (tanggal)`.

| Minggu | Fokus | Materi / aktivitas | Deliverable | Folder | Status | Catatan |
|---|---|---|---|---|---|---|
| 1 | Python fundamentals | Syntax, data types, collections, control flow | Latihan Python dasar | `minggu_01_fundamentals/` | Belum mulai | |
| 2 | Functions & modules | Functions, scope, modules, packages, virtual environment | CLI utility sederhana | `minggu_02_functions_modules/` | Belum mulai | |
| 3 | OOP & quality | Class, inheritance, exceptions, type hints, Pydantic | Model data tervalidasi | `minggu_03_oop_quality/` | Belum mulai | |
| 4 | Async & API | Generators, decorators, async/await, FastAPI, Pytest | REST API mini project | `minggu_04_async_api/` | Belum mulai | |
| 5 | ML basics | Dataset, features, train/test split, regression & classification | Notebook eksperimen ML | `modul_2_machine_learning/` | Belum mulai | |
| 6 | Model evaluation | Metrics, overfitting, cross-validation, Scikit-learn pipeline | Model ML + evaluasi | `modul_2_machine_learning/` | Belum mulai | |
| 7 | LLM foundations | LLM, tokens, context window, API fundamentals | Aplikasi panggil LLM | `modul_3_llm_engineering/` | Belum mulai | |
| 8 | Prompt engineering | System/user prompts, few-shot, prompt templates | Prompt experiment log | `modul_3_llm_engineering/` | Belum mulai | |
| 9 | Structured output | JSON schema, Pydantic, validation, error handling | API dengan structured output | `modul_3_llm_engineering/` | Belum mulai | |
| 10 | Tool calling | Function calling, tools, retries, safety boundaries | LLM tool-calling demo | `modul_3_llm_engineering/` | Belum mulai | |
| 11 | RAG foundations | Document loading, parsing, chunking | Pipeline ingestion dokumen | `modul_4_rag_engineering/` | Belum mulai | |
| 12 | Embeddings & vector search | Embeddings, similarity, vector database | Semantic search demo | `modul_4_rag_engineering/` | Belum mulai | |
| 13 | Retrieval quality | Metadata filtering, hybrid search, reranking | Retrieval evaluation | `modul_4_rag_engineering/` | Belum mulai | |
| 14 | RAG application | Citations, answer grounding, evaluation | Document assistant MVP | `modul_4_rag_engineering/` | Belum mulai | |
| 15 | Agent fundamentals | Agent loop, tools, state, workflow design | Agent sederhana | `modul_5_ai_agent_engineering/` | Belum mulai | |
| 16 | LangGraph | Nodes, edges, state, conditional routing | Workflow agent | `modul_5_ai_agent_engineering/` | Belum mulai | |
| 17 | Memory & reliability | Conversation state, persistence, retries, human approval | Agent dengan state | `modul_5_ai_agent_engineering/` | Belum mulai | |
| 18 | Agent project | Integrasi tools dan observability dasar | AI automation agent | `modul_5_ai_agent_engineering/` | Belum mulai | |
| 19 | Packaging & Docker | Dockerfile, compose, environment config | Containerized app | `modul_6_production_ai_mlops/` | Belum mulai | |
| 20 | Production backend | Redis, background jobs, auth, rate limiting | API production-ready | `modul_6_production_ai_mlops/` | Belum mulai | |
| 21 | Monitoring & evaluation | Logs, traces, LLM eval, cost/latency tracking | Evaluation + monitoring report | `modul_6_production_ai_mlops/` | Belum mulai | |
| 22 | Portfolio build | Pilih project utama, implementasi end-to-end | Project versi beta | `modul_7_portfolio_interview/` | Belum mulai | |
| 23 | Polish & deploy | Testing, deployment, README, demo video | Project live + dokumentasi | `modul_7_portfolio_interview/` | Belum mulai | |
| 24 | Interview preparation | AI system design, trade-offs, technical storytelling | Portfolio final + mock interview | `modul_7_portfolio_interview/` | Belum mulai | |

Folder `minggu_0x_...` ada di dalam `modul_1_python_for_ai_engineering/`.

## Portfolio Projects

Tiga project portfolio dari Excel ada di `modul_7_portfolio_interview/README.md`.
