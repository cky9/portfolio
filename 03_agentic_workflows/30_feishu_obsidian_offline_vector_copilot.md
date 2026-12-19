# Feishu WebSocket × Obsidian 24/7 Local Offline Vector Knowledge Copilot

> **Domain**: Private AI Agents · Local Vector Search · Personal/Team Knowledge Base  
> **Architecture Evolution**: Replaces the legacy SiYuan Note storage layer (see historical archive [`16_feishu_siyuan_knowledge_synapse_somatic_radar.md`](16_feishu_siyuan_knowledge_synapse_somatic_radar.md)) with standard local **Obsidian Markdown** + **Apple Silicon BGE-768d** offline embeddings.

---

## 1. Why Migrate to Standard Markdown + Local Vector Search?

1. **Zero Vendor Lock-In**: Every note, daily log, and attachment is stored as plain Markdown (`ObsidianVault/闲笔/YYYY-MM-DD 每日点滴与灵感.md`) on local disk.
2. **100% Air-Gapped Privacy**: Personal health logs, trading post-mortems, and client notes are embedded locally using `BAAI/bge-base-zh-v1.5` (768 dimensions) — zero knowledge chunks leave the machine for third-party vector clouds.
3. **Sub-20ms Local Recall**: Accelerated on Apple Silicon, single-query embedding inference runs in **~18ms** across **8,000+ indexed chunks** (500+ long-form notes).

---

## 2. System Data Flow

```mermaid
graph TD
    A[Mobile Feishu Chat<br>Text / Voice / Book Photo] -->|Official WebSocket<br>No Public IP Needed| B[Local Python Daemon]
    B -->|Direct Write| C[(Obsidian Markdown Vault)]
    B -->|Write-Through Embedding<br>BGE-Base-Zh 768d ~18ms| D[(Local Vector Index<br>8,000+ Chunks)]
    D -->|Similarity > 62%| E[Cross-Time Idea Echo<br>Instant Feishu Reply]
    B -->|Task v2 API| F[Native Feishu Reminders]
```

---

## 3. Key Capabilities

- **Write-Through Vectorization & Cross-Time Echoes**: Every incoming note is immediately indexed; if similarity exceeds `0.62` against historical entries, the bot replies with past insights and file references.
- **Multimodal Book OCR & Quote Extraction**: Snap a photo of a physical book page in Feishu; vision OCR extracts key passages and files them cleanly into the vault.
- **Native Task v2 Reminders**: Natural language schedules create native Feishu tasks bound to the user.
- **Mobile Command Bridge**: Triggers local CLI workflows (`trade-radar`, `sourcing`, model switching) directly from mobile chat.
