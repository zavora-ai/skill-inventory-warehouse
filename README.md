# Inventory & Warehouse Skill

> Complete WMS for AI agents — stock movements, pick/pack/ship, wave picking, serial/RFID tracking, cycle counts, BOM, putaway, reorder alerts, and barcode/label generation. 38 tools.

[![Skill Standard](https://img.shields.io/badge/standard-agentskills.io-blue)](https://agentskills.io)
[![MCP Server](https://img.shields.io/badge/mcp--server-mcp--inventory-green)](https://github.com/zavora-ai/mcp-inventory)
[![ADK-Rust Enterprise](https://img.shields.io/badge/ADK--Rust-Enterprise-purple.svg)](https://enterprise.adk-rust.com)
[![License](https://img.shields.io/badge/license-Apache--2.0-orange)](LICENSE)

## What This Skill Does

| Workflow | Calls | What It Achieves |
|----------|-------|------------------|
| Goods Receipt | 2-3 | Receive + putaway + serial register |
| Order Fulfillment | 3 | Pick → confirm → ship |
| Wave Picking | 3 | Batch picks for efficiency |
| Cycle Count | 2 | Schedule → submit → discrepancies |
| RFID Audit | 1 | Scan vs expected (found/missing/unknown) |

### Without This Skill vs With

| Without | With |
|---------|------|
| Manual stock counts | RFID bulk reads |
| Overselling | Reserve before promise |
| Stockouts | Reorder alerts + auto PO |
| Paper pick lists | Wave picking with allocation |
| No traceability | Serial + RFID chain of custody |

## Installation

```bash
git clone https://github.com/zavora-ai/skill-inventory-warehouse.git \
  ~/.skills/skills/inventory-warehouse
```

## Requirements

**Required:** `mcp-inventory` (38 tools)

**Cross-MCP:**
- `mcp-pos` — auto stock deduction on sale
- `mcp-procurement` — auto reorder when low
- `mcp-logistics` — ship after pick
- `mcp-pricing` — clearance for overstock

## Folder Structure

```
inventory-warehouse/
├── SKILL.md                       # Decision tree + 5 workflows + oversell prevention
├── scripts/
│   └── reorder_calculator.py      # Lead time + safety stock calculation
├── references/
│   ├── tool-sequences.md          # 38 tools in 7 categories
│   ├── cross-mcp-workflows.md     # Inventory + POS + Procurement + Logistics
│   └── examples.md                # Receive, pick/ship, RFID audit
├── README.md
└── LICENSE
```

## Success Criteria

| Metric | Target |
|--------|--------|
| Stock accuracy | Cycle count variance < 2% |
| No overselling | Always reserve before promising |
| Reorder | Alert before stockout |
| Traceability | Full serial/RFID chain of custody |

## Contributors

| [<img src="https://github.com/jkmaina.png" width="80px;" alt=""/><br /><sub><b>James Karanja Maina</b></sub>](https://github.com/jkmaina) |
|:---:|

## License

Apache-2.0 — Part of [ADK-Rust Enterprise](https://enterprise.adk-rust.com). Built with ❤️ by [Zavora AI](https://zavora.ai)
