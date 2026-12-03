SmartLLM Gateway

A multi-LLM API Gateway designed to optimize model selection, inference costs, performance, and service reliability through a unified API.

Features

Multi-LLM Integration: Access multiple LLMs through OpenRouter and LiteLLM.

Round Robin Routing: Distribute requests across available models.

Latency-based Routing: Dynamically select models based on observed response times.

Health-aware Routing: Temporarily exclude failing models using a cooldown mechanism.

Cost Tracking: Monitor token consumption and simulate inference costs.

Performance Benchmarking: Evaluate model latency, availability, and resource consumption.

REST API: Interact with the gateway through FastAPI and Swagger.

Tech Stack

Backend: Python, FastAPI

LLM Integration: LiteLLM, OpenRouter

API Documentation: Swagger / OpenAPI

Version Control: Git, GitHub

Architecture

graph TD
    A[Client] --> B[FastAPI Gateway]
    B --> C[Routing Engine]
    C --> D[Health-aware Filter]
    D --> E[LiteLLM]
    E --> F[OpenRouter]
    F --> G[Multiple LLMs]
    E --> H[Cost and Performance Tracking]

Getting Started

Clone the repository:

git clone https://github.com/ahmedalamoussa/SmartLLM-Gateway.git
cd SmartLLM-Gateway/backend

Install dependencies:

pip install -r requirements.txt

Create a .env file:

OPENROUTER_API_KEY=your_api_key

Start the application:

uvicorn main:app --reload

Access the API documentation at http://localhost:8000/docs.

API Endpoints

Method

Endpoint

Description

POST

/v1/chat/completions

Generate LLM responses

GET

/v1/models

List configured models

GET

/api/stats

View performance statistics

GET

/health

Check gateway health


Project Objective

SmartLLM Gateway explores LLMOps, FinOps, and cloud-native architecture principles to build a scalable, reliable, and cost-efficient infrastructure for multi-model AI applications.

Status: Under active development.
