# Genie Rank Ai - Enterprise AI SEO Platform

This repository contains the full enterprise-grade microservice architecture for **Genie Rank Ai**.

## Core Architecture

- **`frontend/`**: Next.js App Router for Dashboard and Reporting Interfaces.
- **`backend-core/`**: FastAPI implementation mapping the Orchestrator, Data Layer, Auth, and Google Kite Sync.
- **`ai-models/`**: Predictive Ranking ML models (XGBoost/LightGBM) & Entity Analysis.
- **`serp-crawler/`**: Microservice handling Playwright clusters for scraping and SERP Intelligence.
- **`wp-plugin/`**: Agentic AI Connector plugin deployed to WordPress tenants (Handles Elementor JSON manipulation securely).

## Tech Stack
- Typescript / Next.js / Tailwind CSS / D3.js
- Python / FastAPI / Pydantic / SQLAlchemy
- PostgreSQL (Multi-tenant) / Redis (Event Bus/Queues) / Qdrant (Vector Embeddings)
- AWS / Docker / Kubernetes (Deployment pending config)

## Getting Started

1. Set up Docker environments:
   ```bash
   docker compose up -d
   ```
2. Start the Backend API (requires Python):
   ```bash
   cd backend-core
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```
3. Start the Frontend (requires Node.js):
   ```bash
   cd frontend
   npm run dev
   ```
