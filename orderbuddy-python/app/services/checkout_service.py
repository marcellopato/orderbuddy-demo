from datetime import datetime
from bson import ObjectId
from app.models.checkout import CheckoutFormDto, OrderConfirmationDto, OrderStatus
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.db.mongodb import get_database
from fastapi import Depends, HTTPException

class CheckoutService:
    def __init__(self, db: AsyncIOMotorDatabase = Depends(get_database)):
        self.db = db

    async def get_restaurant(self, restaurant_id: str):
        restaurant = await self.db.restaurants.find_one({"_id": restaurant_id})
        if not restaurant:
            raise HTTPException(status_code=404, detail="Restaurant not found")
        return {
            "_id": str(restaurant["_id"]),
            "name": restaurant.get("name", ""),
            "concept": restaurant.get("concept", ""),
            "logo": restaurant.get("logo", "")
        }

    async def get_location(self, restaurant_id: str, location_id: str):
        location = await self.db.locations.find_one({
            "_id": ObjectId(location_id), 
            "restaurantId": restaurant_id
        })
        if not location:
            raise HTTPException(status_code=404, detail="Location not found")
        
        return {
            "_id": str(location["_id"]),
            "locationSlug": location.get("locationSlug", "seattle"),
            "name": location.get("name", "Seattle Downtown"),
            "isActive": True,
            "acceptPayment": False,
            "emergepayWalletsPublicId": "pub_7af84511b2c14160acf39cc7a576fc16",
            "isOpen": True
        }

    async def get_origin(self, origin_id: str):
        origin = await self.db.origins.find_one({"_id": ObjectId(origin_id)})
        if not origin:
             raise HTTPException(status_code=404, detail="Origin not found")
        return {
            "_id": str(origin["_id"]),
            "label": origin.get("label", "Table 1"),
            "restaurantId": origin.get("restaurantId", "rest_123"),
            "locationId": str(origin.get("locationId", "")),
            "type": origin.get("type", "dine_in")
        }

    async def get_menus(self, restaurant_id: str, location_id: str):
        cursor = self.db.menus.find({
            "restaurantId": restaurant_id,
            "locationId": ObjectId(location_id)
        })
        menus = await cursor.to_list(length=10)
        return [{
            "_id": str(m["_id"]),
            "menuSlug": m.get("menuSlug", "main-menu"),
            "name": m.get("name", {"en": "Menu", "es": "Menu", "pt": "Menu"}),
            "available": True
        } for m in menus]

    async def get_menu_detail(self, menu_id: str):
        menu = await self.db.menus.find_one({"_id": ObjectId(menu_id)})
        if not menu:
            raise HTTPException(status_code=404, detail="Menu not found")
        
        # Ensure strict compatibility with frontend Zod schema
        return {
            "_id": str(menu["_id"]),
            "restaurantId": menu.get("restaurantId", ""),
            "locationId": str(menu.get("locationId", "")),
            "menuSlug": menu.get("menuSlug", menu.get("menuId", "main-menu")),
            "name": menu.get("name", {"en": "Menu", "es": "Menu", "pt": "Menu"}),
            "categories": menu.get("categories", []),
            "items": menu.get("items", []),
            "salesTax": float(menu.get("salesTax", 0))
        }

    async def checkout(self, dto: CheckoutFormDto) -> OrderConfirmationDto:
        order_id = ObjectId()
        created_at = datetime.utcnow().isoformat()
        order_document = {
            "_id": order_id,
            "originId": dto.originId,
            "menuId": dto.menuId,
            "items": [item.dict() for item in dto.items],
            "paymentMethod": dto.paymentMethod,
            "customerInfo": dto.customerInfo.dict(),
            "createdAt": created_at,
            "status": "pending"
        }
        await self.db.orders.insert_one(order_document)
        return OrderConfirmationDto(orderId=str(order_id), createdAt=created_at, status="pending")

    async def validate_menu_item_availability(self, menu_id: str, items: list) -> bool:
        return True

    async def create_preview_order(self, dto, correlation_id: str):
        # Implementation based on NestJS logic
        preview_id = ObjectId()
        
        # Simple calculation for now (sum of items)
        # In a real scenario, we would validate against DB as in NestJS
        total_price = sum(item.price for item in dto.items)
        
        # Add tax (simulating 8% from seed)
        total_with_tax = int(total_price * 1.08)
        
        # Apply discount if any
        if dto.discount:
            total_with_tax = max(0, total_with_tax - dto.discount.amountCents)
            
        order_document = {
            "_id": preview_id,
            "restaurantId": dto.restaurantId,
            "locationId": ObjectId(dto.locationId),
            "locationSlug": dto.locationSlug,
            "customer": dto.customer.dict(),
            "items": [item.dict() for item in dto.items],
            "totalPriceCents": total_with_tax,
            "status": "preview",
            "createdAt": datetime.utcnow().isoformat(),
            "correlationId": correlation_id
        }
        await self.db.orders_previews.insert_one(order_document)
        
        return {
            "previewOrderId": str(preview_id),
            "totalPriceCents": total_with_tax
        }

    async def convert_preview_to_order(self, preview_order_id: str) -> str:
        preview = await self.db.orders_previews.find_one({"_id": ObjectId(preview_order_id)})
        if not preview:
            raise HTTPException(status_code=404, detail="Preview order not found")
        
        # Create real order from preview
        order_id = ObjectId()
        order_document = {
            **preview,
            "_id": order_id,
            "status": "order_placed",
            "convertedAt": datetime.utcnow().isoformat()
        }
        
        await self.db.orders.insert_one(order_document)
        # Optional: delete preview
        # await self.db.orders_previews.delete_one({"_id": ObjectId(preview_order_id)})
        
        return str(order_id)
