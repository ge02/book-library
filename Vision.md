# Personal Book Library

A web app for my personal book collection. Visitors can search my library, see a book's details in a table (title, authors, ISBN, availability) and get a short AI-generated summary of the book on demand.

This is a learning project to prepare for job interviews. Its goals are to learn how the following work, in a small and easy-to-overview domain:

- **FastAPI**: building a REST API with a clean, layered structure
- **MCP**: building an MCP server and connecting it to different hosts
- **LangChain**: an agent that calls MCP tools and returns structured output
- **Docker**: running all services together with Docker Compose

The summary feature doesn't strictly need an agent: the steps are almost always the same, so a fixed chain would be enough. The agent is used on purpose, to learn how tool calling works. To make its decisions meaningful, it has several tools to choose from and has to handle books without an ISBN or without any information found.

---

## Features

- **Search**: find books by title or author
- **Book details**: a table with title, authors, ISBN and whether the book is available
- **AI summary on demand**: a short summary of the book, generated when the user asks for it by a LangChain agent that gets information through MCP tools. The response lists the sources the agent used.
- **Add books**: I add my books through the frontend, so there is something to search

Each book exists only once in the library: two books are the same when title and authors match exactly.

---

## Architecture

One project, one repository, several services. Each service runs in its own Docker container, and Docker Compose starts them all together.

```
                  ┌────────────────────────┐
   Browser ─────▶ │        frontend        │  Streamlit
                  │  search · table · add  │
                  └───────────┬────────────┘
                              │ HTTP (REST/JSON)
                  ┌───────────▼────────────┐
                  │        backend         │  FastAPI
                  │                        │
                  │  routers → services    │◀────────────────────┐
                  │             │          │                     │ HTTP
                  │   ┌─────────▼───────┐  │    ┌────────────┐   │
                  │   │ LangChain agent │──┼──▶ │  LLM API   │   │
                  │   └─────────┬───────┘  │    │  (OpenAI)  │   │
                  └──────┬──────┼──────────┘    └────────────┘   │
                         │ SQL  │ MCP (streamable HTTP)          │
                  ┌──────▼───┐ ┌▼─────────────────────────────┐  │
                  │ postgres │ │          mcp-server          │  │
                  └──────────┘ │  lookup_book    ──▶ Open Library API
                               │  search_library ─────────────┼──┘
                               └──────────────────────────────┘
```

| Service      | Role                                                                        |
|--------------|-----------------------------------------------------------------------------|
| `frontend`   | User interface: search, book details table, summary, adding books           |
| `backend`    | FastAPI app: business logic, database access, runs the LangChain agent      |
| `postgres`   | Database; data persists in a Docker volume                                  |
| `mcp-server` | MCP server (FastMCP) with tools for book information and for my library     |

### MCP server
The MCP server is built with the MCP Python SDK (FastMCP) and runs as its own service, reachable over **streamable HTTP**. It offers two kinds of tools:

| Tool                      | Wraps                     | Purpose                                                |
|---------------------------|---------------------------|--------------------------------------------------------|
| `lookup_book`             | Open Library API (external) | Book information by ISBN, or by title and authors    |
| `search_library`          | my FastAPI backend (internal) | Search my own library                              |

`search_library` calls the backend's API and never the database directly. The backend stays the single gateway to the data, with all its rules (validation, duplicates).

The MCP server has no LLM of its own. It only offers tools; the host (the LangChain agent) brings the LLM.

### Summary flow
1. The frontend calls `GET /books/{id}/summary`.
2. The backend loads the book from Postgres.
3. The LangChain agent loads the MCP server's tools (`langchain-mcp-adapters`) and gets the book's title, authors and ISBN.
4. The LLM decides which tools to call, e.g. `lookup_book` by ISBN, or by title and authors if there is no ISBN.
5. The agent returns a **structured** result (`summary`, `sources`), which the backend sends to the frontend.

---

## Tech Stack

| Area        | Technology                                                  |
|-------------|-------------------------------------------------------------|
| Backend     | Python, FastAPI, SQLAlchemy, Alembic, Pydantic              |
| Database    | PostgreSQL                                                  |
| LLM         | LangChain agent + OpenAI API                                |
| MCP         | MCP Python SDK / FastMCP (server), `langchain-mcp-adapters` (client) |
| Frontend    | Streamlit                                                   |
| Containers  | Docker, Docker Compose                                      |

---

## Data Model

**books**

| Column      | Type      | Notes                                  |
|-------------|-----------|----------------------------------------|
| id          | int (PK)  |                                        |
| title       | text      | unique together with `authors`         |
| authors     | text      |                                        |
| isbn        | text      | optional                               |
| status      | enum      | `available` / `lent` (not at home)     |
| created_at  | timestamp |                                        |

Summaries are not stored; they are generated on demand.

---

## API

| Method | Endpoint                 | Description                                         |
|--------|--------------------------|-----------------------------------------------------|
| GET    | `/books`                 | Search books (`?q=`)                                |
| GET    | `/books/{id}`            | Book details                                        |
| GET    | `/books/{id}/summary`    | Generate a summary (`summary`, `sources`)           |
| POST   | `/books`                 | Add a book                                          |

FastAPI generates interactive docs automatically at `/docs`.

---

## Production Topics

The domain is simple, so these topics get extra attention. They're what makes an AI feature usable in a real job:

- **Tests without OpenAI**: tests use a fake LLM and fake MCP tools, so they run fast, free and deterministically
- **Failure handling**: a timeout for the LLM call and clear errors when the agent or a tool fails
- **Async**: the summary endpoint is `async`, so slow LLM calls don't block the backend

---

## Project Structure

```
book-library/
├── docker-compose.yml
├── .env                    # secrets (API keys, DB credentials); not committed
├── backend/
│   ├── Dockerfile
│   ├── pyproject.toml
│   ├── alembic/            # database migrations
│   ├── main.py             # FastAPI entry point
│   ├── tests/
│   └── src/library_api/
│       ├── settings.py     # configuration from the environment
│       ├── database.py     # engine, sessions
│       ├── models.py       # SQLAlchemy models
│       ├── schemas.py      # Pydantic schemas
│       ├── routers/        # API endpoints
│       └── services/       # business logic, summary agent
├── frontend/
│   ├── Dockerfile
│   ├── pyproject.toml
│   ├── api_client.py       # calls the backend API
│   └── run.py              # Streamlit app
└── mcp-server/
    ├── Dockerfile
    ├── pyproject.toml
    └── server.py           # FastMCP server with the tools
```

---

## Roadmap

1. **FastAPI core**: Postgres in Docker, search and details endpoints, search table
2. **MCP server**: `lookup_book` and `search_library`, tested with the MCP Inspector
3. **LangChain summaries**: async endpoint, agent with MCP tools and structured output, shown in the frontend
4. **Tests and Docker**: tests with fakes, all services in Docker Compose, README

---

## Design Notes

- **Summaries are generated on demand, not stored.** Each request calls the LLM, so it reflects whatever the MCP tools return at that moment. The cost is a few seconds of waiting and one LLM call per request.
- **The backend is the single gateway to the data.** The frontend and the MCP server both use its API; only the backend talks to Postgres.
- **MCP servers don't run an LLM.** The server offers tools; the host brings the model. Any other MCP host could use the same server without changes.
- **Secrets come from environment variables** (`.env` + Docker Compose) and are never baked into images. Only the backend has the OpenAI key.
- **Database migrations use Alembic**, because the schema still changes (e.g. adding `isbn`).
- **Postgres data lives in a named Docker volume**, so it survives container restarts and rebuilds.

---

## Running the App

*(To be filled in once the project is set up.)*

```bash
docker compose up --build
```
