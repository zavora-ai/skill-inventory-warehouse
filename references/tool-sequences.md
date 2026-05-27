# Inventory Tool Sequences (38 tools)

## Items & Locations (5)
| Tool | Purpose |
|------|---------|
| `item_upsert` | Add/update item (SKU, reorder point, cost) |
| `item_list` | All items in catalog |
| `location_create` | Warehouse/zone/aisle/rack/bin |
| `location_list` | All locations |
| `space_utilization` | Capacity vs used |

## Stock Movements (7)
| Tool | Purpose | Direction |
|------|---------|-----------|
| `stock_receive` | Goods in | → Location |
| `stock_issue` | Goods out | Location → |
| `stock_transfer` | Internal move | A → B |
| `stock_adjust` | Correction | ±quantity |
| `stock_check` | Current level | Read-only |
| `stock_reserve` | Hold for order | Prevents oversell |
| `stock_release` | Release hold | Frees reserved |

## Picking & Waves (8)
| Tool | Purpose |
|------|---------|
| `pick_create` | Create pick with location allocation |
| `pick_confirm` | Confirm picked quantities |
| `pick_ship` | Mark shipped (issues stock) |
| `pick_list` | All pick orders |
| `wave_create` | Batch picks into wave |
| `wave_release` | Start wave picking |
| `wave_complete` | Finish wave |
| `wave_list` | All waves |

## Serial & RFID (8)
| Tool | Purpose |
|------|---------|
| `serial_register` | Register unit (serial, lot, RFID) |
| `serial_move` | Move serialized item |
| `serial_lookup` | Full history + location |
| `serial_scan_location` | All serials at location |
| `rfid_register` | Link EPC tag to serial/SKU |
| `rfid_bulk_read` | Compare scan vs expected |
| `rfid_lookup` | Look up by EPC |
| `qr_generate` | Generate QR payload |

## Labels (3)
| Tool | Purpose |
|------|---------|
| `label_generate` | code128, EAN-13, QR, DataMatrix |
| `label_batch` | Batch generate |
| `qr_generate` | QR for serial/SKU/location |

## Intelligence (5)
| Tool | Purpose |
|------|---------|
| `reorder_alerts` | Below reorder point |
| `movement_history` | Full audit trail |
| `bom_set` | Define bill of materials |
| `bom_check` | Can we build N units? |
| `putaway_suggest` | Optimal bin suggestion |

## Cycle Counts (2)
| Tool | Purpose |
|------|---------|
| `cycle_count_schedule` | Schedule count |
| `cycle_count_complete` | Submit actuals, detect discrepancies |
