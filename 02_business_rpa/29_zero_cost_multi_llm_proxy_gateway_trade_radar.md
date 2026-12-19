# Zero-Cost Multi-Cloud LLM Proxy Gateway (429 Auto-Fallback) & Cross-Border Trade Engine

> **Domain**: AI Infrastructure · Cross-Border Supply Chain · Automated Market Intelligence  
> **Stack**: `Python 3.12` · `uv` · `LiteLLM Proxy` · `macOS LaunchAgent` · `Asyncio` · `Playwright`

---

## 1. Architecture Overview: Eliminating Token Anxiety & 429 Bottlenecks

When running batch data extraction, supplier normalization, and multi-channel market intelligence, relying on a single cloud LLM endpoint fails fast due to `429 Too Many Requests` rate limits and unpredictable token bills.

The **Free LLM Pool** solves this with a 24/7 local OpenAI-compatible proxy daemon:

```mermaid
graph LR
    A[CLI Tools / Chat Copilots<br>OpenAI SDK Protocol] -->|POST localhost:18888/v1| B[LiteLLM Proxy Router<br>free-auto / free-reasoning]
    B -->|Primary Fast Pool| C[Provider Group A<br>600ms Latency]
    C -->|HTTP 429 Rate Limit| D[Auto-Fallback Circuit]
    D -->|Seamless Switch| E[Provider Group B / C<br>Flagship & Reasoning Pools]
    E -->|Normalized JSON Output| A
```

### Key Engineering Features
- **Unified OpenAI Endpoint**: Exposes `http://localhost:18888/v1` (LAN-shareable) so downstream tools (`trade-radar`, `sourcing`, chat assistants) never hardcode vendor-specific SDKs.
- **Cross-Group 429 Auto-Fallback**: Automatically rotates across multiple free-tier cloud providers when any upstream quota saturates.
- **OS-Level Daemon Governance**: Managed via `uv` isolated `.venv` and `LaunchAgent` auto-restart on boot/crash.

---

## 2. Cross-Border Trade & Apparel Sourcing Pipeline (`trade-radar` & `sourcing`)

Built on top of the zero-cost gateway, the trade intelligence CLI connects South China garment/manufacturing clusters directly with overseas DTC brands:

1. **Overseas Brand Lead Extraction (`trade-radar leads`)**: Expands niche search queries, extracts active Shopify storefront price tiers, fabric compositions (GSM), and public business contacts into Excel-compatible CSVs.
2. **HS Code & Tariff Penetration (`trade-radar market`)**: Checks US/EU Chapter 61/62 apparel duty structures and compliance labeling requirements.
3. **BOM + GSD Tiered Costing (`trade-radar quote`)**: Combines fabric cost, GSD sewing CM/SMV labor, trims, and packaging to generate 100 / 300 / 1,000-pc EXW / FOB / DDP quotation matrices.
4. **1688 Direct Factory Vetting (`sourcing screen`)**: Filters out trading middlemen (who mark up 20–30%) by cross-checking manufacturing business scopes and running structured shop-floor phone audits.

---

## 3. Runnable Zero-Dependency Demo

Run the local simulation demonstrating 429 cross-group fallback routing and BOM+GSD tiered apparel quoting:

```bash
python3 demos/02_business_rpa/free_llm_pool_router/demo_run.py
```
