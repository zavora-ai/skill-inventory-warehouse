# Inventory Examples

## Example 1: "We received 200 widgets from supplier"
```
stock_receive(sku: "WIDGET-001", qty: 200, location: "WH-A-01", source: "supplier", ref: "PO-2026-045")
→ {received: 200, new_total: 250, location: "WH-A-01"}
putaway_suggest(sku: "WIDGET-001") → {suggested: "RACK-B-03", reason: "Same category, 80% space free"}
```
Response: "200 widgets received into WH-A-01 (total now 250). Suggest putaway to RACK-B-03."

## Example 2: "Pick and ship order ORD-789"
```
pick_create(order_id: "ORD-789", items: [{sku: "WIDGET-001", qty: 5}, {sku: "GADGET-002", qty: 2}])
→ {pick_id: "PCK-101", allocations: [{sku: "WIDGET-001", location: "RACK-B-03"}, {sku: "GADGET-002", location: "BIN-C-12"}]}
pick_confirm(pick_id: "PCK-101", picked: [{sku: "WIDGET-001", qty: 5}, {sku: "GADGET-002", qty: 2}])
→ {status: "confirmed", shorts: []}
pick_ship(pick_id: "PCK-101", carrier: "DHL", tracking: "DHL-9876543")
→ {shipped: true, stock_issued: true}
```
Response: "Order ORD-789 picked from 2 locations, confirmed (no shorts), shipped via DHL (DHL-9876543)."

## Example 3: "Run RFID audit on Aisle A"
```
rfid_bulk_read(location: "AISLE-A", tags_found: ["E200001...", "E200002...", ...])
→ {expected: 50, found: 48, missing: ["E200049", "E200050"], unknown: ["E200099"]}
```
Response: "RFID audit: 48/50 tags found. 2 missing (E200049, E200050). 1 unknown tag detected — investigate."
