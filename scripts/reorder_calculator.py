#!/usr/bin/env python3
"""Calculate reorder quantity based on lead time and daily usage."""
import json, sys

def calculate(data):
    daily_usage = data["daily_usage"]
    lead_time_days = data["lead_time_days"]
    safety_stock_days = data.get("safety_stock_days", 7)
    reorder_point = daily_usage * (lead_time_days + safety_stock_days)
    order_qty = daily_usage * 30  # 1 month supply
    return {
        "reorder_point": reorder_point,
        "suggested_order_qty": order_qty,
        "safety_stock": daily_usage * safety_stock_days,
        "days_of_stock_ordered": 30
    }

if __name__ == "__main__":
    print(json.dumps(calculate(json.loads(sys.argv[1])), indent=2))
