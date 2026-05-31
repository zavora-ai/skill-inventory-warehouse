# Stock Report Template

Use this structure when presenting inventory status.

---

## 📦 {warehouse_name} — Stock Report

**Date:** {report_date} | **SKUs Tracked:** {sku_count} | **Total Units:** {total_units}

### Inventory Summary

| SKU | Product | On Hand | Reserved | Available | Status |
|-----|---------|---------|----------|-----------|--------|
| {sku} | {product_name} | {on_hand} | {reserved} | {available} | {stock_emoji} |

{stock_emoji mapping: in_stock=✅, low=⚠️, out_of_stock=🚨, overstock=📈}

### Alerts

| Alert | SKU | Details |
|-------|-----|---------|
| {alert_type} | {alert_sku} | {alert_message} |

### Warehouse Metrics

| Metric | Value |
|--------|-------|
| Capacity Used | {capacity_pct}% |
| Items Below Reorder | {below_reorder_count} |
| Pending Inbound | {inbound_count} units |
| Pending Outbound | {outbound_count} units |

{if below_reorder_count > 0: "⚠️ {below_reorder_count} items below reorder point — generate POs"}
{if capacity_pct > 90: "🚨 Warehouse near capacity — defer inbound shipments"}

---

*Generated from mcp-inventory | {timestamp}*
