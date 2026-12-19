# Manufacturing FDE Self-Check, 3-Pillar ROI Math & FDE/EDO Handoff Architecture

> **Domain**: Industrial Engineering (IE) · Forward Deployed Engineering (FDE)  
> **Target Audience**: Manufacturing Owners, Operations Directors, Ecosystem Partners  
> **Core Principle**: Zero AI buzzwords. In 10 minutes on the shop floor, prove whether a factory is ready, quantify payback in labor hours and scrap reduction, and lock in who owns daily operations after launch.

---

## 1. Three-Tier Factory Sizing Matrix (Where to Start)

Deploying heavy cloud platforms into a 30-person workshop fails immediately. Deployment strategy must match factory maturity:

| Tier | Owner's Core Priority | Best First Entry Point (MVP) | Token & Compute Strategy |
| :--- | :--- | :--- | :--- |
| **Micro / Small (~30 staff)** | Cut costs & headcount fast; visible results in 1–2 weeks | Lightweight Python/RPA scripts + Feishu/WeCom alerts (BOM checks, quoting, reconciliation) | Near-zero token usage (CPU-first local scripts) |
| **Growth (~200 staff)** | Fix cross-department data silos; retain senior staff know-how | Local Knowledge Base (RAG) + 1–3 core Agent workflows (merchandiser, ERP, QC) | Steady, predictable token consumption |
| **Anchor / Enterprise** | Data asset governance, security auditability, industry showcase | Curated datasets + vertical domain Agents + centralized LLM gateway | Enterprise-governed quota routing |

---

## 2. Six Field Screening Questions (10-Minute Reality Check)

1. **Who is the decision-maker?** Will the owner personally sponsor the first 30 days? *(If delegated purely to IT/admin with zero owner engagement, do not start.)*
2. **Where is the most painful manual grind?** Quoting/BOM costing, order follow-up, delivery-note reconciliation, utility anomalies, or visual QC?
3. **Where does raw data actually live?** Scattered Excel files and chat groups on merchandisers' desktops, or a legacy ERP that supports read-only exports?
4. **Is there an internal "Seed Apprentice" (EDO)?** Can the plant assign one business-savvy operator willing to learn and own daily maintenance?
5. **What is the pilot boundary?** Will the plant commit to a 2–4 week single-pain-point quick win judged on real numbers?
6. **Where is the legacy IT bottleneck?** Exorbitant ERP vendor change fees or zero-touch legacy databases? *(The harder it is to modify the old ERP, the better the non-invasive read-only sidecar fits.)*

---

## 3. Three-Pillar ROI Math

1. **Labor-Hour Savings**: e.g., 2 clerks spending 3 hrs/day manually checking BOMs or delivery notes → reduced to a 15-minute exception review.
2. **Error & Waste Reduction**: Catching 1 missed rush order, 1 misquoted style, or idle air-compressor power draw often pays back the entire pilot within 30 days.
3. **Smooth Token Adoption**: Never force traditional factories to buy expensive compute on day one. Prove real savings with CPU-first local cleanup + knowledge indexing first; natural multi-department LLM usage follows organically.

---

## 4. Traffic-Light Admission & FDE / EDO Two-Step Handoff

| Signal | Factory Profile | Field Action |
| :---: | :--- | :--- |
| **GREEN** | Owner-sponsored + 1 clear repetitive pain + cooperative data access + 1 EDO apprentice | Schedule deep-dive site audit; lock 30-day pilot KPIs |
| **YELLOW** | Interested owner, but paper/chat-only records with no clear first target | Start with document/desktop data hygiene & knowledge indexing only |
| **RED** | Absentee owner chasing subsidies or expecting AI to "replace all management automatically" | Politely decline to prevent stalled delivery |

- **FDE (Forward Deployed Engineer) = Ice-Breaker**: Enters the shop floor, maps human & data bottlenecks, and ships the working MVP sidecar.
- **EDO (Enterprise Digital Operator) = Sustainer**: Internal champion trained by the FDE to run, refine, and expand the workflow daily.

---

## Interactive Assessment Tool

- **1-Page Printable Checklist & ROI Sheet**: [`demos/01_industrial_engineering/fde_roi_assessment/index.html`](../../demos/01_industrial_engineering/fde_roi_assessment/index.html)
