# SahaYatra — Agentic AI Digital Adoption Companion for SBI YONO

**SBI Hackathon 2026 — Theme: Agentic AI & Emerging Tech**
**Problem Statement: Digital Adoption**

> *SahaYatra (साहयात्रा) — "a companion for the journey"*

---

## 1. Brief Description

SahaYatra is a multi-agent AI system embedded across SBI's digital channels (YONO app, WhatsApp, IVR) that acts as a **personal digital banking guide** for customers. Unlike a generic FAQ chatbot, it deploys a team of specialized agents — coordinated by a supervisor/orchestrator agent — that proactively guide customers through digital banking features they've never used, in their own language, while staying within strict transaction-confirmation guardrails.

## 2. Problem Statement

A large share of SBI's customer base — especially rural and semi-urban, first-generation digital users — has a YONO account but uses only a fraction of available features. This results in:
- Continued dependency on branches and call centers for tasks doable online
- Low adoption of fee-generating products (FDs, insurance, mutual funds, UPI)
- High onboarding drop-off due to language and complexity barriers

## 3. Proposed Solution

- **Multi-agent architecture** (LangGraph supervisor + specialist agents) that both *explains* and *walks through* tasks
- **Proactive nudges** based on usage-pattern signals (e.g., "I noticed you haven't tried UPI — want help setting it up?")
- **Vernacular voice & text support** via Bhashini ASR/TTS + IndicTrans2
- **RAG-grounded responses** — all product/policy info retrieved from verified SBI knowledge base, never hallucinated
- **Human handoff** for KYC-sensitive issues and grievances, with full context transfer
- **Strict guardrails** — agents assist up to the confirmation step; all money-movement requires OTP/biometric via SBI's existing auth

## 4. Business Model / Commercial Potential

- **Cost reduction**: each self-service digital interaction vs. branch/call-center visit saves an estimated ₹40–100 (PSU bank benchmark)
- **Cross-sell uplift**: guided conversations driving even 5-8% incremental adoption of FD/insurance/MF products across SBI's customer base translates to significant fee income
- **Reduced onboarding drop-off** via agentic hand-holding during digital account opening
- **Platform reuse**: framework reusable/white-labelable across SBI Life, SBI Cards, SBI Mutual Fund, and potentially licensable to other PSU banks
- **Data flywheel**: anonymized adoption-friction analytics feed back to SBI product teams for continuous UX improvement

## 5. Technology Stack

| Layer | Technology |
|---|---|
| Agent Orchestration | LangGraph (supervisor multi-agent pattern) |
| LLM | Fine-tuned open-weight model (Llama 3.x / Mistral), hosted on SBI-approved private cloud |
| RAG / Knowledge | LangChain + vector DB (Chroma/Milvus) over SBI product docs & FAQs |
| Vernacular Voice | Bhashini ASR/TTS, IndicTrans2 |
| Channels | YONO app SDK, WhatsApp Business API, IVR (Asterisk/Exotel) |
| Backend | FastAPI microservices, containerized |
| Event Streaming | Kafka (usage-pattern triggers for proactive nudges) |
| Caching/Session | Redis |
| Auth/Security | SBI IAM (OAuth2), OTP/biometric confirmation, E2E encryption, RBI-compliant audit logging |
| Infra | Docker + Kubernetes on SBI private/on-prem cloud |
| Monitoring | Prometheus + Grafana |

## 6. Process Flow

1. **Entry** — Customer interacts via YONO chat widget, WhatsApp, or IVR (or agent proactively initiates based on a Kafka usage-signal trigger)
2. **Intent & Language Detection** — Front agent detects language and intent
3. **Orchestrator (LangGraph Supervisor)** routes to the relevant specialist:
   - Onboarding Agent — step-by-step digital task walkthroughs
   - Product Explainer Agent — RAG-grounded plain-language explanations
   - Transaction Helper Agent — guides up to confirmation step
   - Grievance Agent — summarizes context, hands off to human
   - Financial Literacy Agent — short educational micro-lessons
4. **Knowledge Retrieval** — RAG pulls verified info from SBI knowledge base
5. **Action Step** — Agent prepares the task; customer confirms via OTP/biometric; execution happens through SBI's core banking APIs only
6. **Feedback Loop** — Outcome logged for analytics and future nudge personalization

## 7. Architecture

```mermaid
flowchart TB
    subgraph Channels
        A1[YONO App]
        A2[WhatsApp]
        A3[IVR]
    end

    A1 & A2 & A3 --> GW[Gateway / SBI IAM Auth + OTP Layer]

    GW --> ORCH[Orchestrator Agent\nLangGraph Supervisor]

    ORCH --> ON[Onboarding Agent]
    ORCH --> PE[Product Explainer Agent]
    ORCH --> TH[Transaction Helper Agent]
    ORCH --> GR[Grievance Agent]
    ORCH --> FL[Financial Literacy Agent]

    ON & PE & TH & FL --> RAG[Knowledge Layer\nVector DB + SBI Core APIs]
    GR --> HUMAN[Human Agent Handoff]

    TH --> CONFIRM[OTP / Biometric Confirmation]
    CONFIRM --> CORE[SBI Core Banking APIs]

    EVENTS[Kafka Event Stream\nFeature Usage Signals] --> ORCH
    ORCH --> ANALYTICS[Analytics & Compliance Dashboard]
```

## 8. Repository Structure

```
SahaYatra-Agentic-AI/
├── agents/
│   ├── orchestrator.py
│   ├── onboarding_agent.py
│   ├── product_explainer_agent.py
│   ├── transaction_helper_agent.py
│   ├── grievance_agent.py
│   └── financial_literacy_agent.py
├── README.md
└── requirements.txt
```

## 9. Team

- Vivek Modi — BMS College of Engineering (ECE, 3rd Year)

---
*This repository contains the idea-submission prototype skeleton for the SBI Hackathon (Agentic AI & Emerging Tech track).*
