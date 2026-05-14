
def tracking_tool() -> dict:
    return {
        "tool_called": "tracking_tool",
        "ui_type": "tracking_page",
        "message": "Here is your order tracking information.",
        "data": {
            "order_id": "9999",
            "status": "Shipped",
            "estimated_delivery": "2025-05-16",
            "carrier": "FastShip Express",
            "steps": [
                {"step": "Order Placed",      "done": True,  "time": "May 12, 9:00 AM"},
                {"step": "Packed",            "done": True,  "time": "May 12, 3:00 PM"},
                {"step": "Shipped",           "done": True,  "time": "May 13, 10:00 AM"},
                {"step": "Out for Delivery",  "done": False, "time": ""},
                {"step": "Delivered",         "done": False, "time": ""},
            ]
        }
    }


def refund_tool() -> dict:
    return {
        "tool_called": "refund_tool",
        "ui_type": "refund_page",
        "message": "Your refund request has been submitted successfully.",
        "data": {
            "ticket_id": "REF-4421",
            "status": "Refund Initiated",
            "amount": "$89.99",
            "estimated_days": 5,
            "note": "Refund will be credited to your original payment method."
        }
    }


def complaint_tool() -> dict:
    return {
        "tool_called": "complaint_tool",
        "ui_type": "complaint_page",
        "message": "Your complaint has been recorded. Our team will follow up within 24 hours.",
        "data": {
            "ticket_id": "CMP-7710",
            "priority": "Medium",
            "status": "Open",
            "expected_response": "Within 24 hours"
        }
    }


def escalation_tool() -> dict:
    return {
        "tool_called": "escalation_tool",
        "ui_type": "escalation_page",
        "message": "Your case has been escalated to a senior support agent.",
        "data": {
            "ticket_id": "ESC-3301",
            "assigned_to": "Senior Support Team",
            "queue_position": 2,
            "estimated_wait": "8 minutes",
            "status": "Escalated"
        }
    }


def hotel_tool(destination: str = "Dubai", budget: int = 999) -> dict:
    all_hotels = [
        {"name": "Atlantis The Palm",   "price": "$320", "rating": 4.8, "features": "Beachfront, waterpark, family-friendly"},
        {"name": "Rove Downtown",       "price": "$95",  "rating": 4.2, "features": "City center, metro access, budget-friendly"},
        {"name": "Address Boulevard",   "price": "$245", "rating": 4.7, "features": "Burj Khalifa views, rooftop pool"},
        {"name": "Premier Inn Dubai",   "price": "$55",  "rating": 3.9, "features": "Budget, near airport"},
        {"name": "Grand Palace Hotel",  "price": "$220", "rating": 4.8, "features": "City views, spa, fine dining"},
    ]
    return {
        "tool_called": "hotel_tool",
        "ui_type": "hotel_page",
        "message": f"Available hotels in {destination}.",
        "data": {
            "destination": destination,
            "hotels": all_hotels
        }
    }


def flight_tool(destination: str = "Dubai") -> dict:
    return {
        "tool_called": "flight_tool",
        "ui_type": "flight_page",
        "message": f"Available flights to {destination}.",
        "data": {
            "destination": destination,
            "flights": [
                {"airline": "Emirates",      "departure": "08:00", "arrival": "14:30", "price": "$450", "stops": "Direct"},
                {"airline": "Flydubai",      "departure": "13:15", "arrival": "19:45", "price": "$290", "stops": "Direct"},
                {"airline": "Air Arabia",    "departure": "06:30", "arrival": "16:00", "price": "$210", "stops": "1 stop"},
                {"airline": "Qatar Airways", "departure": "22:00", "arrival": "06:30", "price": "$380", "stops": "Direct"},
            ]
        }
    }


def fallback_tool() -> dict:
    return {
        "tool_called": "none",
        "ui_type": "text_page",
        "message": "I'm not sure I understood that. I can help you with: order tracking, refunds, complaints, hotel search, or flight search.",
        "data": {}
    }

TOOL_MAP = {
    "order_tracking":  tracking_tool,
    "refund_request":  refund_tool,
    "complaint":       complaint_tool,
    "escalation":      escalation_tool,
    "hotel_search":    hotel_tool,
    "flight_search":   flight_tool,
    "unknown":         fallback_tool,
}
