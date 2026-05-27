# Inventory Cross-MCP Workflows

## Inventory + POS: Auto Stock Deduction
```
POS: payment_process(cart_id) → sale items
INVENTORY: stock_issue(sku, qty, reason: "sale", ref: receipt_id)
```

## Inventory + Procurement: Auto Reorder
```
INVENTORY: reorder_alerts() → items below reorder point
PROCUREMENT: po_create(supplier, items: low_stock_items)
```

## Inventory + Logistics: Ship Order
```
INVENTORY: pick_ship(pick_id, carrier) → stock issued
LOGISTICS: create_shipment(tracking, destination)
```

## Inventory + Pricing: Clearance
```
INVENTORY: stock_check(sku) → overstock detected
PRICING: rules_create(clearance rule for overstock SKU)
```
