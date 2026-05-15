import pytest
import pytest_asyncio
from mongomock_motor import AsyncMongoMockClient
from app.services.checkout_service import CheckoutService
from app.models.checkout import CheckoutFormDto, CustomerInfoDto, CartItemInput, PaymentMethod
from bson import ObjectId

@pytest.fixture
def mock_db():
    client = AsyncMongoMockClient()
    return client.orderbuddy

@pytest.mark.asyncio
async def test_checkout_creates_order(mock_db):
    # Setup
    service = CheckoutService(db=mock_db)
    dto = CheckoutFormDto(
        originId="origin_123",
        menuId="menu_456",
        items=[CartItemInput(menuItemId="item_1", quantity=1)],
        paymentMethod=PaymentMethod.card,
        customerInfo=CustomerInfoDto(name="John Doe")
    )

    # Execute
    result = await service.checkout(dto)

    # Assert
    assert result.orderId is not None
    assert result.status == "pending"
    
    # Verify DB insertion
    inserted_order = await mock_db.orders.find_one({"_id": ObjectId(result.orderId)})
    assert inserted_order is not None
    assert inserted_order["customerInfo"]["name"] == "John Doe"

@pytest.mark.asyncio
async def test_validate_menu_item_availability(mock_db):
    # Setup
    menu_id = ObjectId()
    await mock_db.menus.insert_one({"_id": menu_id, "items": []})
    service = CheckoutService(db=mock_db)

    # Execute & Assert
    is_available = await service.validate_menu_item_availability(str(menu_id), [])
    assert is_available is True
