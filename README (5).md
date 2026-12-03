# SmartLLM Gateway

**Multi-LLM Routing, Cost Simulation & Adaptive Model Selection**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![LiteLLM](https://img.shields.io/badge/LiteLLM-SDK-blue)
![OpenRouter](https://img.shields.io/badge/OpenRouter-API-purple)
![Status](https://img.shields.io/badge/Status-Work%20in%20Progress-orange)

## Overview

SmartLLM Gateway is a Python-based API gateway designed to provide unified access to multiple large language models through a single REST interface. It explores adaptive routing, model availability management, inference performance monitoring and cost-aware decision-making.

The project uses FastAPI, LiteLLM and OpenRouter to abstract model integrations and centralize routing decisions, while laying the foundation for a resilient and observable LLMOps platform.

## Features

| Feature | Status |
|---|---|
| Unified multi-LLM REST API | Implemented |
| Manual model selection | Implemented |
| Round-robin routing | Implemented |
| Dynamic latency-based routing | Implemented |
| Health-aware routing and cooldown | Implemented |
| Token usage and latency tracking | Implemented |
| Simulated inference cost calculation | Implemented |
| Empty-response validation | Implemented |
| Model benchmarking scripts | Implemented |
| Cost-based model selection | In progress |
| Intelligent prompt-aware routing | Planned |
| Automatic failover | Planned |
| PostgreSQL persistence | Planned |
| Prometheus / Grafana observability | Planned |
| React dashboard, Docker and CI/CD | Planned |

## Architecture

```mermaid
flowchart TD
    A[Client / Swagger] --> B[FastAPI Gateway]
    B --> C[Routing Engine]
    C --> D[Health-aware Filter]
    D --> E[Manual / Round Robin / Latency]
    E --> F[LLM Service]
    F --> G[LiteLLM SDK]
    G --> H[OpenRouter API]
    H --> I[Multiple LLMs]
    F --> J[Token Usage / Latency / Cost]
    J --> K[In-memory Model Statistics]
    C -. Planned .-> L[Cost and Prompt-aware Routing]
    F -. Planned .-> M[Automatic Failover]
    K -. Planned .-> N[PostgreSQL / Prometheus / Grafana]
```

Manual model selection currently bypasses the automatic routing health filter. Automatic strategies exclude models in cooldown.

## Routing Strategies

- **Manual:** explicitly select a configured model.
- **Round Robin:** distribute requests among available models.
- **Latency-based:** collect successful response times, explore unmeasured models and prioritize the lowest observed average latency.
- **Health-aware:** temporarily exclude failed models from automatic selection using a 60-second cooldown.
- **Cost-based (in progress):** estimate inference costs before selecting a model.

## Model Catalog

The development configuration uses the following OpenRouter model identifiers:

| Model | Identifier |
|---|---|
| Baidu ERNIE 5.5 Flash | `baidu/ernie-5.5-flash-preview:free` |
| Liquid LFM3 | `liquid/lfm-3-1.7b:free` |
| NVIDIA Nemotron 3 Ultra | `nvidia/nemotron-3-ultra-550b-a55b:free` |
| Recursive Flint | `recursive/flint-v1.0:free` |
| NVIDIA Nemotron 3.5 Super VL | `nvidia/nemotron-3.5-super-vl:free` |
| NVIDIA Nemotron 3 Nano Omni | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` |

Model availability and free-tier limits may change. All six models returned successful responses during development, although intermittent rate limits and empty responses were observed. The catalog does not imply that all models share the same open-source license.

## Getting Started

### Prerequisites

- Python and Git
- An OpenRouter API key obtained in accordance with the service's terms

### Installation

```bash
git clone https://github.com/ahmedalamoussa/SmartLLM-Gateway.git
cd SmartLLM-Gateway/backend
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

If the development requirements file is missing any dependencies, install them with `pip install fastapi uvicorn litellm python-dotenv requests`.

Create a `.env` file in `backend/`:

```env
OPENROUTER_API_KEY=your_api_key_here
```

Never commit API keys or the `.env` file.

### Run the Gateway

```bash
uvicorn main:app --reload
```

- Swagger UI: http://127.0.0.1:8000/docs
- Health endpoint: http://127.0.0.1:8000/health
- Model statistics: http://127.0.0.1:8000/api/stats

## API Reference

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Gateway health check |
| GET | `/v1/models` | List configured models |
| POST | `/v1/chat/completions` | Generate a response using manual or automatic routing |
| GET | `/api/stats` | Model latency, success, failure and availability statistics |

The chat endpoint currently uses a custom request and response schema; it is not fully OpenAI API-compatible.

### Example Request

```json
{
  "prompt": "Explain Docker in one sentence.",
  "model": "auto",
  "strategy": "latency"
}
```

### Example Response

Illustrative response using the current API fields:

```json
{
  "model": "baidu/ernie-5.5-flash-preview:free",
  "response": "Docker packages applications into portable containers.",
  "input_tokens": 23,
  "output_tokens": 77,
  "total_tokens": 100,
  "cost": 0,
  "simulated_cost": 0.00004965,
  "latency": 1.621,
  "strategy": "latency"
}
```

## Benchmarking & Results

Run the development benchmarks from `backend/` with the virtual environment activated. The routing tests require the API server to be running.

```bash
python benchmark_models.py
python test_routing.py
python test_latency.py
```

An observed latency-routing experiment produced the following results:

| Model | Initial successful latency |
|---|---:|
| Baidu ERNIE | 2.172 s |
| Liquid LFM3 | 1.067 s |
| Nemotron Ultra | 2.215 s |
| Recursive Flint | 8.601 s |
| Nemotron Super VL | 2.300 s |
| Nemotron Nano Omni | 1.638 s |

In two small development runs, the observed request success rate increased from **30% (3/10)** before health-aware routing to **90% (9/10)** after introducing cooldown. These are preliminary observations, not controlled performance guarantees; upstream availability may have differed between runs.

## Cost Tracking

The gateway records input tokens, output tokens, reported inference cost and response latency. Because the development models use free endpoints, a separate simulated pricing catalog is used to explore FinOps scenarios without paid inference.

```text
Simulated cost = (input tokens × input price + output tokens × output price) / 1,000,000
```

Prices are expressed in USD per million tokens. Simulated prices are fictional, not official provider tariffs, and must not be interpreted as actual charges or savings.

## Project Structure

```text
SmartLLM-Gateway/
├── backend/
│   ├── services/
│   │   ├── __init__.py
│   │   ├── llm_service.py
│   │   └── router.py
│   ├── main.py
│   ├── schemas.py
│   ├── config.py
│   ├── pricing.py
│   ├── benchmark_models.py
│   ├── test_llm.py
│   ├── test_routing.py
│   ├── test_latency.py
│   └── requirements.txt
├── .gitignore
└── README.md
```

## Technology Stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI, Pydantic, Uvicorn |
| LLM integration | LiteLLM, OpenRouter |
| Routing | Python, thread-safe in-memory statistics |
| Testing | Python scripts, Requests, Swagger |
| Planned persistence | PostgreSQL |
| Planned observability | Prometheus, Grafana |
| Planned frontend | React |
| Planned deployment | Docker Compose, GitHub Actions |

## Current Limitations & Roadmap

- [x] Multi-model integration and unified API
- [x] Round-robin and adaptive latency routing
- [x] Health-aware selection and cooldown
- [x] Token tracking and simulated cost calculation
- [ ] Complete cost-based routing and prompt-aware model selection
- [ ] Implement automatic failover and bounded retries
- [ ] Persist request history and routing statistics in PostgreSQL
- [ ] Export Prometheus metrics and provision Grafana dashboards
- [ ] Build a React administration dashboard
- [ ] Containerize the application and automate tests with CI/CD
- [ ] Add client authentication, rate limiting and production security controls

Statistics currently reset on server restart and are local to each process. Cooldown does not retry the current failed request. All configured models depend on OpenRouter, so an OpenRouter-wide outage remains a single point of failure. The gateway is a local development prototype and should not be exposed publicly without authentication and appropriate security controls.

## Author

Developed as a personal engineering project focused on **DevOps, LLMOps, API gateways and inference optimization**.

[GitHub profile](https://github.com/ahmedalamoussa)
