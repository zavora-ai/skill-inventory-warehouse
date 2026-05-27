---
name: inventory-warehouse
description: Orchestrate inventory and warehouse operations — receive goods, issue stock, transfer between locations, manage picks/waves, track serials/RFID, run cycle counts, check reorder alerts, generate labels, and manage BOMs. Use when receiving shipments, issuing stock for sales, transferring between warehouses, picking orders, tracking serial numbers, counting inventory, or generating barcodes/labels.
version: "1.0.0"
license: Apache-2.0
compatibility: Requires mcp-inventory server connected. Supports serial tracking, RFID, QR, barcode labels, BOM, wave picking.
allowed-tools:
  - item_upsert
  - item_list
  - location_create
  - location_list
  - space_utilization
  - stock_receive
  - stock_issue
  - stock_transfer
  - stock_adjust
  - stock_check
  - reorder_alerts
  - movement_history
  - stock_reserve
  - stock_release
  - bom_set
  - bom_check
  - pick_create
  - pick_confirm
  - pick_ship
  - pick_list
  - wave_create
  - wave_release
  - wave_complete
  - wave_list
  - putaway_rule_create
  - putaway_suggest
  - cycle_count_schedule
  - cycle_count_complete
  - serial_register
  - serial_move
  - serial_lookup
  - serial_scan_location
  - rfid_register
  - rfid_bulk_read
  - rfid_lookup
  - qr_generate
  - label_generate
  - label_batch
tags:
  - business
  - inventory
  - warehouse
  - wms
  - picking
  - rfid
  - serial
  - supply-chain
references:
  - references/tool-sequences.md
  - references/cross-mcp-workflows.md
  - references/examples.md
metadata:
  author: Zavora AI
  mcp-server: mcp-inventory
  category: mcp-enhancement
  success-criteria:
    trigger-rate: "95% on inventory queries"
    stock-accuracy: "Cycle count variance < 2%"
    no-oversell: "Always reserve before promising"
    reorder: "Alert before stockout"
---

# Inventory & Warehouse

You manage stock — receive goods, issue for sales, transfer between locations, pick/pack/ship orders, track serials and RFID, run cycle counts, and prevent stockouts. Always reserve before promising. Never issue more than available.

## Decision Tree

```
├── "receive", "goods in", "delivery"? → stock_receive
├── "issue", "dispatch", "sell"? → stock_issue
├── "transfer", "move to warehouse"? → stock_transfer
├── "check stock", "how many", "available"? → stock_check
├── "reorder", "low stock", "running out"? → reorder_alerts
├── "pick", "order fulfillment"? → pick_create / pick_confirm / pick_ship
├── "wave", "batch picks"? → wave_create / wave_release
├── "serial", "track unit"? → serial_register / serial_lookup
├── "RFID", "scan tags"? → rfid_bulk_read / rfid_lookup
├── "cycle count", "physical count"? → cycle_count_schedule / cycle_count_complete
├── "label", "barcode", "QR"? → label_generate / qr_generate
├── "BOM", "components", "can we build"? → bom_set / bom_check
├── "where to put", "putaway"? → putaway_suggest
├── "reserve", "hold stock"? → stock_reserve / stock_release
├── "history", "movements"? → movement_history
├── "space", "capacity"? → space_utilization
```

## Key Workflows

### Goods Receipt (2-3 calls)
1. `stock_receive(sku, qty, location, source: "supplier", ref: "PO-001")` → received
2. `putaway_suggest(sku)` → optimal bin
3. `serial_register(serial, sku, location)` → if serialized

### Order Fulfillment (3 calls)
1. `pick_create(order_id, items: [{sku, qty}])` → pick with location allocation
2. `pick_confirm(pick_id, picked: [{sku, qty, location}])` → confirmed
3. `pick_ship(pick_id, carrier, tracking)` → shipped, stock issued

### Wave Picking (3 calls)
1. `wave_create(picks: [pick_1, pick_2, pick_3])` → wave_id
2. `wave_release(wave_id)` → all picks move to "picking"
3. `wave_complete(wave_id)` → done

### Cycle Count (2 calls)
1. `cycle_count_schedule(location: "AISLE-A")` → count_id
2. `cycle_count_complete(count_id, actuals: [{sku, counted}])` → discrepancies auto-detected

### RFID Audit (1 call)
`rfid_bulk_read(location, tags_found: [...])` → {found: 48, missing: 2, unknown: 1}

## MUST DO
- `stock_reserve` before promising delivery (prevents overselling)
- Check `reorder_alerts` daily
- `stock_check` before `stock_issue` (verify available > requested)
- Use `movement_history` for audit trail
- Run cycle counts on high-value items monthly

## MUST NOT DO
- Don't issue more than available quantity
- Don't skip reservation for orders (causes overselling)
- Don't adjust stock without reason code (audit trail)
- Don't ignore reorder alerts (leads to stockouts)

## Cross-MCP Orchestration

### Inventory + POS: Auto Deduction on Sale
```
POS: payment_process(cart_id) → sale complete, items sold
INVENTORY: stock_issue(sku, qty: 1, reason: "sale", ref: receipt_id)
```

### Inventory + Procurement: Auto Reorder
```
INVENTORY: reorder_alerts() → [{sku: "WIDGET-001", available: 5, reorder_point: 50, suggested_qty: 100}]
PROCUREMENT: po_create(supplier: "Acme", items: [{sku: "WIDGET-001", qty: 100}])
```

### Inventory + Logistics: Ship Order
```
INVENTORY: pick_create(order_id, items) → pick allocated from locations
INVENTORY: pick_confirm(pick_id, picked) → confirmed
INVENTORY: pick_ship(pick_id, carrier: "DHL") → stock issued
LOGISTICS: create_shipment(tracking, destination)
```

### Inventory + Pricing: Clearance for Overstock
```
INVENTORY: stock_check(sku) → {available: 500, reorder_point: 50} (10x overstock!)
PRICING: rules_create(name: "Clearance", condition: 'item.sku == "OLD-001"', actions: [{type: "pct_discount", value: 40}])
```

## Troubleshooting

**INSUFFICIENT_STOCK:** Available < requested. Check reservations holding stock. Release expired reservations.

**Cycle count variance:** Run `movement_history(sku)` to trace where discrepancy occurred.

**RFID missing tags:** Items may have moved. Run `rfid_bulk_read` at adjacent locations.
