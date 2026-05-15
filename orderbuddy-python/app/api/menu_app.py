from fastapi import APIRouter, Depends, HTTPException, status
from app.services.checkout_service import CheckoutService
from typing import Any, Dict
from bson import ObjectId

router = APIRouter(prefix="/menu-app", tags=["menu-app"])

@router.get("/order/{orderId}")
async def get_order_detail(orderId: str, service: CheckoutService = Depends()):
    # Try to find in orders or preview orders for demo purposes
    # In a real app, this would be a single orders collection
    db = service.db
    
    # Try to find by ID
    try:
        search_id = ObjectId(orderId) if ObjectId.is_valid(orderId) else orderId
        order = await db.orders.find_one({"_id": search_id})
        if not order:
            order = await db.orders_previews.find_one({"_id": search_id})
    except:
        order = None

    if not order:
        # Return a mock order if not found to allow frontend testing
        return {
            "_id": orderId,
            "orderCode": orderId[-4:].upper() if len(orderId) > 4 else "ABCD",
            "restaurantId": "rest_123",
            "locationId": "loc_123",
            "locationSlug": "seattle",
            "customer": {"name": "Guest", "phone": "1234567890"},
            "origin": {"id": "orig_123", "name": "Table 1"},
            "items": [],
            "status": "order_placed",
            "totalPriceCents": 0,
            "createdAt": "2024-01-01T00:00:00Z"
        }

    # Format for frontend Zod schema
    return {
        "_id": str(order["_id"]),
        "orderCode": str(order["_id"])[-4:].upper(),
        "restaurantId": order.get("restaurantId", "rest_123"),
        "locationId": str(order.get("locationId", "")),
        "locationSlug": order.get("locationSlug", "seattle"),
        "customer": order.get("customer", {"name": "Guest"}),
        "origin": order.get("origin", {"id": "orig_123", "name": "Table 1"}),
        "items": order.get("items", []),
        "status": order.get("status", "pending"),
        "totalPriceCents": order.get("totalPriceCents", 0),
        "discount": order.get("discount"),
        "startedAt": order.get("createdAt")
    }
