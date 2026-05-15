import asyncio
import motor.motor_asyncio
from bson import ObjectId
from datetime import datetime

async def seed_database():
    mongodb_url = "mongodb://localhost:27017"
    database_name = "orderbuddy"
    
    client = motor.motor_asyncio.AsyncIOMotorClient(mongodb_url)
    db = client[database_name]
    
    print(f"Connecting to {database_name}...")

    await db.restaurants.delete_many({})
    await db.locations.delete_many({})
    await db.menus.delete_many({})
    await db.origins.delete_many({})

    restaurant_id = "rest_123"
    await db.restaurants.insert_one({
        "_id": restaurant_id,
        "name": "Cuppa Co",
        "concept": "Coffee & Pastries",
        "logo": "https://example.com/logo.png"
    })

    location_id = ObjectId()
    await db.locations.insert_one({
        "_id": location_id,
        "restaurantId": restaurant_id,
        "locationSlug": "seattle",
        "name": "Seattle Downtown",
        "isActive": True,
        "workingHours": [],
        "timezone": "UTC",
        "orderTiming": {"acceptOrdersAfterMinutes": 0, "stopOrdersBeforeMinutes": 0},
        "payment": {"acceptPayment": False, "emergepayWalletsPublicId": "pub_123"}
    })

    menu_id = ObjectId()
    await db.menus.insert_one({
        "_id": menu_id,
        "restaurantId": restaurant_id,
        "locationId": location_id,
        "menuSlug": "main-menu",
        "name": {"en": "Main Menu", "es": "Menú Principal", "pt": "Menu Principal"},
        "categories": [
            {
                "id": "cat_1",
                "name": {"en": "Drinks", "es": "Bebidas", "pt": "Bebidas"},
                "description": {"en": "Hot and cold drinks", "es": "Bebidas calientes y frías", "pt": "Bebidas quentes e frias"},
                "sortOrder": 1,
                "emoji": "☕"
            },
            {
                "id": "cat_2",
                "name": {"en": "Pastries", "es": "Pastelería", "pt": "Confeitaria"},
                "description": {"en": "Fresh baked goods", "es": "Productos recién horneados", "pt": "Produtos frescos de padaria"},
                "sortOrder": 2,
                "emoji": "🥐"
            }
        ],
        "items": [
            {
                "id": "item_001",
                "menuItemId": "item_001",
                "name": {"en": "Espresso", "es": "Café Expreso", "pt": "Café Expresso"},
                "description": {"en": "Classic single-shot espresso", "es": "Café expreso clásico", "pt": "Café expresso clássico"},
                "imageUrls": [],
                "priceCents": 350,
                "makingCostCents": 50,
                "isAvailable": True,
                "categoryId": "cat_1",
                "stationTags": ["barista"],
                "variants": [],
                "modifiers": []
            },
            {
                "id": "item_002",
                "menuItemId": "item_002",
                "name": {"en": "Cappuccino", "es": "Cappuccino", "pt": "Cappuccino"},
                "description": {"en": "Espresso with steamed milk foam", "es": "Expreso con espuma de leche", "pt": "Expresso com espuma de leite"},
                "imageUrls": [],
                "priceCents": 550,
                "makingCostCents": 80,
                "isAvailable": True,
                "categoryId": "cat_1",
                "stationTags": ["barista"],
                "variants": [],
                "modifiers": []
            },
            {
                "id": "item_003",
                "menuItemId": "item_003",
                "name": {"en": "Croissant", "es": "Croissant", "pt": "Croissant"},
                "description": {"en": "Buttery French croissant", "es": "Croissant francés con mantequilla", "pt": "Croissant francês amanteigado"},
                "imageUrls": [],
                "priceCents": 400,
                "makingCostCents": 100,
                "isAvailable": True,
                "categoryId": "cat_2",
                "stationTags": ["kitchen"],
                "variants": [],
                "modifiers": []
            }
        ],
        "salesTax": 8.0
    })

    origin_id = ObjectId()
    await db.origins.insert_one({
        "_id": origin_id,
        "label": "Table 1",
        "restaurantId": restaurant_id,
        "locationId": location_id,
        "type": "dine_in"
    })

    print("--- SEED DATA ---")
    print(f"Restaurant ID: {restaurant_id}")
    print(f"Location ID:   {location_id}")
    print(f"Menu ID:       {menu_id}")
    print(f"Origin ID:     {origin_id}")
    print("-----------------")
    print(f"\nFrontend URL (pointing to Python API on port 9100):")
    print(f"  http://localhost:5173/menu/{restaurant_id}/seattle/{location_id}/main-menu/{menu_id}?originId={origin_id}")
    
    print("\nNote: Ensure the frontend .env VITE_API_ENDPOINT is set to http://localhost:9100")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(seed_database())
